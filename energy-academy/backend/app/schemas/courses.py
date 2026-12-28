"""Pydantic v2 schemas for courses, lessons, quizzes, and user learning progress."""

from datetime import datetime
from typing import Any, Literal
from uuid import UUID

from pydantic import AliasChoices, BaseModel, ConfigDict, Field, field_validator

CourseModuleType = Literal["thermal", "solar", "electrical", "audit"]
CourseDifficulty = Literal["beginner", "intermediate", "advanced"]


class I18nText(BaseModel):
    """Trilingual text bundle (Uzbek Latin, Russian, English)."""

    uz: str = Field(..., min_length=1)
    ru: str = Field(..., min_length=1)
    en: str = Field(..., min_length=1)


class FormulaItem(BaseModel):
    """Structured engineering formula reference displayed inside a lesson."""

    symbol: str
    expression: str
    unit: str
    description_i18n: dict[str, str]


class QuizQuestionPublic(BaseModel):
    """Public quiz question payload — intentionally omits correct_index & explanation."""

    id: str
    question_i18n: dict[str, str]
    options_i18n: dict[str, list[str]]


class UserProgressResponse(BaseModel):
    """Per-lesson user completion and quiz score record."""

    model_config = ConfigDict(from_attributes=True)

    lesson_id: UUID
    completed: bool
    quiz_score: float | None = None
    attempts: int = 0
    completed_at: datetime | None = None
    updated_at: datetime | None = None


class LessonSummary(BaseModel):
    """Lesson representation returned inside a course detail view."""

    id: UUID
    course_id: UUID
    order_index: int
    title_i18n: dict[str, str]
    content_i18n: dict[str, str]
    formulas: list[dict[str, object]] = Field(default_factory=list)
    quiz_questions: list[QuizQuestionPublic] = Field(default_factory=list)
    progress: UserProgressResponse | None = None


class LessonDetail(LessonSummary):
    """Full lesson detail including parent course slug & module type."""

    course_slug: str
    module_type: CourseModuleType


class CourseSummary(BaseModel):
    """Course card summary with lesson counts and authenticated user's completion stats."""

    id: UUID
    slug: str
    module_type: CourseModuleType
    title_i18n: dict[str, str]
    description_i18n: dict[str, str]
    difficulty: CourseDifficulty
    duration_hours: int
    linked_lab: str | None = None
    order_index: int
    lesson_count: int = 0
    completed_count: int = 0
    progress_pct: float = 0.0


class CourseListResponse(BaseModel):
    """Course catalog envelope."""

    items: list[CourseSummary]


class CourseDetail(CourseSummary):
    """Full course detail with ordered lessons."""

    lessons: list[LessonSummary] = Field(default_factory=list)


class CourseCreate(BaseModel):
    """Admin-only course creation payload."""

    model_config = ConfigDict(populate_by_name=True)

    slug: str = Field(..., min_length=3, max_length=100, pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
    module_type: CourseModuleType
    title_i18n: I18nText = Field(..., validation_alias=AliasChoices("title_i18n", "title"))
    description_i18n: I18nText = Field(
        ..., validation_alias=AliasChoices("description_i18n", "description")
    )
    difficulty: CourseDifficulty = "intermediate"
    duration_hours: int = Field(default=6, ge=1, le=200)
    linked_lab: str | None = Field(default=None, max_length=50)
    order_index: int = Field(default=0, ge=0, le=1000)

    @field_validator("slug")
    @classmethod
    def lowercase_slug(cls, value: str) -> str:
        return value.strip().lower()


class LessonCompleteRequest(BaseModel):
    """Payload to mark a lesson completed or incomplete."""

    completed: bool = True


def _coerce_answer_index(value: Any) -> int:
    """Coerce a quiz answer index to int, rejecting booleans and non-scalar types."""
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError("selected_index must be an integer")
    try:
        return int(value)
    except (TypeError, ValueError) as exc:
        raise ValueError("selected_index must be an integer") from exc


class QuizSubmissionRequest(BaseModel):
    """Payload containing selected option indices keyed by question ID."""

    answers: dict[str, int] = Field(..., min_length=1)

    @field_validator("answers", mode="before")
    @classmethod
    def normalize_answers(cls, value: Any) -> Any:
        if isinstance(value, dict):
            return {str(k): _coerce_answer_index(v) for k, v in value.items()}
        if isinstance(value, list):
            normalized: dict[str, int] = {}
            for idx, item in enumerate(value):
                if isinstance(item, dict):
                    qid = item.get("question_id")
                    if qid is None:
                        raise ValueError("Each answer item must include 'question_id'")
                    sel = item.get("selected_index")
                    if sel is None:
                        sel = item.get("answer_index")
                    if sel is None:
                        raise ValueError(
                            "Each answer item must include 'selected_index' or 'answer_index'"
                        )
                    normalized[str(qid)] = _coerce_answer_index(sel)
                elif isinstance(item, int) and not isinstance(item, bool):
                    normalized[str(idx)] = item
                else:
                    raise ValueError("Invalid answer list item format")
            return normalized
        return value


class QuizQuestionResult(BaseModel):
    """Per-question grading feedback returned after quiz submission."""

    question_id: str
    selected_index: int | None
    is_correct: bool
    correct_index: int
    explanation_i18n: dict[str, str]


class QuizSubmissionResponse(BaseModel):
    """Server-graded quiz result and updated user progress."""

    score_pct: float
    correct_count: int
    total_questions: int
    passed: bool
    results: list[QuizQuestionResult]
    progress: UserProgressResponse


class ModuleProgressItem(BaseModel):
    """Per-module learning progress breakdown."""

    module_type: CourseModuleType
    course_slug: str | None = None
    title_i18n: dict[str, str] = Field(default_factory=dict)
    completed_lessons: int
    total_lessons: int
    progress_pct: float
    average_quiz_score: float | None = None


class ProgressSummaryResponse(BaseModel):
    """Aggregated authenticated user learning & engineering activity summary."""

    overall_pct: float
    completed_lessons: int
    total_lessons: int
    average_quiz_score: float | None = None
    by_module: list[ModuleProgressItem]
    calculations_count: int
    lab_sessions_count: int
