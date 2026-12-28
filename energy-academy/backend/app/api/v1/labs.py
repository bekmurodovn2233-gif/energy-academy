"""3D Laboratory sessions router (/api/v1/labs)."""

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.deps import get_current_user, get_db
from app.models.core import LabSession, User
from app.schemas.labs import (
    LabSessionCreate,
    LabSessionListResponse,
    LabSessionOut,
    LabType,
)

router = APIRouter(prefix="/labs", tags=["labs"])


@router.post(
    "/sessions",
    response_model=LabSessionOut,
    status_code=status.HTTP_201_CREATED,
)
async def create_lab_session(
    payload: LabSessionCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> LabSessionOut:
    """Persist a 3D laboratory simulation snapshot for the authenticated user."""
    session = LabSession(
        user_id=current_user.id,
        lab_type=payload.lab_type,
        parameters=payload.parameters,
        metrics=payload.resolved_metrics,
        notes=payload.resolved_notes,
    )
    db.add(session)
    await db.commit()
    await db.refresh(session)
    return LabSessionOut.from_orm_session(session)


@router.get("/sessions", response_model=LabSessionListResponse)
async def list_lab_sessions(
    lab_type: LabType | None = Query(default=None),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> LabSessionListResponse:
    """List saved 3D lab sessions belonging strictly to the authenticated user."""
    filters = [LabSession.user_id == current_user.id]
    if lab_type is not None:
        filters.append(LabSession.lab_type == lab_type)

    total_stmt = select(func.count()).select_from(LabSession).where(*filters)
    total = int((await db.execute(total_stmt)).scalar_one())

    items_stmt = (
        select(LabSession)
        .where(*filters)
        .order_by(LabSession.created_at.desc())
        .limit(limit)
        .offset(offset)
    )
    rows = (await db.execute(items_stmt)).scalars().all()

    return LabSessionListResponse(
        items=[LabSessionOut.from_orm_session(row) for row in rows],
        total=total,
        limit=limit,
        offset=offset,
    )


@router.get("/sessions/{session_id}", response_model=LabSessionOut)
async def get_lab_session(
    session_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> LabSessionOut:
    """Retrieve a single saved 3D lab session if owned by the authenticated user."""
    stmt = select(LabSession).where(
        LabSession.id == session_id,
        LabSession.user_id == current_user.id,
    )
    session = (await db.execute(stmt)).scalar_one_or_none()
    if session is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Lab session not found",
        )
    return LabSessionOut.from_orm_session(session)


@router.delete("/sessions/{session_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_lab_session(
    session_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> Response:
    """Delete a saved 3D lab session if owned by the authenticated user."""
    stmt = select(LabSession).where(
        LabSession.id == session_id,
        LabSession.user_id == current_user.id,
    )
    session = (await db.execute(stmt)).scalar_one_or_none()
    if session is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Lab session not found",
        )
    await db.delete(session)
    await db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
