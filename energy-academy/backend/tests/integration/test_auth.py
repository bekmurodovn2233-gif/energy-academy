"""Integration tests for health, username+password auth, JWT rotation/revocation, profile, RBAC, and Founder /admin."""

from datetime import timedelta

import pytest
from fastapi import Depends, FastAPI
from httpx import ASGITransport, AsyncClient
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import Settings
from app.core.deps import get_db, get_optional_user, require_roles
from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_token,
    hash_password,
    verify_password,
)
from app.models.core import RevokedToken, User


@pytest.mark.asyncio
async def test_health_endpoint_checks_postgres_and_pgvector(client: AsyncClient) -> None:
    response = await client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert data["database"] == "connected"
    assert data["pgvector"] is True
    assert data["ai_mode"] == "deterministic"


@pytest.mark.asyncio
async def test_register_student_and_engineer_with_username_only(
    client: AsyncClient, db_session: AsyncSession
) -> None:
    resp_student = await client.post(
        "/api/v1/auth/register",
        json={
            "username": "New.Student_01",
            "full_name": "  Jasur Karimov  ",
            "password": "SecurePassword123!",
            "preferred_lang": "uz",
            "role": "student",
        },
    )
    assert resp_student.status_code == 201
    body = resp_student.json()
    assert body["token_type"] == "bearer"
    assert body["access_token"]
    assert body["refresh_token"]
    assert body["user"]["username"] == "new.student_01"
    assert body["user"]["email"] is None
    assert body["user"]["full_name"] == "Jasur Karimov"
    assert body["user"]["role"] == "student"
    assert body["user"]["preferred_lang"] == "uz"

    # Verify Argon2 password hash stored in PostgreSQL
    db_user = (
        await db_session.execute(select(User).where(User.username == "new.student_01"))
    ).scalar_one()
    assert db_user.password_hash.startswith("$argon2")
    assert verify_password("SecurePassword123!", db_user.password_hash)

    resp_eng = await client.post(
        "/api/v1/auth/register",
        json={
            "username": "eng_user_uz",
            "full_name": "Elena Petrova",
            "password": "AnotherPassword123!",
            "preferred_lang": "ru",
            "role": "engineer",
        },
    )
    assert resp_eng.status_code == 201
    assert resp_eng.json()["user"]["role"] == "engineer"
    assert resp_eng.json()["user"]["preferred_lang"] == "ru"


@pytest.mark.asyncio
async def test_register_duplicate_username_case_insensitive_returns_409(
    client: AsyncClient, student_user: User
) -> None:
    response = await client.post(
        "/api/v1/auth/register",
        json={
            "username": student_user.username.upper(),
            "full_name": "Duplicate User",
            "password": "ValidPassword123!",
            "role": "student",
        },
    )
    assert response.status_code == 409


@pytest.mark.asyncio
async def test_register_validation_rejects_admin_and_short_password(client: AsyncClient) -> None:
    # Admin self-registration forbidden
    resp_admin = await client.post(
        "/api/v1/auth/register",
        json={
            "username": "fake_admin",
            "full_name": "Fake Admin",
            "password": "ValidPassword123!",
            "role": "admin",
        },
    )
    assert resp_admin.status_code == 422

    # Short password rejected
    resp_short = await client.post(
        "/api/v1/auth/register",
        json={
            "username": "short_pass_user",
            "full_name": "Short Pass",
            "password": "12345",
            "role": "student",
        },
    )
    assert resp_short.status_code == 422

    # Whitespace-only full_name rejected
    resp_blank_name = await client.post(
        "/api/v1/auth/register",
        json={
            "username": "blank_name_user",
            "full_name": "    ",
            "password": "ValidPassword123!",
            "role": "student",
        },
    )
    assert resp_blank_name.status_code == 422


