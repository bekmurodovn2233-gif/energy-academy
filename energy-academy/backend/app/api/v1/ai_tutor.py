"""Classic AI Engineering Tutor router (/api/v1/ai-tutor)."""

from datetime import datetime, timedelta, timezone
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.deps import get_current_user, get_db
from app.core.rate_limit import enforce_research_rate_limit
from app.models.core import AIConversation, AIMessage, User
from app.schemas.ai_tutor import (
    ChatRequest,
    ChatResponse,
    ConversationCreate,
    ConversationDetailOut,
    ConversationListResponse,
    ConversationOut,
    MessageOut,
    TopicModule,
)
from app.services.ai_tutor import generate_tutor_reply

router = APIRouter(prefix="/ai-tutor", tags=["ai-tutor"])

_DEFAULT_TITLES: dict[str, str] = {
    "thermal": "Thermal Power Engineering Session",
    "solar": "Solar PV Engineering Session",
    "electrical": "Electrical Power Engineering Session",
    "audit": "Energy Audit Session",
    "general": "Energy Engineering Tutor Session",
}


@router.get("/conversations", response_model=ConversationListResponse)
async def list_conversations(
    topic_module: TopicModule | None = Query(default=None),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> ConversationListResponse:
    """List AI Tutor conversations owned by the authenticated user."""
    filters = [AIConversation.user_id == current_user.id]
    if topic_module is not None:
        filters.append(AIConversation.topic_module == topic_module)

    total_stmt = select(func.count()).select_from(AIConversation).where(*filters)
    total = int((await db.execute(total_stmt)).scalar_one())

    items_stmt = (
        select(AIConversation)
        .where(*filters)
        .order_by(AIConversation.updated_at.desc())
        .limit(limit)
        .offset(offset)
    )
    rows = (await db.execute(items_stmt)).scalars().all()

    return ConversationListResponse(
        items=[ConversationOut.model_validate(row) for row in rows],
        total=total,
        limit=limit,
        offset=offset,
    )


@router.post(
    "/conversations",
    response_model=ConversationOut,
    status_code=status.HTTP_201_CREATED,
)
async def create_conversation(
    payload: ConversationCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> ConversationOut:
    """Create a new AI Tutor conversation owned by the authenticated user."""
    title = payload.title or _DEFAULT_TITLES[payload.topic_module]
    conv = AIConversation(
        user_id=current_user.id,
        topic_module=payload.topic_module,
        title=title,
    )
    db.add(conv)
    await db.commit()
    await db.refresh(conv)
    return ConversationOut.model_validate(conv)


@router.get("/conversations/{conversation_id}", response_model=ConversationDetailOut)
async def get_conversation(
    conversation_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> ConversationDetailOut:
    """Retrieve a conversation and its ordered messages if owned by the authenticated user."""
    stmt = (
        select(AIConversation)
        .options(selectinload(AIConversation.messages))
        .where(
            AIConversation.id == conversation_id,
            AIConversation.user_id == current_user.id,
        )
    )
    conv = (await db.execute(stmt)).scalar_one_or_none()
    if conv is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found",
        )
    return ConversationDetailOut.model_validate(conv)


@router.delete("/conversations/{conversation_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_conversation(
    conversation_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> Response:
    """Delete a conversation and its messages if owned by the authenticated user."""
    stmt = select(AIConversation).where(
        AIConversation.id == conversation_id,
        AIConversation.user_id == current_user.id,
    )
    conv = (await db.execute(stmt)).scalar_one_or_none()
    if conv is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found",
        )
    await db.delete(conv)
    await db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post(
    "/chat",
    response_model=ChatResponse,
    dependencies=[Depends(enforce_research_rate_limit)],
)
async def chat_with_tutor(
    payload: ChatRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> ChatResponse:
    """Send a message to the AI Engineering Tutor and persist the exchange."""
    history: list[dict[str, str]] = []
    last_ts: datetime | None = None

    if payload.conversation_id is None:
        derived_title = payload.title or payload.message[:80]
        conv = AIConversation(
            user_id=current_user.id,
            topic_module=payload.topic_module,
            title=derived_title,
        )
        db.add(conv)
        await db.flush()
    else:
        stmt = (
            select(AIConversation)
            .options(selectinload(AIConversation.messages))
            .where(
                AIConversation.id == payload.conversation_id,
                AIConversation.user_id == current_user.id,
            )
        )
        conv = (await db.execute(stmt)).scalar_one_or_none()
        if conv is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Conversation not found",
            )
        history = [
            {"role": msg.role, "content": msg.content}
            for msg in conv.messages[-10:]
        ]
        existing_timestamps = [
            msg.created_at for msg in conv.messages if msg.created_at is not None
        ]
        if existing_timestamps:
            last_ts = max(existing_timestamps)

    effective_module: TopicModule = (
        payload.topic_module if payload.topic_module != "general" else conv.topic_module  # type: ignore[assignment]
    )

    now_utc = datetime.now(timezone.utc)
    user_ts = (
        max(now_utc, last_ts + timedelta(microseconds=1))
        if last_ts is not None
        else now_utc
    )

    user_msg = AIMessage(
        conversation_id=conv.id,
        role="user",
        content=payload.message,
        engine_mode=None,
        created_at=user_ts,
    )
    db.add(user_msg)
    await db.flush()

    reply = await generate_tutor_reply(
        message=payload.message,
        lang=payload.lang,
        topic_module=effective_module,
        history=history,
    )

    assistant_ts = max(datetime.now(timezone.utc), user_ts + timedelta(microseconds=1))
    assistant_msg = AIMessage(
        conversation_id=conv.id,
        role="assistant",
        content=reply.content,
        engine_mode=reply.engine_mode,
        created_at=assistant_ts,
    )
    db.add(assistant_msg)
    conv.updated_at = assistant_ts

    await db.commit()
    await db.refresh(user_msg)
    await db.refresh(assistant_msg)

    return ChatResponse(
        conversation_id=conv.id,
        reply=assistant_msg.content,
        user_message=MessageOut.model_validate(user_msg),
        assistant_message=MessageOut.model_validate(assistant_msg),
        engine_mode=reply.engine_mode,
        formulas_used=reply.formulas_used,
        suggested_followups=reply.suggested_followups,
    )
