"""Authentication and user profile Pydantic v2 schemas (username + password, email optional)."""

import re
from datetime import datetime
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

_USERNAME_RE = re.compile(r"^[a-zA-Z0-9_.-]{3,64}$")


class RegisterRequest(BaseModel):
    """Public self-registration payload using username + password (email optional)."""

    username: str | None = Field(default=None, min_length=3, max_length=64)
    email: str | None = Field(default=None, max_length=255)
    full_name: str = Field(..., min_length=2, max_length=150)
    password: str = Field(..., min_length=6, max_length=128)
    preferred_lang: Literal["uz", "ru", "en"] = "uz"
    role: Literal["student", "engineer"] = "student"

    @field_validator("username")
    @classmethod
    def normalize_username(cls, value: str | None) -> str | None:
        if value is None:
            return None
        cleaned = value.strip().lower()
        if not _USERNAME_RE.match(cleaned):
            raise ValueError(
                "Login 3–64 belgi (lotin harf, raqam, _, ., -) bo'lishi kerak"
            )
        return cleaned

    @field_validator("email")
    @classmethod
    def normalize_email(cls, value: str | None) -> str | None:
        if value is None:
            return None
        cleaned = value.strip().lower()
        return cleaned or None

    @field_validator("full_name")
    @classmethod
    def strip_full_name(cls, value: str) -> str:
        cleaned = value.strip()
        if len(cleaned) < 2:
            raise ValueError("Full name must contain at least 2 non-whitespace characters")
        return cleaned

    @model_validator(mode="after")
    def ensure_username_or_email(self) -> "RegisterRequest":
        if not self.username:
            if self.email:
                prefix = re.sub(r"[^a-zA-Z0-9_.-]", "", self.email.split("@")[0]).lower()
                self.username = prefix if len(prefix) >= 3 else f"user_{prefix or 'eea'}"
            else:
                raise ValueError("Login (username) kiritilishi shart")
        return self


class LoginRequest(BaseModel):
    """Username (or legacy email) and password login payload."""

    username: str | None = Field(default=None, min_length=1, max_length=255)
    email: str | None = Field(default=None, max_length=255)
    password: str = Field(..., min_length=1, max_length=128)

    @model_validator(mode="after")
    def resolve_identifier(self) -> "LoginRequest":
        ident = (self.username or self.email or "").strip().lower()
        if not ident:
            raise ValueError("Login kiritilishi shart")
        self.username = ident
        return self


class RefreshRequest(BaseModel):
    """Refresh token rotation payload."""

    refresh_token: str = Field(..., min_length=1)


class LogoutRequest(BaseModel):
    """Logout payload revoking the supplied refresh token."""

    refresh_token: str = Field(..., min_length=1)


class UserResponse(BaseModel):
    """Publicly safe authenticated user profile representation."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    username: str
    email: str | None = None
    full_name: str
    role: Literal["student", "engineer", "admin"]
    preferred_lang: Literal["uz", "ru", "en"]
    is_active: bool
    last_login_at: datetime | None = None
    last_seen_at: datetime | None = None
    login_count: int = 0
    created_at: datetime


class TokenResponse(BaseModel):
    """JWT access + refresh token pair."""

    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class AuthResponse(TokenResponse):
    """Token pair plus user profile returned on register and login."""

    user: UserResponse


class LogoutResponse(BaseModel):
    """Confirmation payload after token revocation."""

    status: str = "logged_out"


class UserUpdateRequest(BaseModel):
    """Profile update payload for PATCH /api/v1/auth/me."""

    full_name: str | None = Field(default=None, min_length=2, max_length=150)
    preferred_lang: Literal["uz", "ru", "en"] | None = None

    @field_validator("full_name")
    @classmethod
    def strip_optional_full_name(cls, value: str | None) -> str | None:
        if value is None:
            return None
        cleaned = value.strip()
        if len(cleaned) < 2:
            raise ValueError("Full name must contain at least 2 non-whitespace characters")
        return cleaned
