"""FastAPI application entry point for ENERGY ENGINEERING ACADEMY."""

import asyncio
import logging
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select, text

from app.api.v1.router import api_v1_router
from app.core.config import settings
from app.core.database import AsyncSessionLocal, engine
from app.core.security import hash_password, verify_password
from app.models.core import User

logger = logging.getLogger("energy_academy.startup")


async def _bootstrap_founder_account() -> None:
    """Ensure Founder (admin) exists and its password stays synced with FOUNDER_PASSWORD."""
    raw_pwd = settings.FOUNDER_PASSWORD.strip()
    if not raw_pwd:
        return
    username = settings.FOUNDER_USERNAME.strip().lower()
    async with AsyncSessionLocal() as db:
        existing = (
            await db.execute(select(User).where(User.username == username))
        ).scalar_one_or_none()
        if existing is None:
            db.add(
                User(
                    username=username,
                    email=None,
                    full_name=settings.FOUNDER_FULL_NAME.strip() or "Energy Academy Founder",
                    password_hash=hash_password(raw_pwd),
                    role="admin",
                    preferred_lang="uz",
                    is_active=True,
                )
            )
            await db.commit()
        else:
            changed = False
            if not verify_password(raw_pwd, existing.password_hash):
                existing.password_hash = hash_password(raw_pwd)
                changed = True
            if existing.role != "admin":
                existing.role = "admin"
                changed = True
            if not existing.is_active:
                existing.is_active = True
                changed = True
            if changed:
                await db.commit()


async def _background_seed_all() -> None:
    """Sync the 4 official courses and 4 handbooks in the background without blocking startup."""
    try:
        from app.db.seed import seed_database
        from app.db.seed_books import seed_open_books

        async with AsyncSessionLocal() as db:
            course_stats = await seed_database(db)
            logger.info("Background course seed OK: %s", course_stats)
        async with AsyncSessionLocal() as db:
            book_stats = await seed_open_books(db)
            logger.info("Background handbook seed OK: %s", book_stats)
    except Exception as exc:  # pragma: no cover - never crash live server
        logger.warning("Background seed skipped/warned: %s", exc)


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncGenerator[None, None]:
    """Verify PostgreSQL connectivity, sync Founder account, and seed in background."""
    async with engine.connect() as conn:
        await conn.execute(text("SELECT 1"))
    try:
        await _bootstrap_founder_account()
    except Exception as exc:
        logger.warning("Founder bootstrap skipped: %s", exc)

    seed_task = asyncio.create_task(_background_seed_all())
    yield
    if not seed_task.done():
        seed_task.cancel()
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
