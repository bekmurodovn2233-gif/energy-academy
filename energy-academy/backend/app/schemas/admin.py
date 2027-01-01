"""Founder / Admin Analytics Pydantic v2 schemas."""

from datetime import datetime
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, Field


class CourseCompletionStat(BaseModel):
    course_slug: str
    module_type: str
    title_uz: str
    total_lessons: int
    users_started: int
    users_passed: int


class AdminOverviewResponse(BaseModel):
    total_users: int
    students_count: int
    engineers_count: int
    admins_count: int
    online_now_count: int  # active within last 15 minutes
    active_24h_count: int
    active_7d_count: int
    inactive_users_count: int  # >7 days or never seen
    disabled_users_count: int
    total_lessons_completed: int
    total_calculations: int
    total_lab_sessions: int
    total_ai_conversations: int
    open_books_total: int
    open_books_downloaded: int
    course_stats: list[CourseCompletionStat]
    generated_at: datetime


class AdminUserRow(BaseModel):
    id: UUID
    username: str
    email: str | None = None
    full_name: str
    role: Literal["student", "engineer", "admin"]
    preferred_lang: str
    is_active: bool
    activity_status: Literal["online", "active", "inactive"]
    login_count: int
    last_login_at: datetime | None = None
    last_seen_at: datetime | None = None
    created_at: datetime
    lessons_completed: int
    courses_passed: int
    calculations_count: int
    lab_sessions_count: int


class AdminUserListResponse(BaseModel):
    total: int
    items: list[AdminUserRow]


class AdminUserStatusUpdate(BaseModel):
    is_active: bool


class AdminResetPasswordRequest(BaseModel):
    new_password: str = Field(..., min_length=6, max_length=128)


class AdminActionResponse(BaseModel):
    status: str
    user_id: UUID
    detail: str


class AdminCertificateKpi(BaseModel):
    total_issued: int
    distinction_count: int
    master_count: int
    revoked_count: int
    top_module: str | None = None


class AdminCertificateRow(BaseModel):
    id: UUID
    serial_number: str
    user_id: UUID
    username: str
    recipient_name: str
    module_type: str
    course_title_uz: str
    score_pct: float
    is_distinction: bool
    is_master: bool
    status: Literal["valid", "revoked"]
    revoked_reason: str | None = None
    issued_at: datetime


class AdminCertificateListResponse(BaseModel):
    kpi: AdminCertificateKpi
    total: int
    items: list[AdminCertificateRow]


class AdminCertificateStatusUpdate(BaseModel):
    status: Literal["valid", "revoked"]
    reason: str | None = Field(default=None, max_length=500)


class AdminCertificateIssueRequest(BaseModel):
    user_id: UUID
    module_type: Literal["thermal", "solar", "electrical", "audit", "master"]
    score_pct: float = Field(..., ge=70.0, le=100.0)


class AdminCertificateIssueResponse(BaseModel):
    status: str
    certificate: AdminCertificateRow
