"""Tier 3: Multi-step cross-feature E2E user journeys.

Verifies data flow and state consistency across Auth, Courses/Progress,
Calculators, 3D Labs, Classic AI Tutor, and Autonomous Research / RAG KB.
"""

from __future__ import annotations

import time
from collections.abc import Callable
from typing import Any

import httpx
import pytest

from helpers import (
    assert_json_response,
    assert_non_empty_text,
    assert_pagination_envelope,
    assert_positive_number,
    extract_id,
    extract_list,
)


@pytest.mark.tier3
def test_t3_journey1_profile_lesson_quiz_calculator_history_progress(
    http_client: httpx.Client,
    register_and_login: Callable[..., dict[str, Any]],
) -> None:
    """Journey 1: Register -> PATCH preferred_lang='uz' -> Complete Lesson & Quiz -> Calculators -> History -> Progress."""
    auth = register_and_login(role="student", preferred_lang="en")
    headers = auth["headers"]

    # 1. Switch language preference to Uzbek
    patched = assert_json_response(
        http_client.patch("/auth/me", headers=headers, json={"preferred_lang": "uz"}),
        expected_statuses=(200,),
    )
    assert patched.get("preferred_lang") == "uz"

    # 2. Browse course, complete lesson, and submit quiz
    courses = extract_list(
        assert_json_response(http_client.get("/courses", headers=headers), expected_statuses=(200,))
    )
    assert len(courses) >= 4
    course_slug = courses[0]["slug"]

    course_detail = assert_json_response(
        http_client.get(f"/courses/{course_slug}", headers=headers),
        expected_statuses=(200,),
    )
    lessons = extract_list(course_detail, list_keys=("lessons", "items"))
    assert len(lessons) >= 1
    lesson_id = extract_id(lessons[0])

    lesson_detail = assert_json_response(
        http_client.get(f"/courses/lessons/{lesson_id}", headers=headers),
        expected_statuses=(200,),
    )

    comp_resp = http_client.post(f"/courses/lessons/{lesson_id}/complete", headers=headers)
    assert comp_resp.status_code in (200, 201)

    quiz_questions = (
        lesson_detail.get("quiz")
        or lesson_detail.get("quizzes")
        or lesson_detail.get("quiz_questions")
        or lesson_detail.get("questions")
        or []
    )
    if isinstance(quiz_questions, dict):
        quiz_questions = quiz_questions.get("questions") or quiz_questions.get("items") or []
    answers = [
        {"question_id": (q.get("id") if isinstance(q, dict) else idx), "selected_index": 0, "answer_index": 0}
        for idx, q in enumerate(quiz_questions)
    ] or [{"question_id": 0, "selected_index": 0}]

    quiz_resp = http_client.post(
        f"/courses/lessons/{lesson_id}/quiz",
        headers=headers,
        json={"answers": answers},
    )
    assert_json_response(quiz_resp, expected_statuses=(200, 201))

    # 3. Run Thermal and Solar calculators with persistence
    thermal_resp = http_client.post(
        "/calculators/thermal",
        headers=headers,
        json={
            "steam_pressure_mpa": 13.0,
            "steam_temp_c": 540.0,
            "condenser_pressure_kpa": 5.0,
            "steam_mass_flow_kgs": 100.0,
            "turbine_efficiency": 0.86,
            "boiler_efficiency": 0.92,
            "generator_efficiency": 0.98,
            "fuel_lhv_mj_kg": 35.0,
            "save": True,
        },
    )
    assert_json_response(thermal_resp, expected_statuses=(200, 201))

    solar_resp = http_client.post(
        "/calculators/solar",
        headers=headers,
        json={
            "region": "tashkent",
            "daily_load_kwh": 50.0,
            "panel_watt_peak": 550.0,
            "performance_ratio": 0.78,
            "electricity_tariff_usd": 0.06,
            "capex_per_kwp_usd": 850.0,
            "save": True,
        },
    )
    assert_json_response(solar_resp, expected_statuses=(200, 201))

    # 4. Verify both calculations persisted in history
    hist_payload = assert_json_response(
        http_client.get("/calculators/history", headers=headers),
        expected_statuses=(200,),
    )
    hist_items = assert_pagination_envelope(hist_payload)
    assert hist_payload["total"] >= 2 and len(hist_items) >= 2, (
        f"Expected >= 2 saved calculations in history, got total={hist_payload['total']}"
    )

    # 5. Verify dashboard progress summary reflects completion
    progress = assert_json_response(
        http_client.get("/progress/summary", headers=headers),
        expected_statuses=(200,),
    )
    completed = assert_positive_number(
        progress,
        ("completed_lessons", "lessons_completed", "completed_count", "total_completed"),
        label="completed_lessons",
    )
    assert completed >= 1


