"""FastAPI dependencies for database sessions, authentication, activity tracking, and RBAC."""

from collections.abc import AsyncGenerator, Awaitable, Callable
from datetime import datetime, timedelta, timezone
from uuid import UUID

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import AsyncSessionLocal
from app.core.security import decode_token
from app.models.core import RevokedToken, User

bearer_scheme = HTTPBearer(auto_error=False)


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """Yield an async SQLAlchemy database session."""
    async with AsyncSessionLocal() as session:
        yield session


async def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
    db: AsyncSession = Depends(get_db),
) -> User:
    """Validate Bearer access token, verify non-revocation, and track last_seen_at."""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    if credentials is None or credentials.scheme.lower() != "bearer":
        raise credentials_exception

    try:
        payload = decode_token(credentials.credentials)
    except jwt.PyJWTError as exc:
        raise credentials_exception from exc

    if payload.get("type") != "access":
        raise credentials_exception

    jti = payload.get("jti")
    if jti:
        revoked = await db.execute(select(RevokedToken.jti).where(RevokedToken.jti == str(jti)))
        if revoked.scalar_one_or_none() is not None:
            raise credentials_exception

    sub = payload.get("sub")
    if not sub:
        raise credentials_exception

    try:
        user_id = UUID(str(sub))
    except ValueError as exc:
        raise credentials_exception from exc

    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    if user is None or not user.is_active:
        raise credentials_exception

    # Throttled activity heartbeat (update last_seen_at at most once per 60s)
    now = datetime.now(timezone.utc)
    last_seen = user.last_seen_at
    if last_seen is None or (now - (last_seen if last_seen.tzinfo else last_seen.replace(tzinfo=timezone.utc))) > timedelta(seconds=60):
        user.last_seen_at = now
        await db.commit()

    return user


async def get_optional_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
    db: AsyncSession = Depends(get_db),
) -> User | None:
    """Return the authenticated user if a Bearer token is supplied, otherwise None."""
    if credentials is None:
        return None
    return await get_current_user(credentials=credentials, db=db)


def require_roles(*roles: str) -> Callable[..., Awaitable[User]]:
    """Build a FastAPI dependency enforcing that the authenticated user has an allowed role."""

    async def _role_guard(current_user: User = Depends(get_current_user)) -> User:
        if current_user.role not in roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions for this action",
            )
        return current_user

    return _role_guard
