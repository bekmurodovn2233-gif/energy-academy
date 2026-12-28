"""Courses, lessons, server-graded quizzes, and learning progress REST API router."""

from datetime import UTC, datetime
from typing import Any, Literal
from uuid import UUID

from fastapi import APIRouter, Body, Depends, HTTPException, Query, status
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.deps import get_current_user, get_db, get_optional_user, require_roles
from app.models.core import CalculationHistory, Course, LabSession, Lesson, User, UserProgress
from app.schemas.courses import (
    CourseCreate,
    CourseDetail,
    CourseListResponse,
    CourseSummary,
    LessonCompleteRequest,
    LessonDetail,
    LessonSummary,
    ModuleProgressItem,
    ProgressSummaryResponse,
    QuizQuestionPublic,
    QuizQuestionResult,
    QuizSubmissionRequest,
    QuizSubmissionResponse,
    UserProgressResponse,
)

router = APIRouter(tags=["courses"])

PASSING_QUIZ_SCORE_PCT = 60.0


def _sanitize_quiz_questions(quiz_data: list[dict[str, Any]]) -> list[QuizQuestionPublic]:
    """Strip correct_index and explanation_i18n before serving quiz questions to clients."""
    sanitized: list[QuizQuestionPublic] = []
    for item in quiz_data or []:
        sanitized.append(
            QuizQuestionPublic(
                id=str(item["id"]),
                question_i18n=dict(item.get("question_i18n", {})),
                options_i18n=dict(item.get("options_i18n", {})),
            )
        )
    return sanitized


def _build_lesson_summary(
    lesson: Lesson,
    progress_map: dict[UUID, UserProgress],
) -> LessonSummary:
    prog = progress_map.get(lesson.id)
    return LessonSummary(
        id=lesson.id,
        course_id=lesson.course_id,
        order_index=lesson.order_index,
        title_i18n=lesson.title_i18n,
        content_i18n=lesson.content_i18n,
        formulas=lesson.formulas or [],
        quiz_questions=_sanitize_quiz_questions(lesson.quiz_data or []),
        progress=UserProgressResponse.model_validate(prog) if prog is not None else None,
    )


@router.get("/courses", response_model=CourseListResponse)
async def list_courses(
    module_type: Literal["thermal", "solar", "electrical", "audit"] | None = Query(default=None),
    db: AsyncSession = Depends(get_db),
    current_user: User | None = Depends(get_optional_user),
) -> CourseListResponse:
    """List engineering courses with lesson counts and authenticated user's completion stats."""
    stmt = select(Course).options(selectinload(Course.lessons)).order_by(Course.order_index.asc())
    if module_type is not None:
        stmt = stmt.where(Course.module_type == module_type)
    courses = (await db.execute(stmt)).scalars().all()

    completed_lesson_ids: set[UUID] = set()
    if current_user is not None:
        prog_stmt = select(UserProgress.lesson_id).where(
            UserProgress.user_id == current_user.id,
            UserProgress.completed.is_(True),
        )
        completed_lesson_ids = set((await db.execute(prog_stmt)).scalars().all())

    items: list[CourseSummary] = []
    for course in courses:
        lesson_count = len(course.lessons)
        completed_count = sum(1 for les in course.lessons if les.id in completed_lesson_ids)
        progress_pct = round((completed_count / lesson_count) * 100.0, 2) if lesson_count > 0 else 0.0
        items.append(
            CourseSummary(
                id=course.id,
                slug=course.slug,
                module_type=course.module_type,  # type: ignore[arg-type]
                title_i18n=course.title_i18n,
                description_i18n=course.description_i18n,
                difficulty=course.difficulty,  # type: ignore[arg-type]
                duration_hours=course.duration_hours,
                linked_lab=course.linked_lab,
                order_index=course.order_index,
                lesson_count=lesson_count,
                completed_count=completed_count,
                progress_pct=progress_pct,
            )
        )
    return CourseListResponse(items=items)


@router.post("/courses", response_model=CourseSummary, status_code=status.HTTP_201_CREATED)
async def create_course(
    payload: CourseCreate,
    db: AsyncSession = Depends(get_db),
    _: User = Depends(require_roles("admin")),
) -> CourseSummary:
    """Create a new engineering course (admin RBAC-protected)."""
    existing = (
        await db.execute(select(Course).where(Course.slug == payload.slug))
    ).scalar_one_or_none()
    if existing is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Course with slug '{payload.slug}' already exists",
        )

    course = Course(
        slug=payload.slug,
        module_type=payload.module_type,
        title_i18n=payload.title_i18n.model_dump(),
        description_i18n=payload.description_i18n.model_dump(),
        difficulty=payload.difficulty,
        duration_hours=payload.duration_hours,
        linked_lab=payload.linked_lab,
        order_index=payload.order_index,
    )
    db.add(course)
    await db.commit()
    await db.refresh(course)

    return CourseSummary(
        id=course.id,
        slug=course.slug,
        module_type=course.module_type,  # type: ignore[arg-type]
        title_i18n=course.title_i18n,
        description_i18n=course.description_i18n,
        difficulty=course.difficulty,  # type: ignore[arg-type]
        duration_hours=course.duration_hours,
        linked_lab=course.linked_lab,
        order_index=course.order_index,
        lesson_count=0,
        completed_count=0,
        progress_pct=0.0,
    )