@pytest.mark.asyncio
async def test_login_valid_invalid_and_inactive(
    client: AsyncClient, student_user: User, db_session: AsyncSession
) -> None:
    # Valid login (case-insensitive username)
    resp_ok = await client.post(
        "/api/v1/auth/login",
        json={"username": student_user.username.upper(), "password": "StrongPass123!"},
    )
    assert resp_ok.status_code == 200
    data = resp_ok.json()
    assert data["user"]["id"] == str(student_user.id)
    assert data["user"]["username"] == student_user.username
    assert data["access_token"]
    assert data["refresh_token"]

    # Wrong password -> 401
    resp_wrong = await client.post(
        "/api/v1/auth/login",
        json={"username": student_user.username, "password": "WrongPassword!"},
    )
    assert resp_wrong.status_code == 401

    # Non-existent username -> 401
    resp_missing = await client.post(
        "/api/v1/auth/login",
        json={"username": "nobody_user", "password": "StrongPass123!"},
    )
    assert resp_missing.status_code == 401

    # Inactive user -> 401
    inactive = User(
        username="inactive_user",
        email=None,
        full_name="Inactive User",
        password_hash=hash_password("StrongPass123!"),
        role="student",
        preferred_lang="uz",
        is_active=False,
    )
    db_session.add(inactive)
    await db_session.commit()

    resp_inactive = await client.post(
        "/api/v1/auth/login",
        json={"username": "inactive_user", "password": "StrongPass123!"},
    )
    assert resp_inactive.status_code == 401


@pytest.mark.asyncio
async def test_me_get_patch_and_auth_guards(
    client: AsyncClient, student_user: User, student_headers: dict[str, str]
) -> None:
    # Unauthenticated -> 401
    resp_unauth = await client.get("/api/v1/auth/me")
    assert resp_unauth.status_code == 401

    # Invalid token -> 401
    resp_invalid = await client.get(
        "/api/v1/auth/me", headers={"Authorization": "Bearer invalid.jwt.token"}
    )
    assert resp_invalid.status_code == 401

    # Expired access token -> 401
    expired = create_access_token(
        user_id=student_user.id,
        role=student_user.role,
        expires_delta=timedelta(seconds=-10),
    )
    resp_expired = await client.get(
        "/api/v1/auth/me", headers={"Authorization": f"Bearer {expired}"}
    )
    assert resp_expired.status_code == 401

    # Refresh token used as access token -> 401
    refresh_tok = create_refresh_token(user_id=student_user.id, role=student_user.role)
    resp_wrong_type = await client.get(
        "/api/v1/auth/me", headers={"Authorization": f"Bearer {refresh_tok}"}
    )
    assert resp_wrong_type.status_code == 401

    # Valid GET /me
    resp_me = await client.get("/api/v1/auth/me", headers=student_headers)
    assert resp_me.status_code == 200
    assert resp_me.json()["username"] == student_user.username
    assert resp_me.json()["preferred_lang"] == "uz"

    # Valid PATCH /me
    resp_patch = await client.patch(
        "/api/v1/auth/me",
        headers=student_headers,
        json={"full_name": "Ali Updated", "preferred_lang": "en"},
    )
    assert resp_patch.status_code == 200
    assert resp_patch.json()["full_name"] == "Ali Updated"
    assert resp_patch.json()["preferred_lang"] == "en"

    # Invalid preferred_lang -> 422
    resp_bad_lang = await client.patch(
        "/api/v1/auth/me",
        headers=student_headers,
        json={"preferred_lang": "de"},
    )
    assert resp_bad_lang.status_code == 422

    # Whitespace-only full_name on PATCH /me -> 422
    resp_blank_patch = await client.patch(
        "/api/v1/auth/me",
        headers=student_headers,
        json={"full_name": "   "},
    )
    assert resp_blank_patch.status_code == 422


