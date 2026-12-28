"""Pydantic v2 schemas for Interactive 3D Laboratory sessions (/api/v1/labs)."""

from datetime import datetime
from typing import Any, Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, model_validator

LabType = Literal["thermal_turbine", "solar_tracker", "substation_110kv"]


class LabSessionCreate(BaseModel):
    """Request payload to save a 3D laboratory experiment snapshot.

    Accepts both `telemetry`/`title` and `metrics`/`notes` field conventions for
    full compatibility across API clients and E2E suites.
    """

    lab_type: LabType
    name: str | None = Field(default=None, max_length=200)
    title: str | None = Field(default=None, max_length=200)
    notes: str | None = Field(default=None, max_length=2000)
    parameters: dict[str, Any] = Field(default_factory=dict)
    telemetry: dict[str, Any] | None = None
    metrics: dict[str, Any] | None = None

    @model_validator(mode="after")
    def _normalize_fields(self) -> "LabSessionCreate":
        if self.telemetry is None and self.metrics is None:
            self.telemetry = {}
            self.metrics = {}
        elif self.metrics is None:
            self.metrics = dict(self.telemetry or {})
        elif self.telemetry is None:
            self.telemetry = dict(self.metrics)

        if self.name is not None:
            cleaned_name = self.name.strip()
            self.name = cleaned_name or None
        if self.title is not None:
            cleaned_title = self.title.strip()
            self.title = cleaned_title or None
        if self.notes is not None:
            cleaned_notes = self.notes.strip()
            self.notes = cleaned_notes or None

        self.title = self.title or self.name or (self.notes[:200] if self.notes else None)
        self.notes = self.notes or self.title or self.name
        self.name = self.name or self.title
        return self

    @property
    def resolved_metrics(self) -> dict[str, Any]:
        return self.metrics if self.metrics is not None else (self.telemetry or {})

    @property
    def resolved_notes(self) -> str | None:
        return self.notes if self.notes is not None else (self.title or self.name)


class LabSessionOut(BaseModel):
    """Serialized 3D laboratory session returned to the authenticated owner."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    user_id: UUID
    lab_type: LabType
    name: str | None = None
    title: str | None = None
    notes: str | None = None
    parameters: dict[str, Any]
    metrics: dict[str, Any]
    telemetry: dict[str, Any]
    created_at: datetime

    @classmethod
    def from_orm_session(cls, obj: Any) -> "LabSessionOut":
        """Build a response DTO from a LabSession ORM instance."""
        raw_metrics = dict(obj.metrics or {})
        return cls(
            id=obj.id,
            user_id=obj.user_id,
            lab_type=obj.lab_type,
            name=obj.notes,
            title=obj.notes,
            notes=obj.notes,
            parameters=dict(obj.parameters or {}),
            metrics=raw_metrics,
            telemetry=raw_metrics,
            created_at=obj.created_at,
        )


class LabSessionListResponse(BaseModel):
    """Paginated list of user-owned 3D laboratory sessions."""

    items: list[LabSessionOut]
    total: int
    limit: int
    offset: int
