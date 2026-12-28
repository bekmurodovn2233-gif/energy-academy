"""Dimension 9 Tests — Central Agent Orchestrator (12-Step Pipeline, HITL Approvals) & ALL 13 /api/v1/research/* API Endpoints."""

from __future__ import annotations

import uuid
from pathlib import Path
from unittest.mock import patch

import httpx
import pymupdf
import pytest
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.agents.knowledge_base_agent import DocumentChunkInput, DocumentIndexPayload
from app.agents.orchestrator import AgentOrchestrator
from app.agents.research_agent import ResearchAgent
from app.api.v1.research import get_orchestrator
from app.main import app
from app.models.core import User
from app.models.research import AgentActivityLog, ApprovalQueue, ResearchDocument
from app.services.research_providers import (
    ArxivProvider,
    CrossrefProvider,
    OpenAlexProvider,
    SemanticScholarProvider,
)


def _build_mini_pdf_bytes() -> bytes:
    doc = pymupdf.open()
    page = doc.new_page()
    page.insert_text(
        (50, 60),
        "Chapter 1. Boiler Efficiency\n"
        "Steam boiler thermal efficiency formula:\n"
        "η_b = 100 - (q_2 + q_3 + q_4 + q_5 + q_6)\n"
        "Pressure 13.8 MPa, steam temperature 540 °C, enthalpy 3420 kJ/kg.",
        fontsize=11,
    )
    data = doc.tobytes()
    doc.close()
    return data


def _build_mock_orchestrator(tmp_path: Path) -> tuple[AgentOrchestrator, httpx.AsyncClient]:
    pdf_bytes = _build_mini_pdf_bytes()

    def handler(request: httpx.Request) -> httpx.Response:
        url = str(request.url)

        if "api.openalex.org/works" in url:
            return httpx.Response(
                200,
                json={
                    "meta": {"count": 3},
                    "results": [
                        # 1. OA CC-BY Russian paper with valid PDF
                        {
                            "id": "https://openalex.org/W100",
                            "display_name": "Повышение КПД парового котла на ТЭС",
                            "publication_year": 2023,
                            "language": "ru",
                            "doi": "https://doi.org/10.1000/orch.ccby",
                            "cited_by_count": 20,
                            "open_access": {"is_oa": True, "oa_url": "https://repo.test/ccby.pdf"},
                            "best_oa_location": {
                                "pdf_url": "https://repo.test/ccby.pdf",
                                "license": "cc-by",
                            },
                            "primary_location": {"source": {"display_name": "Журнал Теплоэнергетика"}},
                            "authorships": [{"author": {"display_name": "Петров А.В."}}],
                            "abstract_inverted_index": {
                                "Повышение": [0],
                                "КПД": [1],
                                "парового": [2],
                                "котла": [3],
                                "при": [4],
                                "13": [5],
                                "МПа.": [6],
                            },
                        },
                        # 2. OA paper with NO license -> triggers HITL approval_queue (needs_human_review)
                        {
                            "id": "https://openalex.org/W101",
                            "display_name": "Экономайзер парового котла без указанной лицензии",
                            "publication_year": 2022,
                            "language": "ru",
                            "doi": None,
                            "cited_by_count": 5,
                            "open_access": {"is_oa": True, "oa_url": "https://repo.test/nolic.pdf"},
                            "best_oa_location": {
                                "pdf_url": "https://repo.test/nolic.pdf",
                                "license": None,
                            },
                            "primary_location": {"source": {"display_name": "Университетский вестник"}},
                            "authorships": [{"author": {"display_name": "Иванов С.П."}}],
                            "abstract_inverted_index": {
                                "Экономайзер": [0],
                                "снижает": [1],
                                "потери": [2],
                                "тепла.": [3],
                            },
                        },
                        # 3. Copyrighted book -> excerpt_only
                        {
                            "id": "https://openalex.org/W102",
                            "display_name": "Справочник по паровым котлам (Защищено авторским правом)",
                            "publication_year": 2021,
                            "language": "ru",
                            "type": "book",
                            "doi": None,
                            "cited_by_count": 50,
                            "open_access": {"is_oa": False, "oa_url": None},
                            "best_oa_location": {"pdf_url": None, "license": "all-rights-reserved"},
                            "primary_location": {"source": {"display_name": "Энергоатомиздат"}},
                            "authorships": [{"author": {"display_name": "Резников М.И."}}],
                            "abstract_inverted_index": {
                                "Учебник": [0],
                                "по": [1],
                                "паровым": [2],
                                "котлам.": [3],
                            },
                        },
                    ],
                },
            )

        if "api.crossref.org/works/10.1000/orch.ccby" in url:
            return httpx.Response(
                200,
                json={
                    "message": {
                        "DOI": "10.1000/orch.ccby",
                        "publisher": "Теплоэнергетика",
                        "license": [{"URL": "https://creativecommons.org/licenses/by/4.0/"}],
                    }
                },
            )

        if "api.crossref.org/works" in url:
            return httpx.Response(200, json={"message": {"total-results": 0, "items": []}})

        if "api.semanticscholar.org" in url:
            return httpx.Response(429, headers={"Retry-After": "1"}, json={"error": "rate_limited"})

        if "export.arxiv.org" in url:
            return httpx.Response(
                200,
                text='<?xml version="1.0"?><feed xmlns="http://www.w3.org/2005/Atom"></feed>',
                headers={"content-type": "application/atom+xml"},
            )

        if url == "https://repo.test/ccby.pdf":
            return httpx.Response(200, content=pdf_bytes, headers={"content-type": "application/pdf"})

        if url == "https://repo.test/nolic.pdf":
            return httpx.Response(200, content=pdf_bytes, headers={"content-type": "application/pdf"})

        return httpx.Response(404)

    http_client = httpx.AsyncClient(transport=httpx.MockTransport(handler))
    s2 = SemanticScholarProvider(client=http_client)
    s2.base_backoff_seconds = 0.01
    research_agent = ResearchAgent(
        providers=[
            OpenAlexProvider(client=http_client),
            CrossrefProvider(client=http_client),
            s2,
            ArxivProvider(client=http_client),
        ]
    )
    orch = AgentOrchestrator(
        research_agent=research_agent,
        client=http_client,
        storage_dir=tmp_path / "docs",
    )
    return orch, http_client