@router.get("/courses/lessons/{lesson_id}", response_model=LessonDetail)
async def get_lesson_detail(
    lesson_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User | None = Depends(get_optional_user),
) -> LessonDetail:
    """Return full trilingual lesson content, formulas, and sanitized quiz questions."""
    stmt = select(Lesson).options(selectinload(Lesson.course)).where(Lesson.id == lesson_id)
    lesson = (await db.execute(stmt)).scalar_one_or_none()
    if lesson is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lesson not found")

    progress_map: dict[UUID, UserProgress] = {}
    if current_user is not None:
        prog = (
            await db.execute(
                select(UserProgress).where(
                    UserProgress.user_id == current_user.id,
                    UserProgress.lesson_id == lesson.id,
                )
            )
        ).scalar_one_or_none()
        if prog is not None:
            progress_map[lesson.id] = prog

    summary = _build_lesson_summary(lesson, progress_map)
    return LessonDetail(
        **summary.model_dump(),
        course_slug=lesson.course.slug,
        module_type=lesson.course.module_type,  # type: ignore[arg-type]
    )


@router.post("/courses/lessons/{lesson_id}/complete", response_model=UserProgressResponse)
async def mark_lesson_complete(
    lesson_id: UUID,
    payload: LessonCompleteRequest | None = Body(default=None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> UserProgressResponse:
    """Mark a lesson as completed or incomplete for the authenticated user."""
    completed = payload.completed if payload is not None else True
    lesson = (await db.execute(select(Lesson).where(Lesson.id == lesson_id))).scalar_one_or_none()
    if lesson is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lesson not found")

    prog = (
        await db.execute(
            select(UserProgress).where(
                UserProgress.user_id == current_user.id,
                UserProgress.lesson_id == lesson_id,
            )
        )
    ).scalar_one_or_none()

    now = datetime.now(UTC)
    if prog is None:
        prog = UserProgress(
            user_id=current_user.id,
            lesson_id=lesson_id,
            completed=completed,
            completed_at=now if completed else None,
        )
        db.add(prog)
    else:
        prog.completed = completed
        prog.completed_at = now if completed else None
        prog.updated_at = now

    await db.commit()
    await db.refresh(prog)
    return UserProgressResponse.model_validate(prog)


@router.post("/courses/lessons/{lesson_id}/quiz", response_model=QuizSubmissionResponse)
async def submit_lesson_quiz(
    lesson_id: UUID,
    payload: QuizSubmissionRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> QuizSubmissionResponse:
    """Grade quiz answers server-side and persist score & completion in user_progress."""
    lesson = (await db.execute(select(Lesson).where(Lesson.id == lesson_id))).scalar_one_or_none()
    if lesson is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lesson not found")

    quiz_items = lesson.quiz_data or []
    if not quiz_items:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="This lesson has no quiz questions",
        )

    results: list[QuizQuestionResult] = []
    correct_count = 0
    for idx, q in enumerate(quiz_items):
        qid = str(q["id"])
        correct_idx = int(q["correct_index"])
        selected_idx = payload.answers.get(qid, payload.answers.get(str(idx)))
        is_correct = selected_idx is not None and int(selected_idx) == correct_idx
        if is_correct:
            correct_count += 1
        results.append(
            QuizQuestionResult(
                question_id=qid,
                selected_index=selected_idx,
                is_correct=is_correct,
                correct_index=correct_idx,
                explanation_i18n=dict(q.get("explanation_i18n", {})),
            )
        )

    total_questions = len(quiz_items)
    score_pct = round((correct_count / total_questions) * 100.0, 2)
    passed = score_pct >= PASSING_QUIZ_SCORE_PCT

    prog = (
        await db.execute(
            select(UserProgress).where(
                UserProgress.user_id == current_user.id,
                UserProgress.lesson_id == lesson_id,
            )
        )
    ).scalar_one_or_none()

    now = datetime.now(UTC)
    if prog is None:
        prog = UserProgress(
            user_id=current_user.id,
            lesson_id=lesson_id,
            completed=passed,
            quiz_score=score_pct,
            attempts=1,
            completed_at=now if passed else None,
        )
        db.add(prog)
    else:
        prog.attempts += 1
        prog.quiz_score = score_pct
        if passed and not prog.completed:
            prog.completed = True
            prog.completed_at = now
        prog.updated_at = now

    await db.commit()
    await db.refresh(prog)

    return QuizSubmissionResponse(
        score_pct=score_pct,
        correct_count=correct_count,
        total_questions=total_questions,
        passed=passed,
        results=results,
        progress=UserProgressResponse.model_validate(prog),
    )


@router.get("/courses/{slug}", response_model=CourseDetail)
async def get_course_by_slug(
    slug: str,
    db: AsyncSession = Depends(get_db),
    current_user: User | None = Depends(get_optional_user),
) -> CourseDetail:
    """Return full course detail with ordered lessons and per-lesson user progress."""
    stmt = select(Course).options(selectinload(Course.lessons)).where(Course.slug == slug)
    course = (await db.execute(stmt)).scalar_one_or_none()
    if course is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")

    progress_map: dict[UUID, UserProgress] = {}
    if current_user is not None and course.lessons:
        lesson_ids = [les.id for les in course.lessons]
        progs = (
            await db.execute(
                select(UserProgress).where(
                    UserProgress.user_id == current_user.id,
                    UserProgress.lesson_id.in_(lesson_ids),
                )
            )
        ).scalars().all()
        progress_map = {p.lesson_id: p for p in progs}

    lesson_summaries = [_build_lesson_summary(les, progress_map) for les in course.lessons]
    lesson_count = len(lesson_summaries)
    completed_count = sum(1 for les in lesson_summaries if les.progress and les.progress.completed)
    progress_pct = round((completed_count / lesson_count) * 100.0, 2) if lesson_count > 0 else 0.0

    return CourseDetail(
        id=course.id,
        slug=course.slug,
        module_type=course.module_type,  # type: ignore[arg-type]
        title_i18n=course.title_i18n,
        description_i18n=course.description_i18n,
        difficulty=course.difficulty,  # type: ignore[arg-type]
        duration_hours=course.duration_hours,
        linked_lab=course.linked_lab,
        order_index=course.order_index,
        lesson_count=lesson_count,
        completed_count=completed_count,
        progress_pct=progress_pct,
        lessons=lesson_summaries,
    )


@router.get("/progress/summary", response_model=ProgressSummaryResponse)
async def get_progress_summary(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> ProgressSummaryResponse:
    """Return aggregated per-module and overall progress summary for the authenticated user."""
    courses = (
        await db.execute(
            select(Course).options(selectinload(Course.lessons)).order_by(Course.order_index.asc())
        )
    ).scalars().all()

    user_progs = (
        await db.execute(select(UserProgress).where(UserProgress.user_id == current_user.id))
    ).scalars().all()
    prog_by_lesson: dict[UUID, UserProgress] = {p.lesson_id: p for p in user_progs}

    by_module: list[ModuleProgressItem] = []
    total_lessons = 0
    total_completed = 0
    all_quiz_scores: list[float] = []

    for course in courses:
        les_count = len(course.lessons)
        comp_count = 0
        mod_scores: list[float] = []
        for les in course.lessons:
            p = prog_by_lesson.get(les.id)
            if p is not None:
                if p.completed:
                    comp_count += 1
                if p.quiz_score is not None:
                    mod_scores.append(p.quiz_score)
                    all_quiz_scores.append(p.quiz_score)

        total_lessons += les_count
        total_completed += comp_count
        mod_pct = round((comp_count / les_count) * 100.0, 2) if les_count > 0 else 0.0
        mod_avg = round(sum(mod_scores) / len(mod_scores), 2) if mod_scores else None
        by_module.append(
            ModuleProgressItem(
                module_type=course.module_type,  # type: ignore[arg-type]
                course_slug=course.slug,
                title_i18n=course.title_i18n,
                completed_lessons=comp_count,
                total_lessons=les_count,
                progress_pct=mod_pct,
                average_quiz_score=mod_avg,
            )
        )

    overall_pct = round((total_completed / total_lessons) * 100.0, 2) if total_lessons > 0 else 0.0
    average_quiz_score = (
        round(sum(all_quiz_scores) / len(all_quiz_scores), 2) if all_quiz_scores else None
    )

    calculations_count = int(
        (
            await db.execute(
                select(func.count(CalculationHistory.id)).where(
                    CalculationHistory.user_id == current_user.id
                )
            )
        ).scalar_one()
        or 0
    )
    lab_sessions_count = int(
        (
            await db.execute(
                select(func.count(LabSession.id)).where(LabSession.user_id == current_user.id)
            )
        ).scalar_one()
        or 0
    )

    return ProgressSummaryResponse(
        overall_pct=overall_pct,
        completed_lessons=total_completed,
        total_lessons=total_lessons,
        average_quiz_score=average_quiz_score,
        by_module=by_module,
        calculations_count=calculations_count,
        lab_sessions_count=lab_sessions_count,
    )
