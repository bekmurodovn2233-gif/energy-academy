"""Shared pytest fixtures backed by real PostgreSQL (eea_test) with savepoint rollback."""

from collections.abc import AsyncGenerator

import pytest
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.pool import NullPool

from app.core.config import settings
from app.core.deps import get_db
from app.core.security import create_access_token, hash_password
from app.main import app
from app.models.core import User


@pytest.fixture
async def db_session() -> AsyncGenerator[AsyncSession, None]:
    """Provide an isolated async session against real PostgreSQL eea_test via savepoint rollback."""
    test_engine = create_async_engine(
        settings.TEST_DATABASE_URL,
        echo=False,
        poolclass=NullPool,
    )
    async with test_engine.connect() as conn:
        outer_tx = await conn.begin()
        session = AsyncSession(
            bind=conn,
            expire_on_commit=False,
            autoflush=False,
            join_transaction_mode="create_savepoint",
        )
        try:
            yield session
        finally:
            await session.close()
            await outer_tx.rollback()
    await test_engine.dispose()


@pytest.fixture
async def client(db_session: AsyncSession) -> AsyncGenerator[AsyncClient, None]:
    """Provide an HTTPX AsyncClient wired to FastAPI with get_db overridden to db_session."""

    async def _override_get_db() -> AsyncGenerator[AsyncSession, None]:
        yield db_session

    app.dependency_overrides[get_db] = _override_get_db
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://testserver") as async_client:
        yield async_client
    app.dependency_overrides.clear()


async def _create_user(
    db_session: AsyncSession,
    *,
    username: str,
    email: str | None = None,
    full_name: str,
    role: str,
    preferred_lang: str = "uz",
    password: str = "StrongPass123!",
    is_active: bool = True,
) -> User:
    user = User(
        username=username.lower(),
        email=email.lower() if email else None,
        full_name=full_name,
        password_hash=hash_password(password),
        role=role,
        preferred_lang=preferred_lang,
        is_active=is_active,
    )
    db_session.add(user)
    await db_session.commit()
    await db_session.refresh(user)
    return user


@pytest.fixture
async def student_user(db_session: AsyncSession) -> User:
    """Create a real student user in eea_test."""
    return await _create_user(
        db_session,
        username="student_uz",
        email="student@eea.uz",
        full_name="Ali Student",
        role="student",
        preferred_lang="uz",
    )


@pytest.fixture
async def engineer_user(db_session: AsyncSession) -> User:
    """Create a real engineer user in eea_test."""
    return await _create_user(
        db_session,
        username="engineer_uz",
        email="engineer@eea.uz",
        full_name="Dilshod Engineer",
        role="engineer",
        preferred_lang="ru",
    )


@pytest.fixture
async def admin_user(db_session: AsyncSession) -> User:
    """Create a real Founder admin user in eea_test."""
    return await _create_user(
        db_session,
        username="founder_admin",
        email=None,
        full_name="Sardor Founder",
        role="admin",
        preferred_lang="uz",
    )


@pytest.fixture
def student_headers(student_user: User) -> dict[str, str]:
    """Return Bearer Authorization headers for student_user."""
    token = create_access_token(user_id=student_user.id, role=student_user.role)
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def engineer_headers(engineer_user: User) -> dict[str, str]:
    """Return Bearer Authorization headers for engineer_user."""
    token = create_access_token(user_id=engineer_user.id, role=engineer_user.role)
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def admin_headers(admin_user: User) -> dict[str, str]:
    """Return Bearer Authorization headers for admin_user."""
    token = create_access_token(user_id=admin_user.id, role=admin_user.role)
    return {"Authorization": f"Bearer {token}"}
