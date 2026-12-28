"""Pydantic v2 schemas for final exams, certificates, verification, leaderboard, and support."""

from datetime import datetime
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class ExamQuestionOptionPublic(BaseModel):
    """Single randomized option with stable original index for server-side grading."""

    option_key: int
    text_i18n: dict[str, str]


class ExamQuestionPublic(BaseModel):
    """Sanitized final exam question served in randomized order without correct answer."""

    id: str
    lesson_order: int
    question_i18n: dict[str, str]
    options: list[ExamQuestionOptionPublic]


class WeakTopicAdvice(BaseModel):
    """AI tutor weak-topic guidance after a failed or imperfect final exam attempt."""

    lesson_order: int
    lesson_title: str
    wrong_count: int
    advice_uz: str


class CertificateResponse(BaseModel):
    """Official issued certificate record."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    serial_number: str
    module_type: str
    recipient_name: str
    course_title_uz: str
    score_pct: float
    is_distinction: bool
    is_master: bool
    status: str
    revoked_reason: str | None = None
    issued_at: datetime
    pdf_url: str = ""
    verify_url: str = ""


class ExamAttemptSummary(BaseModel):
    """Summary of the user's most recent final exam attempt."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    score_pct: float
    correct_count: int
    total_questions: int
    passed: bool
    is_distinction: bool
    weak_topics: list[WeakTopicAdvice] = Field(default_factory=list)
    attempted_at: datetime
    next_retake_at: datetime | None = None


class FinalExamStatusResponse(BaseModel):
    """Final exam gating state, cooldown countdown, and randomized questions when unlocked."""

    course_slug: str
    course_title_uz: str
    module_type: str
    total_lessons: int
    completed_lessons: int
    unlocked: bool
    has_exam: bool
    time_limit_minutes: int = 20
    passing_score_pct: float = 70.0
    distinction_score_pct: float = 90.0
    cooldown_active: bool = False
    next_retake_at: datetime | None = None
    remaining_seconds: int = 0
    existing_certificate: CertificateResponse | None = None
    last_attempt: ExamAttemptSummary | None = None
    questions: list[ExamQuestionPublic] = Field(default_factory=list)


class FinalExamSubmitRequest(BaseModel):
    """Submitted answers mapping question_id -> chosen option_key."""

    answers: dict[str, int] = Field(..., min_length=1)


class FinalExamSubmitResponse(BaseModel):
    """Result of final exam grading, AI weak-topic guidance, and auto-issued certificates."""

    score_pct: float
    correct_count: int
    total_questions: int
    passed: bool
    is_distinction: bool
    weak_topics: list[WeakTopicAdvice] = Field(default_factory=list)
    ai_summary_uz: str
    next_retake_at: datetime | None = None
    certificate: CertificateResponse | None = None
    master_certificate: CertificateResponse | None = None


class MyCertificatesResponse(BaseModel):
    """User's earned certificates and 4-module Master progress."""

    certificates: list[CertificateResponse]
    completed_modules: list[str]
    total_modules: int = 4
    has_master: bool = False


class PublicVerifyResponse(BaseModel):
    """Public certificate verification payload for employers and QR scans."""

    found: bool
    serial_number: str
    status: Literal["valid", "revoked", "not_found"]
    recipient_name: str | None = None
    course_title_uz: str | None = None
    module_type: str | None = None
    score_pct: float | None = None
    is_distinction: bool = False
    is_master: bool = False
    issued_at: datetime | None = None
    revoked_reason: str | None = None
    pdf_url: str | None = None


class LeaderboardEntry(BaseModel):
    """Single row in a leaderboard tab."""

    rank: int
    full_name: str
    username: str
    score_pct: float
    certificates_count: int
    is_distinction: bool
    has_master: bool


class LeaderboardResponse(BaseModel):
    """5-tab leaderboard: overall academy + 4 engineering domains."""

    overall: list[LeaderboardEntry]
    thermal: list[LeaderboardEntry]
    solar: list[LeaderboardEntry]
    electrical: list[LeaderboardEntry]
    audit: list[LeaderboardEntry]


class SupportTicketCreateRequest(BaseModel):
    """User-submitted support or password-reset request."""

    username: str | None = Field(default=None, max_length=64)
    contact_info: str | None = Field(default=None, max_length=120)
    category: Literal["password_reset", "name_fix", "bug", "other"] = "password_reset"
    message: str = Field(..., min_length=5, max_length=1500)


class SupportTicketResponse(BaseModel):
    """Persisted support ticket returned to user or admin."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    user_id: UUID | None = None
    username: str | None = None
    contact_info: str | None = None
    category: str
    message: str
    status: str
    admin_note: str | None = None
    created_at: datetime
    resolved_at: datetime | None = None
