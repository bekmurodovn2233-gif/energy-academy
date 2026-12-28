"""Pydantic v2 schemas for Classic AI Engineering Tutor (/api/v1/ai-tutor)."""

from datetime import datetime
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator

TopicModule = Literal["thermal", "solar", "electrical", "audit", "general"]
LangCode = Literal["uz", "ru", "en"]
EngineMode = Literal["gemini", "deterministic"]
MessageRole = Literal["user", "assistant"]


class ConversationCreate(BaseModel):
    """Payload to start a new AI Engineering Tutor conversation."""

    topic_module: TopicModule = "general"
    title: str | None = Field(default=None, max_length=200)
    lang: LangCode | None = None

    @field_validator("title")
    @classmethod
    def _strip_title(cls, value: str | None) -> str | None:
        if value is None:
            return None
        cleaned = value.strip()
        return cleaned or None


class MessageOut(BaseModel):
    """Serialized individual chat message."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    conversation_id: UUID
    role: MessageRole
    content: str
    engine_mode: str | None = None
    created_at: datetime


class ConversationOut(BaseModel):
    """Serialized AI Tutor conversation metadata."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    user_id: UUID
    topic_module: TopicModule
    title: str
    created_at: datetime
    updated_at: datetime


class ConversationDetailOut(ConversationOut):
    """Conversation metadata together with ordered chat messages."""

    messages: list[MessageOut] = Field(default_factory=list)


class ConversationListResponse(BaseModel):
    """Paginated list of user-owned AI Tutor conversations."""

    items: list[ConversationOut]
    total: int
    limit: int
    offset: int


class ChatRequest(BaseModel):
    """Request payload for sending a message to the AI Engineering Tutor."""

    conversation_id: UUID | None = None
    message: str = Field(..., min_length=1, max_length=4000)
    lang: LangCode = "uz"
    topic_module: TopicModule = "general"
    title: str | None = Field(default=None, max_length=200)

    @field_validator("message")
    @classmethod
    def _validate_message(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Message cannot be empty or whitespace only")
        return cleaned

    @field_validator("title")
    @classmethod
    def _clean_title(cls, value: str | None) -> str | None:
        if value is None:
            return None
        cleaned = value.strip()
        return cleaned or None


class ChatResponse(BaseModel):
    """Structured AI Engineering Tutor response with engine mode and formulas."""

    conversation_id: UUID
    reply: str
    user_message: MessageOut
    assistant_message: MessageOut
    engine_mode: EngineMode
    formulas_used: list[str] = Field(default_factory=list)
    suggested_followups: list[str] = Field(default_factory=list)
