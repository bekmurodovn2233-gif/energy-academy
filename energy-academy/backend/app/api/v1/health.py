"""Health check endpoint verifying live PostgreSQL and pgvector connectivity."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.core.deps import get_db

router = APIRouter(tags=["health"])


@router.get("/health")
async def health_check(db: AsyncSession = Depends(get_db)) -> dict[str, object]:
    """Verify PostgreSQL connectivity, pgvector extension, and active AI mode."""
    try:
        await db.execute(text("SELECT 1"))
        ext_result = await db.execute(
            text("SELECT EXISTS(SELECT 1 FROM pg_extension WHERE extname = 'vector')")
        )
        pgvector_enabled = bool(ext_result.scalar())
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database connection failed",
        ) from exc

    return {
        "status": "ok",
        "database": "connected",
        "pgvector": pgvector_enabled,
        "ai_mode": settings.ai_mode,
    }