@pytest.mark.asyncio
async def test_orchestrator_12_step_pipeline_and_hitl_approvals_including_delete_fix(
    db_session: AsyncSession,
    admin_user: User,
    tmp_path: Path,
) -> None:
    orch, http_client = _build_mock_orchestrator(tmp_path)
    try:
        with patch("app.agents.translation_agent.settings.GEMINI_API_KEY", ""), patch(
            "app.agents.tutor_agent.settings.GEMINI_API_KEY", ""
        ):
            job, docs = await orch.run_research_pipeline(
                db_session,
                query="Bug' qozonlarining foydali ish koeffitsiyentini oshirish usullari",
                category="boilers_turbines",
                user_id=admin_user.id,
                languages=["ru", "en"],
                limit_per_provider=3,
                max_documents=5,
            )

        assert job.status in ("completed", "partial")
        assert job.current_step == 12
        assert len(docs) == 3

        # Verify all 12 steps logged in agent_activity_logs
        logs = (
            await db_session.execute(
                select(AgentActivityLog).where(AgentActivityLog.job_id == job.id)
            )
        ).scalars().all()
        logged_steps = {log.step_number for log in logs}
        assert set(range(1, 13)).issubset(logged_steps)

        # Verify 3 copyright tiers handled correctly
        modes = {d.copyright_mode for d in docs}
        assert "full_translation_permitted" in modes
        assert "needs_human_review" in modes
        assert "excerpt_only" in modes

        # Verify HITL approval queue created for uncertain OA source
        approvals = (await db_session.execute(select(ApprovalQueue))).scalars().all()
        assert len(approvals) >= 1
        pending = approvals[0]
        assert pending.status == "pending"

        # Approve HITL item -> resumes Step 8->10 & marks verified
        approved = await orch.process_approval_decision(
            db_session,
            approval_id=pending.id,
            decision="approved",
            reviewer_id=admin_user.id,
            review_note="Verified OA repository license",
        )
        assert approved.status == "approved"
        assert approved.reviewed_by == admin_user.id

        # Reject HITL item on another document
        book_doc = next(d for d in docs if d.copyright_mode == "excerpt_only")
        rej_item = ApprovalQueue(
            document_id=book_doc.id,
            action_type="verify_uncertain_source",
            reason="Manual check",
            status="pending",
        )
        db_session.add(rej_item)
        await db_session.commit()
        rejected = await orch.process_approval_decision(
            db_session,
            approval_id=rej_item.id,
            decision="rejected",
            reviewer_id=admin_user.id,
            review_note="Not eligible",
        )
        assert rejected.status == "rejected"

        # Bugfix #4: delete_verified_doc cascade delete MUST NOT raise ObjectDeletedError
        del_item = ApprovalQueue(
            document_id=book_doc.id,
            action_type="delete_verified_doc",
            reason="Remove duplicate",
            status="pending",
        )
        db_session.add(del_item)
        await db_session.commit()
        deleted_snapshot = await orch.process_approval_decision(
            db_session,
            approval_id=del_item.id,
            decision="approved",
            reviewer_id=admin_user.id,
            review_note="Approved deletion",
        )
        assert deleted_snapshot.id == del_item.id
        assert deleted_snapshot.status == "approved"
        assert deleted_snapshot.action_type == "delete_verified_doc"
    finally:
        await http_client.aclose()


