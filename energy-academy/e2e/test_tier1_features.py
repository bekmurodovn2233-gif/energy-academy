"""Tier 1: Isolated happy-path E2E feature coverage for F1-F15.

Strictly opaque-box: communicates exclusively over HTTP and headless Chromium.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import httpx
import pytest

from helpers import (
    assert_bounded_number,
    assert_json_response,
    assert_non_empty_text,
    assert_pagination_envelope,
    assert_positive_number,
    extract_id,
    extract_list,
)


@pytest.mark.tier1
def test_f1_health_endpoint(http_client: httpx.Client) -> None:
    """F1: Verify /api/v1/health reports connected PostgreSQL, pgvector, and valid AI mode."""
    resp = http_client.get("/health")
    data = assert_json_response(resp, expected_statuses=(200,))
    assert data.get("status") == "ok", f"Unexpected health status: {data}"
    assert data.get("database") == "connected", f"Database not connected: {data}"
    assert data.get("pgvector") is True, f"pgvector must be True: {data}"
    assert data.get("ai_mode") in ("gemini", "deterministic"), (
        f"Unexpected ai_mode '{data.get('ai_mode')}', expected 'gemini' or 'deterministic'"
    )


@pytest.mark.tier1
def test_f2_auth_register_login_me_patch_refresh_logout(
    http_client: httpx.Client,
    register_and_login: Callable[..., dict[str, Any]],
) -> None:
    """F2: Full auth lifecycle including profile update, token refresh, and logout."""
    auth = register_and_login(role="student", preferred_lang="uz")
    headers = auth["headers"]

    me_resp = http_client.get("/auth/me", headers=headers)
    me = assert_json_response(me_resp, expected_statuses=(200,))
    assert me.get("username") == auth["username"]
    assert me.get("role") == "student"
    assert me.get("preferred_lang") == "uz"

    patch_resp = http_client.patch(
        "/auth/me",
        headers=headers,
        json={"preferred_lang": "ru"},
    )
    patched = assert_json_response(patch_resp, expected_statuses=(200,))
    assert patched.get("preferred_lang") == "ru"

    verify_me = assert_json_response(
        http_client.get("/auth/me", headers=headers),
        expected_statuses=(200,),
    )
    assert verify_me.get("preferred_lang") == "ru"

    refresh_resp = http_client.post(
        "/auth/refresh",
        json={"refresh_token": auth["refresh_token"]},
    )
    refreshed = assert_json_response(refresh_resp, expected_statuses=(200,))
    new_access = refreshed.get("access_token")
    assert isinstance(new_access, str) and len(new_access) > 10
    new_refresh = refreshed.get("refresh_token") or auth["refresh_token"]

    me_after_refresh = http_client.get(
        "/auth/me",
        headers={"Authorization": f"Bearer {new_access}"},
    )
    assert_json_response(me_after_refresh, expected_statuses=(200,))

    logout_resp = http_client.post(
        "/auth/logout",
        headers={"Authorization": f"Bearer {new_access}"},
        json={"refresh_token": new_refresh},
    )
    assert logout_resp.status_code in (200, 204), (
        f"Expected 200/204 on logout, got {logout_resp.status_code}: {logout_resp.text}"
    )


@pytest.mark.tier1
def test_f4_courses_lessons_quiz_and_progress(
    http_client: httpx.Client,
    student_auth: dict[str, Any],
) -> None:
    """F4: Browse 4 seeded courses, read lesson, complete lesson, submit quiz, verify progress."""
    headers = student_auth["headers"]

    courses_resp = http_client.get("/courses", headers=headers)
    courses_payload = assert_json_response(courses_resp, expected_statuses=(200,))
    courses = extract_list(courses_payload)
    assert len(courses) >= 4, f"Expected at least 4 seeded courses, got {len(courses)}"

    first_course = courses[0]
    slug = first_course.get("slug")
    assert isinstance(slug, str) and slug.strip(), f"Course missing slug: {first_course}"

    detail_resp = http_client.get(f"/courses/{slug}", headers=headers)
    detail = assert_json_response(detail_resp, expected_statuses=(200,))
    lessons = extract_list(detail, list_keys=("lessons", "items"))
    assert len(lessons) >= 1, f"Course '{slug}' has no lessons: {detail}"

    lesson_id = extract_id(lessons[0])
    lesson_resp = http_client.get(f"/courses/lessons/{lesson_id}", headers=headers)
    lesson = assert_json_response(lesson_resp, expected_statuses=(200,))
    assert lesson, "Lesson detail payload must not be empty"

    complete_resp = http_client.post(
        f"/courses/lessons/{lesson_id}/complete",
        headers=headers,
    )
    assert complete_resp.status_code in (200, 201), (
        f"Lesson completion failed: {complete_resp.status_code} {complete_resp.text}"
    )

    quiz_questions = (
        lesson.get("quiz")
        or lesson.get("quizzes")
        or lesson.get("quiz_questions")
        or lesson.get("questions")
        or []
    )
    if isinstance(quiz_questions, dict):
        quiz_questions = quiz_questions.get("questions") or quiz_questions.get("items") or []

    answers: list[Any] = []
    if isinstance(quiz_questions, list) and quiz_questions:
        for idx, q in enumerate(quiz_questions):
            if isinstance(q, dict):
                qid = q.get("id") or q.get("question_id") or idx
                answers.append({"question_id": qid, "selected_index": 0, "answer_index": 0})
            else:
                answers.append(0)
    else:
        answers = [{"question_id": 0, "selected_index": 0}]

    quiz_resp = http_client.post(
        f"/courses/lessons/{lesson_id}/quiz",
        headers=headers,
        json={"answers": answers},
    )
    quiz_result = assert_json_response(quiz_resp, expected_statuses=(200, 201))
    assert isinstance(quiz_result, dict)

    progress_resp = http_client.get("/progress/summary", headers=headers)
    progress = assert_json_response(progress_resp, expected_statuses=(200,))
    completed_count = assert_positive_number(
        progress,
        ("completed_lessons", "lessons_completed", "completed_count", "total_completed"),
        label="completed_lessons",
    )
    assert completed_count >= 1


@pytest.mark.tier1
def test_f5_thermal_calculator_and_history_crud(
    http_client: httpx.Client,
    student_auth: dict[str, Any],
) -> None:
    """F5: Run Thermal Rankine calculator and verify history list, get, and delete."""
    headers = student_auth["headers"]
    payload = {
        "steam_pressure_mpa": 13.0,
        "steam_temp_c": 540.0,
        "condenser_pressure_kpa": 5.0,
        "steam_mass_flow_kgs": 100.0,
        "turbine_efficiency": 0.86,
        "boiler_efficiency": 0.92,
        "generator_efficiency": 0.98,
        "fuel_lhv_mj_kg": 35.0,
        "save": True,
    }
    resp = http_client.post("/calculators/thermal", headers=headers, json=payload)
    data = assert_json_response(resp, expected_statuses=(200, 201))

    assert_positive_number(
        data,
        ("turbine_power_mw", "net_power_mw", "electrical_power_mw", "power_mw", "turbine_power_kw"),
        label="thermal power output",
    )
    eff = assert_positive_number(
        data,
        ("cycle_efficiency", "thermal_efficiency", "net_efficiency", "plant_efficiency", "efficiency_pct", "efficiency"),
        label="thermal efficiency",
    )
    assert 0.05 <= eff <= 100.0, f"Thermodynamically implausible efficiency: {eff}"

    hist_resp = http_client.get("/calculators/history", headers=headers)
    hist_payload = assert_json_response(hist_resp, expected_statuses=(200,))
    items = assert_pagination_envelope(hist_payload)
    assert len(items) >= 1, "Expected saved thermal calculation in history"

    calc_id = extract_id(data) if any(k in data for k in ("id", "calculation_id")) else extract_id(items[0])

    get_resp = http_client.get(f"/calculators/history/{calc_id}", headers=headers)
    assert_json_response(get_resp, expected_statuses=(200,))

    del_resp = http_client.delete(f"/calculators/history/{calc_id}", headers=headers)
    assert del_resp.status_code in (200, 204), f"Delete failed: {del_resp.status_code} {del_resp.text}"

    after_del = http_client.get(f"/calculators/history/{calc_id}", headers=headers)
    assert after_del.status_code == 404, f"Expected 404 after delete, got {after_del.status_code}"


@pytest.mark.tier1
def test_f6_solar_regions_and_calculator(
    http_client: httpx.Client,
    student_auth: dict[str, Any],
) -> None:
    """F6: Verify Uzbekistan PSH regions database and Solar PV engineering calculator."""
    headers = student_auth["headers"]

    regions_resp = http_client.get("/calculators/solar/regions", headers=headers)
    regions_payload = assert_json_response(regions_resp, expected_statuses=(200,))
    regions = extract_list(regions_payload)
    assert len(regions) >= 5, f"Expected >= 5 Uzbekistan PSH regions, got {len(regions)}"

    regions_blob = str(regions).lower()
    for city in ("tashkent", "samarkand", "bukhara", "nukus", "fergana"):
        assert city in regions_blob or city[:5] in regions_blob, (
            f"Expected Uzbekistan region '{city}' in /calculators/solar/regions: {regions}"
        )

    solar_payload = {
        "region": "tashkent",
        "daily_load_kwh": 50.0,
        "panel_watt_peak": 550.0,
        "performance_ratio": 0.78,
        "electricity_tariff_usd": 0.06,
        "capex_per_kwp_usd": 850.0,
        "save": True,
    }
    resp = http_client.post("/calculators/solar", headers=headers, json=solar_payload)
    data = assert_json_response(resp, expected_statuses=(200, 201))

    assert_positive_number(
        data,
        ("installed_capacity_kwp", "system_size_kwp", "capacity_kwp", "kwp", "pv_capacity_kwp"),
        label="installed_capacity_kwp",
    )
    assert_positive_number(
        data,
        ("panel_count", "num_panels", "panels_count", "panels"),
        label="panel_count",
    )
    assert_positive_number(
        data,
        ("annual_generation_kwh", "annual_yield_kwh", "yearly_generation_kwh", "annual_energy_kwh"),
        label="annual_generation_kwh",
    )


@pytest.mark.tier1
def test_f7_electrical_calculator(
    http_client: httpx.Client,
    student_auth: dict[str, Any],
) -> None:
    """F7: Verify 3-phase electrical load, voltage drop, cable sizing, and compensation."""
    headers = student_auth["headers"]
    payload = {
        "active_power_kw": 500.0,
        "voltage_kv": 10.0,
        "cos_phi": 0.82,
        "target_cos_phi": 0.95,
        "line_length_km": 2.5,
        "cable_material": "copper",
        "transformer_rated_kva": 1000.0,
        "save": True,
    }
    resp = http_client.post("/calculators/electrical", headers=headers, json=payload)
    data = assert_json_response(resp, expected_statuses=(200, 201))

    assert_positive_number(
        data,
        ("apparent_power_kva", "apparent_power_s_kva", "s_kva", "apparent_power"),
        label="apparent_power_kva",
    )
    assert_positive_number(
        data,
        ("line_current_a", "current_a", "load_current_a", "i_line_a"),
        label="line_current_a",
    )
    assert_bounded_number(
        data,
        ("voltage_drop_pct", "delta_u_pct", "voltage_drop_percent"),
        low=0.0,
        high=50.0,
        label="voltage_drop_pct",
    )
    assert_positive_number(
        data,
        ("capacitor_bank_kvar", "compensation_kvar", "qc_kvar", "reactive_compensation_kvar"),
        label="capacitor_bank_kvar",
    )


@pytest.mark.tier1
def test_f8_energy_audit_calculator(
    http_client: httpx.Client,
    student_auth: dict[str, Any],
) -> None:
    """F8: Verify ISO 50002 building envelope heat loss, SEC, and ECM ROI/CO2 calculator."""
    headers = student_auth["headers"]
    payload = {
        "floor_area_m2": 2500.0,
        "indoor_temp_c": 20.0,
        "outdoor_temp_c": -5.0,
        "annual_energy_kwh": 450000.0,
        "electricity_tariff_usd": 0.07,
        "wall_area_m2": 1200.0,
        "wall_u_value": 0.65,
        "roof_area_m2": 2500.0,
        "roof_u_value": 0.45,
        "window_area_m2": 300.0,
        "window_u_value": 2.4,
        "ecms": [
            {
                "name": "LED Lighting Upgrade",
                "category": "led",
                "capex_usd": 12000.0,
                "annual_savings_kwh": 65000.0,
            },
            {
                "name": "VFD Pump Drives",
                "category": "vfd",
                "capex_usd": 18000.0,
                "annual_savings_kwh": 90000.0,
            },
        ],
        "save": True,
    }
    resp = http_client.post("/calculators/audit", headers=headers, json=payload)
    data = assert_json_response(resp, expected_statuses=(200, 201))

    assert_positive_number(
        data,
        ("heat_loss_kw", "envelope_heat_loss_kw", "total_heat_loss_kw", "heat_loss_w", "envelope_heat_loss_w"),
        label="envelope_heat_loss",
    )
    assert_positive_number(
        data,
        ("sec_kwh_m2", "specific_energy_consumption", "sec", "eui_kwh_m2"),
        label="specific_energy_consumption",
    )
    assert_positive_number(
        data,
        ("total_co2_reduction_tons", "co2_reduction_tons", "annual_co2_savings_tons", "co2_savings_kg", "total_annual_savings_kwh"),
        label="ecm_impact",
    )


@pytest.mark.tier1
@pytest.mark.parametrize(
    ("lab_type", "params"),
    [
        ("thermal_turbine", {"steam_pressure_mpa": 13.0, "steam_temp_c": 540.0, "rpm": 3000}),
        ("solar_tracker", {"tilt_deg": 35.0, "azimuth_deg": 180.0, "irradiance_wm2": 900.0}),
        ("substation_110kv", {"primary_kv": 110.0, "secondary_kv": 10.0, "load_pct": 75.0}),
    ],
)
def test_f9_3d_lab_sessions_crud(
    http_client: httpx.Client,
    student_auth: dict[str, Any],
    lab_type: str,
    params: dict[str, Any],
) -> None:
    """F9: Create, list, inspect, and delete 3D lab sessions for all 3 locked lab types."""
    headers = student_auth["headers"]
    create_resp = http_client.post(
        "/labs/sessions",
        headers=headers,
        json={
            "lab_type": lab_type,
            "name": f"E2E {lab_type} run",
            "parameters": params,
        },
    )
    created = assert_json_response(create_resp, expected_statuses=(200, 201))
    session_id = extract_id(created)

    list_resp = http_client.get("/labs/sessions", headers=headers)
    list_payload = assert_json_response(list_resp, expected_statuses=(200,))
    items = assert_pagination_envelope(list_payload)
    assert any(extract_id(item) == session_id for item in items), (
        f"Created lab session {session_id} not found in list"
    )

    get_resp = http_client.get(f"/labs/sessions/{session_id}", headers=headers)
    fetched = assert_json_response(get_resp, expected_statuses=(200,))
    assert fetched.get("lab_type") == lab_type

    del_resp = http_client.delete(f"/labs/sessions/{session_id}", headers=headers)
    assert del_resp.status_code in (200, 204)

    after_del = http_client.get(f"/labs/sessions/{session_id}", headers=headers)
    assert after_del.status_code == 404


@pytest.mark.tier1
def test_f10_classic_ai_tutor_crud_and_chat(
    http_client: httpx.Client,
    student_auth: dict[str, Any],
) -> None:
    """F10: Create AI Tutor conversation, send engineering question, verify persistence & delete."""
    headers = student_auth["headers"]

    create_resp = http_client.post(
        "/ai-tutor/conversations",
        headers=headers,
        json={"title": "Thermal Efficiency Study", "topic_module": "thermal", "lang": "uz"},
    )
    conv = assert_json_response(create_resp, expected_statuses=(200, 201))
    conv_id = extract_id(conv)

    list_resp = http_client.get("/ai-tutor/conversations", headers=headers)
    list_payload = assert_json_response(list_resp, expected_statuses=(200,))
    convs = assert_pagination_envelope(list_payload)
    assert any(extract_id(c) == conv_id for c in convs)

    chat_resp = http_client.post(
        "/ai-tutor/chat",
        headers=headers,
        json={
            "conversation_id": conv_id,
            "message": "Rankin siklining issiqlik FIK formulasini tushuntirib bering.",
            "topic_module": "thermal",
            "lang": "uz",
        },
    )
    chat_data = assert_json_response(chat_resp, expected_statuses=(200, 201))
    reply = assert_non_empty_text(
        chat_data,
        ("reply", "answer", "response", "content", "assistant_message", "message"),
        label="ai_tutor_reply",
    )
    assert len(reply) >= 15

    detail_resp = http_client.get(f"/ai-tutor/conversations/{conv_id}", headers=headers)
    detail = assert_json_response(detail_resp, expected_statuses=(200,))
    messages = extract_list(detail, list_keys=("messages", "items"))
    assert len(messages) >= 2, f"Expected user + assistant messages persisted, got {len(messages)}"

    del_resp = http_client.delete(f"/ai-tutor/conversations/{conv_id}", headers=headers)
    assert del_resp.status_code in (200, 204)


@pytest.mark.tier1
def test_f11_autonomous_research_search_and_ask(
    research_http_client: httpx.Client,
    student_auth: dict[str, Any],
) -> None:
    """F11: Verify live scientific literature search and research/ask synthesis."""
    headers = student_auth["headers"]

    search_resp = research_http_client.post(
        "/research/search",
        headers=headers,
        json={
            "query": "steam boiler thermal efficiency",
            "category": "boilers_turbines",
            "limit": 5,
        },
    )
    search_data = assert_json_response(search_resp, expected_statuses=(200,))
    results = extract_list(search_data)
    assert len(results) >= 1, f"Expected live search results, got empty list: {search_data}"

    ask_resp = research_http_client.post(
        "/research/ask",
        headers=headers,
        json={
            "query": "Bug' qozonlarining foydali ish koeffitsiyentini oshirish usullari",
            "category": "boilers_turbines",
            "lang": "uz",
        },
    )
    ask_data = assert_json_response(ask_resp, expected_statuses=(200, 201))
    answer = assert_non_empty_text(
        ask_data,
        ("answer", "response", "summary", "synthesis", "content"),
        label="research_ask_answer",
    )
    assert len(answer) >= 20


@pytest.mark.tier1
def test_f12_research_jobs_and_ru_uz_translation(
    research_http_client: httpx.Client,
    student_auth: dict[str, Any],
) -> None:
    """F12: Launch autonomous research job, poll status, and run RU->UZ translation + history."""
    headers = student_auth["headers"]

    job_resp = research_http_client.post(
        "/research/jobs",
        headers=headers,
        json={
            "query": "thermodynamics rankine cycle steam turbine",
            "category": "thermal_power",
            "max_results": 3,
        },
    )
    job = assert_json_response(job_resp, expected_statuses=(200, 201, 202))
    job_id = extract_id(job)

    status_resp = research_http_client.get(f"/research/jobs/{job_id}", headers=headers)
    status_data = assert_json_response(status_resp, expected_statuses=(200,))
    assert_non_empty_text(status_data, ("status", "state"), label="research_job_status")

    trans_resp = research_http_client.post(
        "/research/translate",
        headers=headers,
        json={
            "text": "Термический КПД цикла Ренкина η = 1 - T_2/T_1. Давление пара P = 13 МПа, температура 540 °C.",
            "source_lang": "ru",
            "target_lang": "uz",
        },
    )
    trans_data = assert_json_response(trans_resp, expected_statuses=(200, 201))
    translated = assert_non_empty_text(
        trans_data,
        ("translated_text", "translation", "uz_text", "output_text", "text"),
        label="translated_text",
    )
    assert "540" in translated and "13" in translated, (
        f"Numeric engineering values must be preserved in translation: {translated}"
    )

    hist_resp = research_http_client.get("/research/translations", headers=headers)
    hist_data = assert_json_response(hist_resp, expected_statuses=(200,))
    translations = extract_list(hist_data)
    assert len(translations) >= 1, "Expected persisted translation in GET /research/translations"


@pytest.mark.tier1
def test_f13_knowledge_base_documents_search_and_rag_tutor(
    research_http_client: httpx.Client,
    student_auth: dict[str, Any],
) -> None:
    """F13: Inspect KB documents, execute pgvector hybrid search, and query RAG AI Tutor."""
    headers = student_auth["headers"]

    docs_resp = research_http_client.get("/research/documents", headers=headers)
    docs_payload = assert_json_response(docs_resp, expected_statuses=(200,))
    docs = assert_pagination_envelope(docs_payload)
    if docs:
        doc_id = extract_id(docs[0])
        doc_detail_resp = research_http_client.get(f"/research/documents/{doc_id}", headers=headers)
        doc_detail = assert_json_response(doc_detail_resp, expected_statuses=(200,))
        assert isinstance(doc_detail, dict)

    kb_resp = research_http_client.post(
        "/research/kb/search",
        headers=headers,
        json={"query": "steam boiler efficiency", "limit": 5},
    )
    kb_data = assert_json_response(kb_resp, expected_statuses=(200,))
    assert isinstance(extract_list(kb_data), list)

    tutor_resp = research_http_client.post(
        "/research/tutor/query",
        headers=headers,
        json={
            "query": "Bug' qozonining foydali ish koeffitsiyenti qanday oshiriladi?",
            "lang": "uz",
        },
    )
    tutor_data = assert_json_response(tutor_resp, expected_statuses=(200,))
    assert_non_empty_text(
        tutor_data,
        ("answer", "response", "reply", "content"),
        label="rag_tutor_answer",
    )


@pytest.mark.tier1
def test_f14_orchestrator_monitor_and_approvals(
    http_client: httpx.Client,
    student_auth: dict[str, Any],
) -> None:
    """F14: Verify Agent Activity Monitor and HITL Approvals listing endpoints."""
    headers = student_auth["headers"]

    monitor_resp = http_client.get("/research/monitor/activity", headers=headers)
    monitor_data = assert_json_response(monitor_resp, expected_statuses=(200,))
    assert isinstance(extract_list(monitor_data), list)

    approvals_resp = http_client.get("/research/approvals", headers=headers)
    approvals_data = assert_json_response(approvals_resp, expected_statuses=(200,))
    assert isinstance(extract_list(approvals_data), list)


@pytest.mark.tier1
@pytest.mark.browser
def test_f3_browser_home_i18n_and_auth_pages(
    browser_page: tuple[Any, list[str]],
    web_base_url: str,
) -> None:
    """F3: Render /, switch UZ/RU/EN languages, and visit /login and /register with 0 page errors."""
    page, page_errors = browser_page

    page.goto(f"{web_base_url}/", wait_until="networkidle")
    body_text = page.locator("body").inner_text().strip()
    assert len(body_text) > 20, "Home page rendered empty body"

    for lang_label in ("RU", "EN", "UZ"):
        btn = page.get_by_role("button", name=lang_label, exact=True)
        if btn.count() > 0:
            btn.first.click()
            page.wait_for_timeout(150)

    page.goto(f"{web_base_url}/login", wait_until="networkidle")
    assert page.locator("input").count() >= 2, "Login page should render username and password inputs"

    page.goto(f"{web_base_url}/register", wait_until="networkidle")
    assert page.locator("input").count() >= 3, "Register page should render registration form inputs"

    assert page_errors == [], f"Uncaught JS page errors on core pages: {page_errors}"


@pytest.mark.tier1
@pytest.mark.browser
def test_f15_browser_research_center_renders(
    browser_page: tuple[Any, list[str]],
    web_base_url: str,
) -> None:
    """F15: Verify /research-center route renders cleanly with zero uncaught page errors."""
    page, page_errors = browser_page

    page.goto(f"{web_base_url}/research-center", wait_until="networkidle")
    body_text = page.locator("body").inner_text().strip()
    assert len(body_text) > 20, "AI Research Center page rendered empty body"
    assert page_errors == [], f"Uncaught JS page errors on /research-center: {page_errors}"
