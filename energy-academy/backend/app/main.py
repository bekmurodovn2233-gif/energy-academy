"""FastAPI application entry point for ENERGY ENGINEERING ACADEMY."""

from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select, text

from app.api.v1.router import api_v1_router
from app.core.config import settings
from app.core.database import AsyncSessionLocal, engine
from app.core.security import hash_password
from app.models.core import User


async def _bootstrap_founder_account() -> None:
    """Ensure the Founder (admin) login exists when FOUNDER_PASSWORD is configured."""
    if not settings.FOUNDER_PASSWORD.strip():
        return
    username = settings.FOUNDER_USERNAME.strip().lower()
    async with AsyncSessionLocal() as db:
        existing = (await db.execute(select(User).where(User.username == username))).scalar_one_or_none()
        if existing is None:
            db.add(
                User(
                    username=username,
                    email=None,
                    full_name=settings.FOUNDER_FULL_NAME.strip() or "Energy Academy Founder",
                    password_hash=hash_password(settings.FOUNDER_PASSWORD),
                    role="admin",
                    preferred_lang="uz",
                    is_active=True,
                )
            )
            await db.commit()


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncGenerator[None, None]:
    """Verify PostgreSQL connectivity, bootstrap Founder account, and dispose pools cleanly."""
    async with engine.connect() as conn:
        await conn.execute(text("SELECT 1"))
    try:
        await _bootstrap_founder_account()
    except Exception:
        # Tables may not be migrated yet on first boot; safe to skip until alembic upgrade head
        pass
    yield
    await engine.dispose()


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_v1_router, prefix="/api/v1")
