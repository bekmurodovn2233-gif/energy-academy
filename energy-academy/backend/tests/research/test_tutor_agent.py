"""Dimension 8 Tests — AI Tutor Agent Citation Accuracy (1-to-1 DB Mapping, Zero Hallucinations & Auto-Discover)."""

from __future__ import annotations

import re
from unittest.mock import AsyncMock, patch

import httpx
import pytest
from sqlalchemy.ext.asyncio import AsyncSession

from app.agents.knowledge_base_agent import (
    DocumentChunkInput,
    DocumentIndexPayload,
    KnowledgeBaseAgent,
)
from app.agents.tutor_agent import AITutorAgent


@pytest.mark.asyncio
async def test_tutor_agent_exact_1_to_1_db_citations_and_zero_hallucinations(
    db_session: AsyncSession,
) -> None:
    kb = KnowledgeBaseAgent()

    doc1, _ = await kb.index_document(
        db_session,
        DocumentIndexPayload(
            dedup_hash="tutor_cit_doc_1",
            original_title="Повышение КПД паровых котлов на ТЭС",
            uzbek_title="IES bug' qozonlari FIK oshirish",
            authors=["Петров А.В.", "Смирнов Б.Г."],
            publication_year=2023,
            publisher="Теплоэнергетика",
            language="ru",
            doi_or_url="https://doi.org/10.1000/tutor.1",
            license_info="CC-BY-4.0",
            translation_status="translated",
            verification_status="verified",
            chapter_page_refs=[{"chapter": "Глава 1. Тепловой баланс", "page_start": 4, "page_end": 6}],
            category="boilers_turbines",
            copyright_mode="full_translation_permitted",
        ),
        [
            DocumentChunkInput(
                chunk_index=0,
                chapter_title="Глава 1. Тепловой баланс",
                page_start=4,
                page_end=6,
                content_original="Снижение температуры уходящих газов повышает КПД котла на 1.5-2.0%.",
                content_uzbek="Chiqindi tutun gazlari haroratini pasaytirish qozon FIKni 1.5-2.0% ga oshiradi.",
                formulas=[{"raw_text": "η_b = 100 - (q_2 + q_3 + q_4 + q_5 + q_6)"}],
            )
        ],
    )

    doc2, _ = await kb.index_document(
        db_session,
        DocumentIndexPayload(
            dedup_hash="tutor_cit_doc_2",
            original_title="Boiler Economizer and Air Preheater Optimization",
            uzbek_title="Qozon ekonomayzeri va havo qizdirgichni optimallashtirish",
            authors=["Johnson M."],
            publication_year=2024,
            publisher="Energy Engineering",
            language="en",
            doi_or_url="https://doi.org/10.1000/tutor.2",
            license_info="CC-BY-4.0",
            translation_status="translated",
            verification_status="verified",
            chapter_page_refs=[{"chapter": "Section 3. Economizer", "page_start": 12, "page_end": 12}],
            category="boilers_turbines",
            copyright_mode="full_translation_permitted",
        ),
        [
            DocumentChunkInput(
                chunk_index=0,
                chapter_title="Section 3. Economizer",
                page_start=12,
                page_end=12,
                content_original="Installing a condensing economizer recovers latent heat from flue gases.",
                content_uzbek="Kondensatsion ekonomayzer o'rnatish tutun gazlaridan issiqlikni qaytaradi.",
            )
        ],
    )

    tutor = AITutorAgent(kb_agent=kb)
    with patch("app.agents.tutor_agent.settings.GEMINI_API_KEY", ""):
        resp = await tutor.answer_research_query(
            db_session,
            "Bug' qozonlarining foydali ish koeffitsiyentini oshirish usullari",
            language="uz",
            category="boilers_turbines",
            auto_discover_if_sparse=False,
            top_k=5,
        )

    assert resp.engine_used == "rag_deterministic"
    assert len(resp.citations) == 2
    assert len(resp.answer) >= 80

    # Verify EVERY inline [N] citation maps 1-to-1 to exact DB citations (zero hallucinated indices)
    inline_indices = {int(m) for m in re.findall(r"\[(\d+)\]", resp.answer)}
    citation_indices = {c.index for c in resp.citations}
    assert inline_indices == citation_indices
    assert citation_indices == {1, 2}

    by_doc_id = {c.document_id: c for c in resp.citations}
    assert doc1.id in by_doc_id
    assert doc2.id in by_doc_id
    assert by_doc_id[doc1.id].original_title == "Повышение КПД паровых котлов на ТЭС"
    assert by_doc_id[doc1.id].authors == ["Петров А.В.", "Смирнов Б.Г."]
    assert by_doc_id[doc1.id].publication_year == 2023
    assert by_doc_id[doc1.id].doi_or_url == "https://doi.org/10.1000/tutor.1"
    assert "pp. 4-6" in by_doc_id[doc1.id].chapter_page_ref
    assert "p. 12" in by_doc_id[doc2.id].chapter_page_ref


