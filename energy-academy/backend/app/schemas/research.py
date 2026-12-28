"""Pydantic v2 schemas for Autonomous AI Research & Engineering Agents API (/api/v1/research/*)."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal
from uuid import UUID

from pydantic import AliasChoices, BaseModel, ConfigDict, Field, field_validator, model_validator

# ---------------------------------------------------------------------------
# Locked Domain Enums (PROJECT.md)
# ---------------------------------------------------------------------------
ResearchCategory = Literal[
    "thermal_power",
    "thermodynamics",
    "boilers_turbines",
    "solar_pv",
    "bess",
    "electrical_power",
    "energy_auditing",
    "energy_efficiency",
    "heat_transfer",
    "industrial_energy",
]

CopyrightMode = Literal[
    "full_translation_permitted",
    "needs_human_review",
    "excerpt_only",
]

DocumentType = Literal["paper", "book", "thesis", "report"]
JobStatus = Literal["queued", "running", "completed", "partial", "failed"]
ApprovalActionType = Literal[
    "verify_uncertain_source",
    "approve_translation",
    "delete_verified_doc",
]
ApprovalStatus = Literal["pending", "approved", "rejected"]
LangCode = Literal["uz", "ru", "en"]


def _require_non_blank(value: str, field_name: str = "query") -> str:
    cleaned = (value or "").strip()
    if not cleaned:
        raise ValueError(f"{field_name} must not be empty or whitespace")
    return cleaned


# ---------------------------------------------------------------------------
# 1. Search & Autonomous Ask
# ---------------------------------------------------------------------------
class ResearchSearchRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    query: str = Field(min_length=1, max_length=500)
    category: ResearchCategory | None = None
    languages: list[str] = Field(default_factory=lambda: ["ru", "en"])
    providers: list[str] | None = None
    limit: int = Field(
        default=10,
        ge=1,
        le=50,
        validation_alias=AliasChoices("limit", "limit_per_provider"),
    )

    @field_validator("query")
    @classmethod
    def validate_query(cls, v: str) -> str:
        return _require_non_blank(v, "query")


class CandidatePublicationItem(BaseModel):
    original_title: str
    title: str
    authors: list[str] = Field(default_factory=list)
    publication_year: int | None = None
    publisher: str | None = None
    language: str = "ru"
    doi: str | None = None
    doi_or_url: str
    url: str
    pdf_url: str | None = None
    license_info: str | None = None
    is_oa: bool = False
    source_provider: str
    document_type: str = "paper"
    abstract_original: str | None = None
    citations_count: int = 0
    relevance_score: float = 0.5


class ProviderStatusItem(BaseModel):
    provider: str
    language: str
    status: str
    count: int = 0
    total_available: int = 0
    latency_ms: int = 0
    error_message: str | None = None


class ResearchSearchResponse(BaseModel):
    query: str
    ru_query: str
    en_query: str
    category: str | None = None
    total: int
    duplicates_removed: int = 0
    providers_queried: list[str] = Field(default_factory=list)
    provider_statuses: list[ProviderStatusItem] = Field(default_factory=list)
    items: list[CandidatePublicationItem] = Field(default_factory=list)


class ResearchAskRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    query: str = Field(min_length=1, max_length=1000)
    category: ResearchCategory | None = None
    lang: LangCode = Field(
        default="uz",
        validation_alias=AliasChoices("lang", "language"),
    )
    max_results: int = Field(default=5, ge=1, le=20)

    @field_validator("query")
    @classmethod
    def validate_query(cls, v: str) -> str:
        return _require_non_blank(v, "query")


class ResearchSourceItem(BaseModel):
    document_id: UUID
    original_title: str
    uzbek_title: str | None = None
    title: str
    authors: list[str] = Field(default_factory=list)
    publication_year: int | None = None
    publisher: str | None = None
    language: str = "ru"
    doi: str | None = None
    doi_or_url: str
    url: str
    license_info: str | None = None
    copyright_mode: str = "excerpt_only"
    verification_status: str = "verified"
    translation_status: str = "pending"
    source_provider: str | None = None
    chapter_page_refs: list[dict[str, Any]] = Field(default_factory=list)


class CitationOut(BaseModel):
    index: int
    document_id: UUID
    original_title: str
    uzbek_title: str | None = None
    title: str
    authors: list[str] = Field(default_factory=list)
    publication_year: int | None = None
    publisher: str | None = None
    language: str = "ru"
    doi_or_url: str
    url: str
    license_info: str | None = None
    chapter_page_ref: str = "Main Section"
    chapter_title: str | None = None
    page_start: int | None = None
    page_end: int | None = None
    snippet: str | None = None
    score: float | None = None
    verification_status: str = "verified"
    translation_status: str = "pending"


class ResearchAskResponse(BaseModel):
    query: str
    category: str | None = None
    lang: str = "uz"
    job_id: UUID | None = None
    answer: str
    sources: list[ResearchSourceItem] = Field(default_factory=list)
    citations: list[CitationOut] = Field(default_factory=list)
    indexed_documents_count: int = 0
    pipeline_steps_completed: int = 12
    auto_discovered: bool = False
    engine_used: str = "rag_deterministic"


# ---------------------------------------------------------------------------
# 2. Research Pipeline Jobs & Activity Logs
# ---------------------------------------------------------------------------
class ResearchJobCreateRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    query: str = Field(min_length=1, max_length=1000)
    category: ResearchCategory | None = None
    languages: list[str] = Field(default_factory=lambda: ["ru", "en"])
    max_results: int = Field(
        default=5,
        ge=1,
        le=20,
        validation_alias=AliasChoices("max_results", "max_documents"),
    )
    limit_per_provider: int = Field(default=3, ge=1, le=20)
    lang: LangCode = Field(
        default="uz",
        validation_alias=AliasChoices("lang", "language"),
    )
    auto_translate: bool = True

    @field_validator("query")
    @classmethod
    def validate_query(cls, v: str) -> str:
        return _require_non_blank(v, "query")


class AgentActivityLogItem(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    job_id: UUID | None = None
    document_id: UUID | None = None
    agent_name: str
    step_number: int | None = None
    action: str
    status: str
    duration_ms: int = 0
    details: dict[str, Any] = Field(default_factory=dict)
    error_message: str | None = None
    created_at: datetime


class ResearchJobResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)

    id: UUID
    job_id: UUID
    user_id: UUID | None = None
    query: str
    category: str | None = None
    status: JobStatus
    current_step: int = 0
    total_steps: int = 12
    stats: dict[str, Any] = Field(default_factory=dict)
    result_summary: dict[str, Any] = Field(default_factory=dict)
    created_at: datetime
    completed_at: datetime | None = None
    recent_logs: list[AgentActivityLogItem] = Field(default_factory=list)


# ---------------------------------------------------------------------------
# 3. Knowledge Base Documents (All 11 Required Metadata Fields)
# ---------------------------------------------------------------------------
class DocumentChunkItem(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    document_id: UUID
    chunk_index: int
    chapter_title: str | None = None
    page_start: int | None = None
    page_end: int | None = None
    content_original: str
    content_uzbek: str | None = None
    formulas: list[dict[str, Any]] = Field(default_factory=list)
    tables: list[dict[str, Any]] = Field(default_factory=list)


class ResearchDocumentSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    category: str | None = None
    # 11 required metadata fields (ORIGINAL_REQUEST.md § 4)
    original_title: str
    uzbek_title: str | None = None
    authors: list[str] = Field(default_factory=list)
    publication_year: int | None = None
    publisher: str | None = None
    language: str = "ru"
    doi_or_url: str
    license_info: str | None = None
    translation_status: str = "pending"
    verification_status: str = "pending"
    chapter_page_refs: list[dict[str, Any]] = Field(default_factory=list)
    # Operational fields
    doi: str | None = None
    source_provider: str | None = None
    pdf_url: str | None = None
    copyright_mode: str = "excerpt_only"
    credibility_score: float | None = None
    validation_score: float | None = None
    abstract_original: str | None = None
    summary_uzbek: str | None = None
    document_type: str = "paper"
    is_indexed: bool = False
    created_at: datetime
    updated_at: datetime


class ResearchDocumentDetail(ResearchDocumentSummary):
    chunks: list[DocumentChunkItem] = Field(default_factory=list)


class ResearchDocumentListResponse(BaseModel):
    items: list[ResearchDocumentSummary]
    total: int
    limit: int
    offset: int


# ---------------------------------------------------------------------------
# 4. Russian -> Uzbek Engineering Translation & History
# ---------------------------------------------------------------------------
class TranslateRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    text: str | None = None
    document_id: UUID | None = None
    source_lang: str = Field(default="ru", min_length=2, max_length=16)
    target_lang: str = Field(default="uz", min_length=2, max_length=16)
    license: str | None = Field(
        default=None,
        validation_alias=AliasChoices("license", "license_info"),
    )
    copyright_mode: CopyrightMode | None = None
    is_copyrighted_book: bool = False
    include_bilingual: bool = True

    @model_validator(mode="after")
    def validate_text_or_document(self) -> TranslateRequest:
        if self.text is not None:
            cleaned = self.text.strip()
            if not cleaned:
                raise ValueError("text must not be empty or whitespace")
            self.text = cleaned
        elif self.document_id is None:
            raise ValueError("Either non-empty text or document_id must be provided")
        return self


class TranslateResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    document_id: UUID | None = None
    source_lang: str
    target_lang: str
    source_text: str
    translated_text: str
    uzbek_title: str | None = None
    copyright_mode: CopyrightMode = "full_translation_permitted"
    translation_status: str = "translated"
    copyright_notice: str | None = None
    preserved_formulas: list[str] = Field(default_factory=list)
    preserved_si_units: list[str] = Field(default_factory=list)
    terminology_pairs: list[dict[str, str]] = Field(default_factory=list)
    validation_report: dict[str, Any] = Field(default_factory=dict)
    engine_used: str = "glossary_engine"
    created_at: datetime


class TranslationListResponse(BaseModel):
    items: list[TranslateResponse]
    total: int
    limit: int
    offset: int


# ---------------------------------------------------------------------------
# 5. Knowledge Base Hybrid Search & RAG AI Tutor
# ---------------------------------------------------------------------------
class KBSearchRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    query: str = Field(min_length=1, max_length=1000)
    category: ResearchCategory | None = None
    language: str | None = None
    verified_only: bool = True
    limit: int = Field(
        default=10,
        ge=1,
        le=50,
        validation_alias=AliasChoices("limit", "top_k"),
    )

    @field_validator("query")
    @classmethod
    def validate_query(cls, v: str) -> str:
        return _require_non_blank(v, "query")


class KBSearchHitItem(BaseModel):
    chunk_id: UUID
    document_id: UUID
    original_title: str
    uzbek_title: str | None = None
    authors: list[str] = Field(default_factory=list)
    publication_year: int | None = None
    publisher: str | None = None
    doi_or_url: str
    language: str = "ru"
    license_info: str | None = None
    verification_status: str = "verified"
    translation_status: str = "pending"
    copyright_mode: str = "excerpt_only"
    chapter_title: str | None = None
    page_start: int | None = None
    page_end: int | None = None
    content_original: str
    content_uzbek: str | None = None
    formulas: list[dict[str, Any]] = Field(default_factory=list)
    score: float
    rrf_score: float
    vector_distance: float | None = None
    fts_rank: float | None = None


class KBSearchResponse(BaseModel):
    query: str
    total: int
    items: list[KBSearchHitItem] = Field(default_factory=list)


class RAGQueryRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    query: str = Field(
        min_length=1,
        max_length=1500,
        validation_alias=AliasChoices("query", "question"),
    )
    lang: LangCode = Field(
        default="uz",
        validation_alias=AliasChoices("lang", "language"),
    )
    category: ResearchCategory | None = None
    top_k: int = Field(default=5, ge=1, le=15)
    auto_discover_if_sparse: bool = False

    @field_validator("query")
    @classmethod
    def validate_query(cls, v: str) -> str:
        return _require_non_blank(v, "query")


class RAGQueryResponse(BaseModel):
    query: str
    lang: str = "uz"
    answer: str
    citations: list[CitationOut] = Field(default_factory=list)
    retrieved_chunks_count: int = 0
    auto_discovered: bool = False
    ai_mode: str = "deterministic"
    engine_used: str = "rag_deterministic"


# ---------------------------------------------------------------------------
# 6. Agent Activity Monitor & HITL Approval Queue
# ---------------------------------------------------------------------------
class ProviderRateLimitItem(BaseModel):
    provider: str
    requests_made: int = 0
    rate_limit_hits: int = 0
    last_status: str = "idle"
    last_latency_ms: int = 0
    rate_limited_until: float | None = None
    last_error: str | None = None


class AgentActivityListResponse(BaseModel):
    items: list[AgentActivityLogItem]
    total: int
    limit: int
    offset: int
    rate_limits: list[ProviderRateLimitItem] = Field(default_factory=list)
    active_jobs: list[ResearchJobResponse] = Field(default_factory=list)
    pending_approvals_count: int = 0


class ApprovalItem(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    document_id: UUID
    document_title: str | None = None
    action_type: ApprovalActionType
    reason: str
    status: ApprovalStatus
    reviewed_by: UUID | None = None
    review_note: str | None = None
    created_at: datetime
    reviewed_at: datetime | None = None


class ApprovalListResponse(BaseModel):
    items: list[ApprovalItem]
    total: int
    limit: int
    offset: int


class ApprovalDecisionRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    decision: Literal["approved", "rejected"]
    notes: str | None = Field(
        default=None,
        validation_alias=AliasChoices("notes", "review_note", "note"),
        max_length=2000,
    )

    @field_validator("decision", mode="before")
    @classmethod
    def normalize_decision(cls, v: Any) -> Any:
        if isinstance(v, str):
            low = v.strip().lower()
            if low == "approve":
                return "approved"
            if low == "reject":
                return "rejected"
            return low
        return v