@pytest.mark.asyncio
async def test_all_13_research_api_endpoints_rbac_copyright_and_validation(
    client: httpx.AsyncClient,
    db_session: AsyncSession,
    student_headers: dict[str, str],
    admin_headers: dict[str, str],
    tmp_path: Path,
) -> None:
    orch, mock_http = _build_mock_orchestrator(tmp_path)
    app.dependency_overrides[get_orchestrator] = lambda: orch

    try:
        with patch("app.agents.translation_agent.settings.GEMINI_API_KEY", ""), patch(
            "app.agents.tutor_agent.settings.GEMINI_API_KEY", ""
        ):
            # --- 0. Unauthenticated -> 401 ---
            r_unauth = await client.get("/api/v1/research/documents")
            assert r_unauth.status_code == 401

            # --- 0b. Blank/whitespace inputs -> 422 ---
            for ep, body in (
                ("/api/v1/research/search", {"query": "   "}),
                ("/api/v1/research/ask", {"query": ""}),
                ("/api/v1/research/jobs", {"query": "  "}),
                ("/api/v1/research/kb/search", {"query": "   "}),
                ("/api/v1/research/tutor/query", {"query": ""}),
                ("/api/v1/research/translate", {"text": "   "}),
            ):
                r_blank = await client.post(ep, json=body, headers=student_headers)
                assert r_blank.status_code == 422, f"Expected 422 for blank input on {ep}, got {r_blank.status_code}"

            # --- 1. POST /api/v1/research/search ---
            r_search = await client.post(
                "/api/v1/research/search",
                json={"query": "steam boiler efficiency", "category": "boilers_turbines", "limit": 5},
                headers=student_headers,
            )
            assert r_search.status_code == 200
            search_data = r_search.json()
            assert search_data["total"] >= 1
            assert len(search_data["items"]) >= 1

            # --- 2. POST /api/v1/research/ask ---
            r_ask = await client.post(
                "/api/v1/research/ask",
                json={
                    "query": "Bug' qozonlarining foydali ish koeffitsiyentini oshirish usullari",
                    "category": "boilers_turbines",
                    "lang": "uz",
                },
                headers=student_headers,
            )
            assert r_ask.status_code == 200
            ask_data = r_ask.json()
            assert len(ask_data["answer"]) >= 40
            assert len(ask_data["sources"]) >= 1
            assert len(ask_data["citations"]) >= 1
            src0 = ask_data["sources"][0]
            assert any(k in src0 and src0[k] for k in ("title", "original_title", "doi", "url"))

            # --- 3 & 4. POST /api/v1/research/jobs + GET /api/v1/research/jobs/{job_id} ---
            # Patch run_job_background so FastAPI TestClient BackgroundTasks doesn't open a separate DB pool outside savepoint
            with patch.object(orch, "run_job_background") as mock_bg:
                r_job = await client.post(
                    "/api/v1/research/jobs",
                    json={"query": "boiler economizer", "category": "boilers_turbines", "max_results": 3},
                    headers=student_headers,
                )
                assert r_job.status_code == 202
                job_data = r_job.json()
                assert job_data["id"] == job_data["job_id"]
                assert job_data["status"] == "queued"
                mock_bg.assert_called_once()

            r_job_get = await client.get(
                f"/api/v1/research/jobs/{job_data['id']}", headers=student_headers
            )
            assert r_job_get.status_code == 200
            assert r_job_get.json()["id"] == job_data["id"]

            r_job_404 = await client.get(
                f"/api/v1/research/jobs/{uuid.uuid4()}", headers=student_headers
            )
            assert r_job_404.status_code == 404

            # --- 5 & 6. GET /api/v1/research/documents + GET /api/v1/research/documents/{id} ---
            r_docs = await client.get(
                "/api/v1/research/documents?limit=10&offset=0", headers=student_headers
            )
            assert r_docs.status_code == 200
            docs_env = r_docs.json()
            assert set(docs_env.keys()) == {"items", "total", "limit", "offset"}
            assert docs_env["total"] >= 1
            doc_id = docs_env["items"][0]["id"]
            # Check all 11 required metadata fields
            for field_name in (
                "original_title",
                "uzbek_title",
                "authors",
                "publication_year",
                "publisher",
                "language",
                "doi_or_url",
                "license_info",
                "translation_status",
                "verification_status",
                "chapter_page_refs",
            ):
                assert field_name in docs_env["items"][0]

            r_doc_detail = await client.get(
                f"/api/v1/research/documents/{doc_id}", headers=student_headers
            )
            assert r_doc_detail.status_code == 200
            assert "chunks" in r_doc_detail.json()

            r_doc_404 = await client.get(
                f"/api/v1/research/documents/{uuid.uuid4()}", headers=student_headers
            )
            assert r_doc_404.status_code == 404

            # --- 7 & 8. POST /api/v1/research/translate (CC-BY + formula/SI + copyrighted excerpt_only) + GET /translations ---
            r_tr = await client.post(
                "/api/v1/research/translate",
                json={
                    "text": (
                        "Термический КПД рассчитывается по формуле η = 1 - T_2/T_1 при давлении 13 MPa, "
                        "мощности 250 kW, энтальпии 3450 kJ/kg, температуре 540 °C и выбросах CO2."
                    ),
                    "source_lang": "ru",
                    "target_lang": "uz",
                    "license": "CC-BY-4.0",
                },
                headers=student_headers,
            )
            assert r_tr.status_code == 200
            tr_data = r_tr.json()
            assert tr_data["copyright_mode"] == "full_translation_permitted"
            for tok in ("T_2/T_1", "13", "250", "3450", "540", "°C", "CO2", "MPa", "kW", "kJ/kg"):
                assert tok in tr_data["translated_text"]

            # Copyrighted book guard -> excerpt_only
            r_tr_copy = await client.post(
                "/api/v1/research/translate",
                json={
                    "text": "Защищенный авторским правом учебник по теплоэнергетике. " * 40,
                    "source_lang": "ru",
                    "target_lang": "uz",
                    "license": "All Rights Reserved",
                    "copyright_mode": "excerpt_only",
                    "is_copyrighted_book": True,
                },
                headers=student_headers,
            )
            assert r_tr_copy.status_code == 200
            copy_data = r_tr_copy.json()
            assert copy_data["copyright_mode"] == "excerpt_only"
            assert copy_data["translation_status"] == "excerpt_only"
            assert len(copy_data["translated_text"]) < len("Защищенный авторским правом учебник по теплоэнергетике. " * 40)

            r_tr_hist = await client.get("/api/v1/research/translations", headers=student_headers)
            assert r_tr_hist.status_code == 200
            hist_env = r_tr_hist.json()
            assert set(hist_env.keys()) == {"items", "total", "limit", "offset"}
            assert hist_env["total"] >= 2

            # --- 9. POST /api/v1/research/kb/search ---
            r_kb = await client.post(
                "/api/v1/research/kb/search",
                json={"query": "Bug' qozoni FIK", "limit": 5},
                headers=student_headers,
            )
            assert r_kb.status_code == 200
            assert r_kb.json()["total"] >= 1

            # --- 10. POST /api/v1/research/tutor/query ---
            r_tutor = await client.post(
                "/api/v1/research/tutor/query",
                json={"query": "Bug' qozoni FIK qanday oshiriladi?", "lang": "uz"},
                headers=student_headers,
            )
            assert r_tutor.status_code == 200
            tutor_data = r_tutor.json()
            assert len(tutor_data["answer"]) >= 20
            assert len(tutor_data["citations"]) >= 1

            # --- 11. GET /api/v1/research/monitor/activity ---
            r_mon = await client.get("/api/v1/research/monitor/activity", headers=student_headers)
            assert r_mon.status_code == 200
            mon_data = r_mon.json()
            assert {"items", "total", "limit", "offset", "rate_limits", "active_jobs", "pending_approvals_count"}.issubset(
                mon_data.keys()
            )
            assert mon_data["total"] >= 1

            # --- 12. GET /api/v1/research/approvals (accessible to student!) ---
            r_app = await client.get("/api/v1/research/approvals", headers=student_headers)
            assert r_app.status_code == 200
            app_env = r_app.json()
            assert set(app_env.keys()) == {"items", "total", "limit", "offset"}
            assert app_env["total"] >= 1
            approval_id = app_env["items"][0]["id"]

            # --- 13. POST /api/v1/research/approvals/{id}/decision ---
            # Student MUST get 403 even for random UUID (RBAC before DB lookup!)
            r_forb_rand = await client.post(
                f"/api/v1/research/approvals/{uuid.uuid4()}/decision",
                json={"decision": "approved", "notes": "attempt"},
                headers=student_headers,
            )
            assert r_forb_rand.status_code == 403

            # Student gets 403 on real approval ID too
            r_forb_real = await client.post(
                f"/api/v1/research/approvals/{approval_id}/decision",
                json={"decision": "approve", "notes": "attempt"},
                headers=student_headers,
            )
            assert r_forb_real.status_code == 403

            # Admin gets 404 on unknown UUID
            r_admin_404 = await client.post(
                f"/api/v1/research/approvals/{uuid.uuid4()}/decision",
                json={"decision": "approved"},
                headers=admin_headers,
            )
            assert r_admin_404.status_code == 404

            # Admin approves real pending item (also tests "approve" -> "approved" normalization!)
            r_admin_ok = await client.post(
                f"/api/v1/research/approvals/{approval_id}/decision",
                json={"decision": "approve", "notes": "Admin approved OA source"},
                headers=admin_headers,
            )
            assert r_admin_ok.status_code == 200
            dec_data = r_admin_ok.json()
            assert dec_data["status"] == "approved"
            assert dec_data["review_note"] == "Admin approved OA source"
    finally:
        app.dependency_overrides.pop(get_orchestrator, None)
        await mock_http.aclose()