@pytest.mark.asyncio
async def test_tutor_agent_empty_kb_and_auto_discover_and_gemini_synthesis(
    db_session: AsyncSession,
) -> None:
    kb = KnowledgeBaseAgent()
    tutor = AITutorAgent(kb_agent=kb)

    # 1. Empty KB returns helpful Uzbek message without crashing
    empty_resp = await tutor.answer_research_query(
        db_session,
        "Energiya saqlash tizimlari",
        category="bess",
        auto_discover_if_sparse=False,
    )
    assert empty_resp.citations == []
    assert len(empty_resp.answer) >= 40

    # 2. auto_discover_if_sparse=True invokes orchestrator.run_research_pipeline when KB has < 2 hits
    mock_orch = AsyncMock()
    mock_orch.run_research_pipeline = AsyncMock(return_value=(None, []))
    auto_resp = await tutor.answer_research_query(
        db_session,
        "Energiya saqlash tizimlari",
        category="bess",
        auto_discover_if_sparse=True,
        orchestrator=mock_orch,
    )
    assert auto_resp.auto_discovered is True
    mock_orch.run_research_pipeline.assert_awaited_once()

    # 3. Gemini RAG synthesis path when GEMINI_API_KEY is configured and citations exist
    await kb.index_document(
        db_session,
        DocumentIndexPayload(
            dedup_hash="tutor_gemini_doc_1",
            original_title="Battery Energy Storage Systems for Grid Stability",
            uzbek_title="Tarmoq barqarorligi uchun energiya saqlash tizimlari",
            authors=["Kim S."],
            publication_year=2024,
            publisher="IEEE",
            language="en",
            doi_or_url="https://doi.org/10.1000/bess.1",
            license_info="CC-BY-4.0",
            translation_status="translated",
            verification_status="verified",
            chapter_page_refs=[],
            category="bess",
            copyright_mode="full_translation_permitted",
        ),
        [
            DocumentChunkInput(
                chunk_index=0,
                chapter_title="Intro",
                page_start=1,
                page_end=1,
                content_original="Lithium-ion BESS improves grid frequency regulation.",
                content_uzbek="Litiy-ion BESS tarmoq chastotasini barqarorlashtiradi.",
            )
        ],
    )

    def gemini_handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            json={
                "candidates": [
                    {
                        "content": {
                            "parts": [
                                {
                                    "text": "Litiy-ion energiya saqlash tizimlari tarmoq chastotasini barqarorlashtiradi [1]."
                                }
                            ]
                        }
                    }
                ]
            },
        )

    async with httpx.AsyncClient(transport=httpx.MockTransport(gemini_handler)) as client:
        gemini_tutor = AITutorAgent(kb_agent=kb, client=client)
        with patch("app.agents.tutor_agent.settings.GEMINI_API_KEY", "fake-key"):
            gem_resp = await gemini_tutor.answer_research_query(
                db_session,
                "BESS grid stability",
                category="bess",
                auto_discover_if_sparse=False,
            )
            assert gem_resp.engine_used == "rag_gemini"
            assert "[1]" in gem_resp.answer
            assert len(gem_resp.citations) == 1