@pytest.mark.asyncio
async def test_refresh_token_rotation_and_revocation(
    client: AsyncClient, student_user: User, db_session: AsyncSession
) -> None:
    login_resp = await client.post(
        "/api/v1/auth/login",
        json={"username": student_user.username, "password": "StrongPass123!"},
    )
    assert login_resp.status_code == 200
    old_refresh = login_resp.json()["refresh_token"]
    old_access = login_resp.json()["access_token"]
    old_jti = decode_token(old_refresh)["jti"]

    # Invalid JWT string on /refresh -> 401
    resp_garbage = await client.post(
        "/api/v1/auth/refresh", json={"refresh_token": "not-a-jwt"}
    )
    assert resp_garbage.status_code == 401

    # Using access token on /refresh -> 401
    resp_access_as_refresh = await client.post(
        "/api/v1/auth/refresh", json={"refresh_token": old_access}
    )
    assert resp_access_as_refresh.status_code == 401

    # Valid refresh rotates tokens and revokes old jti
    resp_refresh = await client.post(
        "/api/v1/auth/refresh", json={"refresh_token": old_refresh}
    )
    assert resp_refresh.status_code == 200
    new_access = resp_refresh.json()["access_token"]
    new_refresh = resp_refresh.json()["refresh_token"]
    assert new_refresh != old_refresh

    revoked_row = (
        await db_session.execute(select(RevokedToken).where(RevokedToken.jti == old_jti))
    ).scalar_one_or_none()
    assert revoked_row is not None

    # Reusing old refresh token -> 401
    resp_reuse = await client.post(
        "/api/v1/auth/refresh", json={"refresh_token": old_refresh}
    )
    assert resp_reuse.status_code == 401

    # New access token works on /me
    resp_me = await client.get(
        "/api/v1/auth/me", headers={"Authorization": f"Bearer {new_access}"}
    )
    assert resp_me.status_code == 200


@pytest.mark.asyncio
async def test_logout_revokes_refresh_and_access_tokens(
    client: AsyncClient,
    student_user: User,
    engineer_user: User,
) -> None:
    login_resp = await client.post(
        "/api/v1/auth/login",
        json={"username": student_user.username, "password": "StrongPass123!"},
    )
    access_token = login_resp.json()["access_token"]
    refresh_token = login_resp.json()["refresh_token"]
    headers = {"Authorization": f"Bearer {access_token}"}

    # Invalid refresh token string -> 401
    resp_bad_tok = await client.post(
        "/api/v1/auth/logout",
        headers=headers,
        json={"refresh_token": "invalid.token"},
    )
    assert resp_bad_tok.status_code == 401

    # Access token passed to logout -> 401
    resp_acc_tok = await client.post(
        "/api/v1/auth/logout",
        headers=headers,
        json={"refresh_token": access_token},
    )
    assert resp_acc_tok.status_code == 401

    # Cannot revoke another user's refresh token
    other_refresh = create_refresh_token(user_id=engineer_user.id, role=engineer_user.role)
    resp_other = await client.post(
        "/api/v1/auth/logout",
        headers=headers,
        json={"refresh_token": other_refresh},
    )
    assert resp_other.status_code == 401

    # Valid logout revokes refresh token AND access token jti
    resp_logout = await client.post(
        "/api/v1/auth/logout",
        headers=headers,
        json={"refresh_token": refresh_token},
    )
    assert resp_logout.status_code == 200
    assert resp_logout.json() == {"status": "logged_out"}

    # Subsequent refresh with logged-out token fails with 401
    resp_after = await client.post(
        "/api/v1/auth/refresh", json={"refresh_token": refresh_token}
    )
    assert resp_after.status_code == 401

    # Revoked access token is also rejected on /me
    resp_revoked_access = await client.get("/api/v1/auth/me", headers=headers)
    assert resp_revoked_access.status_code == 401