@pytest.mark.tier3
def test_t3_journey2_3d_lab_session_to_classic_ai_tutor_context(
    http_client: httpx.Client,
    engineer_auth: dict[str, Any],
) -> None:
    """Journey 2: Save thermal_turbine 3D lab session -> Query Classic AI Tutor referencing lab params -> Verify persistence."""
    headers = engineer_auth["headers"]

    lab_params = {
        "steam_pressure_mpa": 13.0,
        "steam_temp_c": 540.0,
        "condenser_pressure_kpa": 5.0,
        "rpm": 3000,
    }
    lab_created = assert_json_response(
        http_client.post(
            "/labs/sessions",
            headers=headers,
            json={
                "lab_type": "thermal_turbine",
                "name": "Journey 2 Rankine Turbine Run",
                "parameters": lab_params,
            },
        ),
        expected_statuses=(200, 201),
    )
    lab_id = extract_id(lab_created)

    lab_fetched = assert_json_response(
        http_client.get(f"/labs/sessions/{lab_id}", headers=headers),
        expected_statuses=(200,),
    )
    assert lab_fetched.get("lab_type") == "thermal_turbine"

    conv = assert_json_response(
        http_client.post(
            "/ai-tutor/conversations",
            headers=headers,
            json={
                "title": "Turbine 13 MPa / 540 C Analysis",
                "topic_module": "thermal",
                "lang": "uz",
            },
        ),
        expected_statuses=(200, 201),
    )
    conv_id = extract_id(conv)

    chat_data = assert_json_response(
        http_client.post(
            "/ai-tutor/chat",
            headers=headers,
            json={
                "conversation_id": conv_id,
                "message": (
                    "3D laboratoriyada bug' turbinasi 13 MPa bosim, 540 °C harorat va 3000 ayl/min "
                    "rejimida ishlamoqda. FIK ni oshirish uchun qanday termodinamik omillar muhim?"
                ),
                "topic_module": "thermal",
                "lang": "uz",
            },
        ),
        expected_statuses=(200, 201),
    )
    reply = assert_non_empty_text(
        chat_data,
        ("reply", "answer", "response", "content", "assistant_message", "message"),
        label="tutor_reply",
    )
    assert len(reply) >= 20

    conv_detail = assert_json_response(
        http_client.get(f"/ai-tutor/conversations/{conv_id}", headers=headers),
        expected_statuses=(200,),
    )
    messages = extract_list(conv_detail, list_keys=("messages", "items"))
    assert len(messages) >= 2, f"Expected persisted user + assistant messages, got {len(messages)}"


@pytest.mark.tier3
def test_t3_journey3_autonomous_research_kb_and_cited_rag_tutor(
    research_http_client: httpx.Client,
    engineer_auth: dict[str, Any],
) -> None:
    """Journey 3: Run Autonomous Research Job -> Verify KB Documents & Hybrid Search -> Query RAG Tutor with Citations."""
    headers = engineer_auth["headers"]

    # 1. Start autonomous research job
    job_created = assert_json_response(
        research_http_client.post(
            "/research/jobs",
            headers=headers,
            json={
                "query": "steam boiler efficiency economizer flue gas",
                "category": "boilers_turbines",
                "max_results": 3,
            },
        ),
        expected_statuses=(200, 201, 202),
    )
    job_id = extract_id(job_created)

    # Poll job status briefly until completed or timeout
    job_status_data: dict[str, Any] = job_created
    deadline = time.monotonic() + 45.0
    while time.monotonic() < deadline:
        job_status_data = assert_json_response(
            research_http_client.get(f"/research/jobs/{job_id}", headers=headers),
            expected_statuses=(200,),
        )
        status = str(job_status_data.get("status") or job_status_data.get("state") or "").lower()
        if status in ("completed", "done", "succeeded", "finished", "partial", "failed"):
            break
        time.sleep(1.5)

    final_status = str(job_status_data.get("status") or job_status_data.get("state") or "").lower()
    assert final_status not in ("failed", "error"), f"Research job {job_id} failed: {job_status_data}"

    # 2. Verify Knowledge Base documents and hybrid pgvector search
    docs_payload = assert_json_response(
        research_http_client.get("/research/documents", headers=headers),
        expected_statuses=(200,),
    )
    docs = assert_pagination_envelope(docs_payload)
    assert len(docs) >= 1, "Expected at least 1 indexed document in Knowledge Base after research job"

    kb_search_data = assert_json_response(
        research_http_client.post(
            "/research/kb/search",
            headers=headers,
            json={"query": "steam boiler efficiency economizer", "limit": 5},
        ),
        expected_statuses=(200,),
    )
    kb_hits = extract_list(kb_search_data)
    assert len(kb_hits) >= 1, f"Expected KB hybrid search hits, got: {kb_search_data}"

    # 3. Query RAG AI Tutor and assert cited response
    rag_data = assert_json_response(
        research_http_client.post(
            "/research/tutor/query",
            headers=headers,
            json={
                "query": "Bug' qozonlarining foydali ish koeffitsiyentini oshirishda ekonomayzerning roli qanday?",
                "lang": "uz",
            },
        ),
        expected_statuses=(200,),
    )
    answer = assert_non_empty_text(
        rag_data,
        ("answer", "response", "reply", "content"),
        label="rag_tutor_answer",
    )
    assert len(answer) >= 20

    citations = rag_data.get("citations") or rag_data.get("sources") or rag_data.get("references")
    assert isinstance(citations, list) and len(citations) >= 1, (
        f"Expected at least 1 source citation from RAG AI Tutor, got: {rag_data}"
    )
