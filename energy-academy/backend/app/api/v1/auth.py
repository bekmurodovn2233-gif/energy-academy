"""Authentication and user profile endpoints (/api/v1/auth) — username + password."""

from datetime import datetime, timezone
from uuid import UUID

import jwt
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials
from sqlalchemy import or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.deps import bearer_scheme, get_current_user, get_db
from app.core.rate_limit import enforce_auth_rate_limit
from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_token,
    hash_password,
    verify_password,
)
from app.models.core import RevokedToken, User
from app.schemas.auth import (
    AuthResponse,
    LoginRequest,
    LogoutRequest,
    LogoutResponse,
    RefreshRequest,
    RegisterRequest,
    TokenResponse,
    UserResponse,
    UserUpdateRequest,
)

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post(
    "/register",
    response_model=AuthResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(enforce_auth_rate_limit)],
)
async def register(
    payload: RegisterRequest,
    db: AsyncSession = Depends(get_db),
) -> AuthResponse:
    """Register a new student or engineer account with username + password."""
    assert payload.username is not None
    existing = await db.execute(select(User).where(User.username == payload.username))
    if existing.scalar_one_or_none() is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Bu login allaqachon band. Boshqa login tanlang.",
        )

    if payload.email:
        existing_email = await db.execute(select(User).where(User.email == payload.email))
        if existing_email.scalar_one_or_none() is not None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Bu email bilan foydalanuvchi allaqachon mavjud.",
            )

    now = datetime.now(timezone.utc)
    user = User(
        username=payload.username,
        email=payload.email,
        full_name=payload.full_name,
        password_hash=hash_password(payload.password),
        role=payload.role,
        preferred_lang=payload.preferred_lang,
        is_active=True,
        last_login_at=now,
        last_seen_at=now,
        login_count=1,
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)

    access_token = create_access_token(user_id=user.id, role=user.role)
    refresh_token = create_refresh_token(user_id=user.id, role=user.role)

    return AuthResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        user=UserResponse.model_validate(user),
    )


@router.post(
    "/login",
    response_model=AuthResponse,
    status_code=status.HTTP_200_OK,
    dependencies=[Depends(enforce_auth_rate_limit)],
)
async def login(
    payload: LoginRequest,
    db: AsyncSession = Depends(get_db),
) -> AuthResponse:
    """Authenticate an existing user by username (or legacy email) and password."""
    ident = payload.username or ""
    result = await db.execute(
        select(User).where(or_(User.username == ident, User.email == ident))
    )
    user = result.scalar_one_or_none()

    if user is None or not user.is_active or not verify_password(payload.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Login yoki parol noto'g'ri",
        )

    now = datetime.now(timezone.utc)
    user.last_login_at = now
    user.last_seen_at = now
    user.login_count = (user.login_count or 0) + 1
    await db.commit()
    await db.refresh(user)

    access_token = create_access_token(user_id=user.id, role=user.role)
    refresh_token = create_refresh_token(user_id=user.id, role=user.role)

    return AuthResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        user=UserResponse.model_validate(user),
    )


@router.post(
    "/refresh",
    response_model=TokenResponse,
    status_code=status.HTTP_200_OK,
    dependencies=[Depends(enforce_auth_rate_limit)],
)
async def refresh_tokens(
    payload: RefreshRequest,
    db: AsyncSession = Depends(get_db),
) -> TokenResponse:
    """Rotate refresh token, revoking the previous jti in PostgreSQL."""
    invalid_exc = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or revoked refresh token",
    )

    try:
        claims = decode_token(payload.refresh_token)
    except jwt.PyJWTError as exc:
        raise invalid_exc from exc

    if claims.get("type") != "refresh":
        raise invalid_exc

    jti = claims.get("jti")
    sub = claims.get("sub")
    exp = claims.get("exp")
    if not jti or not sub or not exp:
        raise invalid_exc

    try:
        user_id = UUID(str(sub))
    except ValueError as exc:
        raise invalid_exc from exc

    revoked_check = await db.execute(select(RevokedToken).where(RevokedToken.jti == str(jti)))
    if revoked_check.scalar_one_or_none() is not None:
        raise invalid_exc

    user_result = await db.execute(select(User).where(User.id == user_id))
    user = user_result.scalar_one_or_none()
    if user is None or not user.is_active:
        raise invalid_exc

    db.add(
        RevokedToken(
            jti=str(jti),
            user_id=user.id,
            expires_at=datetime.fromtimestamp(int(exp), tz=timezone.utc),
        )
    )
    user.last_seen_at = datetime.now(timezone.utc)
    await db.commit()

    new_access = create_access_token(user_id=user.id, role=user.role)
    new_refresh = create_refresh_token(user_id=user.id, role=user.role)
    return TokenResponse(access_token=new_access, refresh_token=new_refresh)


@router.post("/logout", response_model=LogoutResponse, status_code=status.HTTP_200_OK)
async def logout(
    payload: LogoutRequest,
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> LogoutResponse:
    """Revoke both the refresh token and current access token jti."""
    invalid_exc = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid refresh token",
    )

    try:
        claims = decode_token(payload.refresh_token)
    except jwt.PyJWTError as exc:
        raise invalid_exc from exc

    if claims.get("type") != "refresh":
        raise invalid_exc

    jti = claims.get("jti")
    sub = claims.get("sub")
    exp = claims.get("exp")
    if not jti or not sub or not exp or str(sub) != str(current_user.id):
        raise invalid_exc

    to_revoke: list[tuple[str, int]] = [(str(jti), int(exp))]

    # Also revoke current access token jti so logged-out access tokens stop working immediately
    if credentials is not None:
        try:
            acc_claims = decode_token(credentials.credentials)
            acc_jti = acc_claims.get("jti")
            acc_exp = acc_claims.get("exp")
            if acc_jti and acc_exp:
                to_revoke.append((str(acc_jti), int(acc_exp)))
        except jwt.PyJWTError:
            pass

    for token_jti, token_exp in to_revoke:
        existing = await db.execute(select(RevokedToken).where(RevokedToken.jti == token_jti))
        if existing.scalar_one_or_none() is None:
            db.add(
                RevokedToken(
                    jti=token_jti,
                    user_id=current_user.id,
                    expires_at=datetime.fromtimestamp(token_exp, tz=timezone.utc),
                )
            )
    await db.commit()

    return LogoutResponse(status="logged_out")


@router.get("/me", response_model=UserResponse, status_code=status.HTTP_200_OK)
async def get_me(current_user: User = Depends(get_current_user)) -> UserResponse:
    """Return the authenticated user's profile."""
    return UserResponse.model_validate(current_user)


@router.patch("/me", response_model=UserResponse, status_code=status.HTTP_200_OK)
async def update_me(
    payload: UserUpdateRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> UserResponse:
    """Update the authenticated user's full name and/or preferred language."""
    if payload.full_name is not None:
        current_user.full_name = payload.full_name
    if payload.preferred_lang is not None:
        current_user.preferred_lang = payload.preferred_lang
    await db.commit()
    await db.refresh(current_user)
    return UserResponse.model_validate(current_user)