@pytest.mark.asyncio
async def test_founder_admin_analytics_and_rbac(
    client: AsyncClient,
    student_user: User,
    student_headers: dict[str, str],
    engineer_headers: dict[str, str],
    admin_headers: dict[str, str],
) -> None:
    # Non-admin users are strictly forbidden from Founder endpoints
    for hdrs in (student_headers, engineer_headers):
        assert (await client.get("/api/v1/admin/overview", headers=hdrs)).status_code == 403
        assert (await client.get("/api/v1/admin/users", headers=hdrs)).status_code == 403
        assert (await client.get("/api/v1/admin/open-books", headers=hdrs)).status_code == 403

    # Founder admin gets overview KPIs
    resp_overview = await client.get("/api/v1/admin/overview", headers=admin_headers)
    assert resp_overview.status_code == 200
    ov = resp_overview.json()
    assert ov["total_users"] >= 2
    assert "online_15m" in ov
    assert "active_24h" in ov
    assert "inactive_7d" in ov

    # Founder admin lists users and toggles student status
    resp_users = await client.get("/api/v1/admin/users", headers=admin_headers)
    assert resp_users.status_code == 200
    assert resp_users.json()["total"] >= 2

    resp_toggle = await client.patch(
        f"/api/v1/admin/users/{student_user.id}/status",
        headers=admin_headers,
        json={"is_active": False},
    )
    assert resp_toggle.status_code == 200
    assert resp_toggle.json()["is_active"] is False

    # Founder admin sees all 12 verified open-access textbooks
    resp_books = await client.get("/api/v1/admin/open-books", headers=admin_headers)
    assert resp_books.status_code == 200
    assert resp_books.json()["total"] == 12


@pytest.mark.asyncio
async def test_rbac_require_roles_and_optional_user(
    db_session: AsyncSession,
    student_headers: dict[str, str],
    engineer_headers: dict[str, str],
    admin_headers: dict[str, str],
) -> None:
    probe_app = FastAPI()

    async def _override_db():
        yield db_session

    probe_app.dependency_overrides[get_db] = _override_db

    @probe_app.get("/admin-only")
    async def admin_only(user: User = Depends(require_roles("admin"))) -> dict[str, str]:
        return {"role": user.role}

    @probe_app.get("/eng-or-admin")
    async def eng_or_admin(
        user: User = Depends(require_roles("engineer", "admin")),
    ) -> dict[str, str]:
        return {"role": user.role}

    @probe_app.get("/optional")
    async def optional_route(user: User | None = Depends(get_optional_user)) -> dict[str, str]:
        return {"username": user.username if user else "anonymous"}

    transport = ASGITransport(app=probe_app)
    async with AsyncClient(transport=transport, base_url="http://testserver") as probe_client:
        # Admin-only route
        assert (await probe_client.get("/admin-only", headers=student_headers)).status_code == 403
        assert (await probe_client.get("/admin-only", headers=engineer_headers)).status_code == 403
        resp_admin = await probe_client.get("/admin-only", headers=admin_headers)
        assert resp_admin.status_code == 200
        assert resp_admin.json() == {"role": "admin"}

        # Engineer or Admin route
        assert (await probe_client.get("/eng-or-admin", headers=student_headers)).status_code == 403
        assert (await probe_client.get("/eng-or-admin", headers=engineer_headers)).status_code == 200
        assert (await probe_client.get("/eng-or-admin", headers=admin_headers)).status_code == 200

        # Optional auth route
        resp_anon = await probe_client.get("/optional")
        assert resp_anon.status_code == 200
        assert resp_anon.json() == {"username": "anonymous"}

        resp_auth = await probe_client.get("/optional", headers=student_headers)
        assert resp_auth.status_code == 200
        assert resp_auth.json() == {"username": "student_uz"}


def test_security_and_config_helpers() -> None:
    assert verify_password("anything", "not-a-valid-argon2-hash") is False

    cfg_async = Settings(
        DATABASE_URL="postgresql+asyncpg://u:p@localhost:5432/db",
        CORS_ORIGINS="http://a.test, http://b.test ",
        GEMINI_API_KEY="",
    )
    assert cfg_async.sync_database_url == "postgresql+psycopg://u:p@localhost:5432/db"
    assert cfg_async.cors_origins_list == ["http://a.test", "http://b.test"]
    assert cfg_async.ai_mode == "deterministic"

    cfg_plain = Settings(
        DATABASE_URL="postgresql://u:p@localhost:5432/db",
        GEMINI_API_KEY="test-key",
    )
    assert cfg_plain.sync_database_url == "postgresql+psycopg://u:p@localhost:5432/db"
    assert cfg_plain.ai_mode == "gemini"
