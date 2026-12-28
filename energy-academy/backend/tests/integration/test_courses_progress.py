"""Integration tests for courses, lessons, quizzes, progress summary, and admin RBAC."""

from uuid import uuid4

import pytest
from httpx import AsyncClient
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.seed import seed_courses
from app.models.core import Course, Lesson


@pytest.mark.asyncio
async def test_seed_courses_idempotency(db_session: AsyncSession) -> None:
    """Running seed_courses twice produces 4 courses & 12 lessons with zero duplicates."""
    first = await seed_courses(db_session)
    assert first["courses_created"] == 4
    assert first["lessons_created"] == 12

    second = await seed_courses(db_session)
    assert second["courses_created"] == 0
    assert second["courses_updated"] == 4
    assert second["lessons_created"] == 0
    assert second["lessons_updated"] == 12

    courses = (await db_session.execute(select(Course))).scalars().all()
    lessons = (await db_session.execute(select(Lesson))).scalars().all()
    assert len(courses) == 4
    assert len(lessons) == 12


@pytest.mark.asyncio
async def test_catalog_filter_and_lesson_quiz_sanitization(
    client: AsyncClient,
    db_session: AsyncSession,
) -> None:
    """Catalog filtering works and public lesson quiz payloads never leak correct_index."""
    await seed_courses(db_session)

    resp = await client.get("/api/v1/courses")
    assert resp.status_code == 200
    data = resp.json()
    assert len(data["items"]) == 4
    assert all(item["lesson_count"] == 3 for item in data["items"])

    filtered = await client.get("/api/v1/courses", params={"module_type": "thermal"})
    assert filtered.status_code == 200
    items = filtered.json()["items"]
    assert len(items) == 1
    slug = items[0]["slug"]

    detail_resp = await client.get(f"/api/v1/courses/{slug}")
    assert detail_resp.status_code == 200
    course_detail = detail_resp.json()
    assert len(course_detail["lessons"]) == 3
    first_lesson = course_detail["lessons"][0]

    # Verify quiz questions sanitize correct_index and explanation_i18n
    assert len(first_lesson["quiz_questions"]) >= 3
    for q in first_lesson["quiz_questions"]:
        assert "correct_index" not in q
        assert "explanation_i18n" not in q

    lesson_resp = await client.get(f"/api/v1/courses/lessons/{first_lesson['id']}")
    assert lesson_resp.status_code == 200
    lesson_detail = lesson_resp.json()
    assert lesson_detail["course_slug"] == slug
    assert lesson_detail["module_type"] == "thermal"
    assert len(lesson_detail["formulas"]) >= 1
    for q in lesson_detail["quiz_questions"]:
        assert "correct_index" not in q

    # Unknown slug & UUID return 404
    assert (await client.get("/api/v1/courses/does-not-exist")).status_code == 404
    assert (await client.get(f"/api/v1/courses/lessons/{uuid4()}")).status_code == 404


@pytest.mark.asyncio
async def test_lesson_completion_empty_and_explicit_body(
    client: AsyncClient,
    db_session: AsyncSession,
    student_headers: dict[str, str],
) -> None:
    """Completion endpoint accepts both empty body (E2E) and explicit JSON body."""
    await seed_courses(db_session)
    lesson = (await db_session.execute(select(Lesson).limit(1))).scalar_one()

    # Unauthenticated -> 401
    unauth = await client.post(f"/api/v1/courses/lessons/{lesson.id}/complete")
    assert unauth.status_code == 401

    # Empty body -> defaults to completed=True
    empty_resp = await client.post(
        f"/api/v1/courses/lessons/{lesson.id}/complete",
        headers=student_headers,
    )
    assert empty_resp.status_code == 200
    assert empty_resp.json()["completed"] is True
    assert empty_resp.json()["completed_at"] is not None

    # Toggle back to completed=False
    toggle_resp = await client.post(
        f"/api/v1/courses/lessons/{lesson.id}/complete",
        json={"completed": False},
        headers=student_headers,
    )
    assert toggle_resp.status_code == 200
    assert toggle_resp.json()["completed"] is False
    assert toggle_resp.json()["completed_at"] is None

    # Unknown lesson -> 404
    missing = await client.post(
        f"/api/v1/courses/lessons/{uuid4()}/complete",
        headers=student_headers,
    )
    assert missing.status_code == 404


