"""Dimension 7 Tests — Real PostgreSQL pgvector + tsvector RRF Hybrid RAG Retrieval."""

from __future__ import annotations

import pytest
from sqlalchemy.ext.asyncio import AsyncSession

from app.agents.knowledge_base_agent import (
    DocumentChunkInput,
    DocumentIndexPayload,
    KnowledgeBaseAgent,
)


async def _seed_kb_docs(db: AsyncSession) -> KnowledgeBaseAgent:
    kb = KnowledgeBaseAgent()

    # 1. Verified boiler efficiency paper (Russian + Uzbek)
    await kb.index_document(
        db,
        DocumentIndexPayload(
            dedup_hash="rag_doc_boiler_verified",
            original_title="Методы повышения КПД парового котла на ТЭС",
            uzbek_title="Bug' qozonlarining foydali ish koeffitsiyentini oshirish usullari",
            authors=["Петров А.В."],
            publication_year=2023,
            publisher="Теплоэнергетика",
            language="ru",
            doi_or_url="https://doi.org/10.1000/rag.boiler",
            license_info="CC-BY-4.0",
            translation_status="translated",
            verification_status="verified",
            chapter_page_refs=[{"chapter": "Глава 2. Экономайзер", "page_start": 10, "page_end": 12}],
            category="boilers_turbines",
            copyright_mode="full_translation_permitted",
        ),
        [
            DocumentChunkInput(
                chunk_index=0,
                chapter_title="Глава 2. Экономайзер",
                page_start=10,
                page_end=12,
                content_original="Повышение КПД парового котла за счет утилизации тепла уходящих дымовых газов в экономайзере.",
                content_uzbek="Qozon ekonomayzerida chiqindi tutun gazlari issiqligini utilizatsiya qilish orqali bug' qozoni FIK oshirish.",
                formulas=[{"raw_text": "η_b = 100 - (q_2 + q_3 + q_4 + q_5 + q_6)"}],
            )
        ],
    )

    # 2. Verified solar PV paper (English)
    await kb.index_document(
        db,
        DocumentIndexPayload(
            dedup_hash="rag_doc_solar_verified",
            original_title="Photovoltaic MPPT Tracking for Solar Power Plants",
            uzbek_title="Quyosh fotoelektr stansiyalari uchun MPPT boshqaruvi",
            authors=["Smith J."],
            publication_year=2024,
            publisher="Solar Energy",
            language="en",
            doi_or_url="https://doi.org/10.1000/rag.solar",
            license_info="CC-BY-4.0",
            translation_status="translated",
            verification_status="verified",
            chapter_page_refs=[{"chapter": "Section 1", "page_start": 1, "page_end": 3}],
            category="solar_pv",
            copyright_mode="full_translation_permitted",
        ),
        [
            DocumentChunkInput(
                chunk_index=0,
                chapter_title="Section 1",
                page_start=1,
                page_end=3,
                content_original="Solar photovoltaic array inverter efficiency and battery storage optimization.",
                content_uzbek="Quyosh fotoelektr moduli invertor samaradorligi va akkumulyator tizimi.",
            )
        ],
    )

    # 3. Unverified (needs_review) boiler paper — must be excluded when verified_only=True
    await kb.index_document(
        db,
        DocumentIndexPayload(
            dedup_hash="rag_doc_boiler_unverified",
            original_title="Непроверенная статья о КПД парового котла",
            uzbek_title="Tasdiqlanmagan qozon maqolasi",
            authors=["Неизвестный"],
            publication_year=2022,
            publisher="Unknown",
            language="ru",
            doi_or_url="https://example.org/unverified",
            license_info=None,
            translation_status="pending_approval",
            verification_status="needs_review",
            chapter_page_refs=[],
            category="boilers_turbines",
            copyright_mode="needs_human_review",
        ),
        [
            DocumentChunkInput(
                chunk_index=0,
                chapter_title="Draft",
                page_start=1,
                page_end=1,
                content_original="Повышение КПД парового котла черновик.",
            )
        ],
    )
    return kb


@pytest.mark.asyncio
async def test_hybrid_rrf_ranks_boiler_efficiency_first_and_filters_correctly(
    db_session: AsyncSession,
) -> None:
    kb = await _seed_kb_docs(db_session)

    # Hero Uzbek query -> boiler doc MUST rank #1 via pgvector cosine + tsvector RRF
    hits = await kb.hybrid_search(
        db_session,
        "Bug' qozonlarining foydali ish koeffitsiyentini oshirish usullari",
        verified_only=True,
        top_k=5,
    )
    assert len(hits) >= 1
    assert hits[0].doi_or_url == "https://doi.org/10.1000/rag.boiler"
    assert hits[0].rrf_score > 0
    # Unverified doc excluded when verified_only=True
    assert all(h.verification_status == "verified" for h in hits)

    # Category filter isolates solar_pv
    solar_hits = await kb.hybrid_search(
        db_session,
        "solar photovoltaic MPPT",
        category="solar_pv",
        verified_only=True,
        top_k=5,
    )
    assert len(solar_hits) == 1
    assert solar_hits[0].doi_or_url == "https://doi.org/10.1000/rag.solar"

    # Language filter isolates English docs
    en_hits = await kb.hybrid_search(
        db_session,
        "energy efficiency",
        language="en",
        verified_only=True,
        top_k=5,
    )
    assert all(h.language == "en" for h in en_hits)

    # Bugfix #3: Punctuation-only query (empty tokens) MUST NOT raise a PostgreSQL to_tsquery syntax error
    punct_hits = await kb.hybrid_search(db_session, "??? !!! ---", verified_only=True, top_k=3)
    assert isinstance(punct_hits, list)