@pytest.mark.asyncio
async def test_quiz_grading_dict_and_list_formats_and_progress_summary(
    client: AsyncClient,
    db_session: AsyncSession,
    student_headers: dict[str, str],
) -> None:
    """Quiz grading supports both dict and list-shaped answers and updates progress summary."""
    await seed_courses(db_session)
    lesson = (await db_session.execute(select(Lesson).limit(1))).scalar_one()
    quiz_items = lesson.quiz_data

    # 1. Failing attempt using E2E list-of-dicts format
    wrong_list = [
        {
            "question_id": q["id"],
            "selected_index": (int(q["correct_index"]) + 1) % 4,
            "answer_index": (int(q["correct_index"]) + 1) % 4,
        }
        for q in quiz_items
    ]
    fail_resp = await client.post(
        f"/api/v1/courses/lessons/{lesson.id}/quiz",
        json={"answers": wrong_list},
        headers=student_headers,
    )
    assert fail_resp.status_code == 200
    fail_data = fail_resp.json()
    assert fail_data["passed"] is False
    assert fail_data["score_pct"] == 0.0
    assert fail_data["progress"]["attempts"] == 1
    assert fail_data["progress"]["completed"] is False

    # 2. Passing attempt using Frontend dict format
    correct_dict = {q["id"]: int(q["correct_index"]) for q in quiz_items}
    pass_resp = await client.post(
        f"/api/v1/courses/lessons/{lesson.id}/quiz",
        json={"answers": correct_dict},
        headers=student_headers,
    )
    assert pass_resp.status_code == 200
    pass_data = pass_resp.json()
    assert pass_data["passed"] is True
    assert pass_data["score_pct"] == 100.0
    assert pass_data["progress"]["attempts"] == 2
    assert pass_data["progress"]["completed"] is True
    assert all("correct_index" in r and "explanation_i18n" in r for r in pass_data["results"])

    # 3. Progress summary requires auth and reflects completed lesson & quiz score
    assert (await client.get("/api/v1/progress/summary")).status_code == 401
    summary_resp = await client.get("/api/v1/progress/summary", headers=student_headers)
    assert summary_resp.status_code == 200
    summary = summary_resp.json()
    assert summary["total_lessons"] == 12
    assert summary["completed_lessons"] == 1
    assert summary["overall_pct"] == pytest.approx(8.33, abs=0.05)
    assert summary["average_quiz_score"] == 100.0
    assert len(summary["by_module"]) == 4

    # Authenticated GET /courses reflects completed_count=1
    courses_resp = await client.get("/api/v1/courses", headers=student_headers)
    assert courses_resp.status_code == 200
    assert sum(c["completed_count"] for c in courses_resp.json()["items"]) == 1


@pytest.mark.asyncio
async def test_create_course_admin_rbac_and_aliases(
    client: AsyncClient,
    student_headers: dict[str, str],
    engineer_headers: dict[str, str],
    admin_headers: dict[str, str],
) -> None:
    """POST /courses enforces admin RBAC (401/403/201/409) and supports title/description aliases."""
    payload = {
        "slug": "custom-geothermal-course",
        "module_type": "thermal",
        "title": {
            "uz": "Geotermal Energetika",
            "ru": "Геотермальная энергетика",
            "en": "Geothermal Power Engineering",
        },
        "description": {
            "uz": "Geotermal stansiyalar asoslari",
            "ru": "Основы геотермальных станций",
            "en": "Fundamentals of geothermal power plants",
        },
        "difficulty": "advanced",
        "duration_hours": 10,
    }

    assert (await client.post("/api/v1/courses", json=payload)).status_code == 401
    assert (
        await client.post("/api/v1/courses", json=payload, headers=student_headers)
    ).status_code == 403
    assert (
        await client.post("/api/v1/courses", json=payload, headers=engineer_headers)
    ).status_code == 403

    created = await client.post("/api/v1/courses", json=payload, headers=admin_headers)
    assert created.status_code == 201
    assert created.json()["slug"] == "custom-geothermal-course"

    # Duplicate slug -> 409 Conflict
    dup = await client.post("/api/v1/courses", json=payload, headers=admin_headers)
    assert dup.status_code == 409


@pytest.mark.asyncio
async def test_quiz_malformed_answers_return_422_and_positional_list_grades(
    client: AsyncClient,
    db_session: AsyncSession,
    student_headers: dict[str, str],
) -> None:
    """Malformed selected_index payloads (list, dict, bool) return HTTP 422, never 500."""
    await seed_courses(db_session)
    lesson = (await db_session.execute(select(Lesson).limit(1))).scalar_one()
    quiz_items = lesson.quiz_data
    qid = str(quiz_items[0]["id"])

    malformed_payloads = [
        {"answers": [{"question_id": qid, "selected_index": [1, 2]}]},
        {"answers": [{"question_id": qid, "selected_index": {"x": 1}}]},
        {"answers": [{"question_id": qid, "selected_index": True}]},
        {"answers": [{"question_id": qid, "selected_index": "not-an-int"}]},
        {"answers": {qid: [1, 2]}},
        {"answers": {qid: {"x": 1}}},
        {"answers": {qid: True}},
    ]
    for body in malformed_payloads:
        resp = await client.post(
            f"/api/v1/courses/lessons/{lesson.id}/quiz",
            json=body,
            headers=student_headers,
        )
        assert resp.status_code == 422, f"Expected 422 for {body}, got {resp.status_code}"

    # Positional list[int] submission grades cleanly by index
    positional_answers = [int(q["correct_index"]) for q in quiz_items]
    pos_resp = await client.post(
        f"/api/v1/courses/lessons/{lesson.id}/quiz",
        json={"answers": positional_answers},
        headers=student_headers,
    )
    assert pos_resp.status_code == 200
    pos_data = pos_resp.json()
    assert pos_data["passed"] is True
    assert pos_data["score_pct"] == 100.0

