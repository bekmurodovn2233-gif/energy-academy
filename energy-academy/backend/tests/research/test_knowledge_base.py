"""Dimension 6 Tests — Knowledge Base Indexing (11 Metadata Fields, pgvector 384-dim, tsvector, Dedup & Embeddings)."""

from __future__ import annotations

import math
from unittest.mock import patch

import httpx
import numpy as np
import pytest
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.agents.knowledge_base_agent import (
    DocumentChunkInput,
    DocumentIndexPayload,
    KnowledgeBaseAgent,
    chunk_text_by_pages,
)
from app.models.research import DocumentChunk, ResearchDocument
from app.services.embeddings import EMBEDDING_DIM, embed_text, embed_text_local


def test_embeddings_384dim_l2_normalized_apostrophe_normalization_and_cross_lingual() -> None:
    v_ascii = embed_text_local("Bug' qozonining foydali ish koeffitsiyenti")
    v_curly = embed_text_local("Bug‘ qozonining foydali ish koeffitsiyenti")
    v_okina = embed_text_local("Bugʻ qozonining foydali ish koeffitsiyenti")

    assert len(v_ascii) == EMBEDDING_DIM == 384
    norm = math.sqrt(sum(x * x for x in v_ascii))
    assert math.isclose(norm, 1.0, rel_tol=1e-4)

    # Apostrophe normalization fix: all Uzbek apostrophe variants produce identical vectors
    assert v_ascii == v_curly
    assert v_ascii == v_okina

    # Cross-lingual cosine similarity: Uzbek boiler query closer to Russian boiler text than solar PV
    v_ru_boiler = np.asarray(embed_text_local("Повышение КПД парового котла на ТЭС"))
    v_ru_solar = np.asarray(embed_text_local("Солнечная электростанция фотоэлектрический модуль инвертор"))
    v_uz_q = np.asarray(v_ascii)

    sim_boiler = float(np.dot(v_uz_q, v_ru_boiler))
    sim_solar = float(np.dot(v_uz_q, v_ru_solar))
    assert sim_boiler > sim_solar


@pytest.mark.asyncio
async def test_embed_text_gemini_api_and_fallback() -> None:
    vec_384 = [0.5] * EMBEDDING_DIM

    def ok_handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json={"embedding": {"values": vec_384}})

    def err_handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(500, json={"error": "server error"})

    with patch("app.services.embeddings.settings.GEMINI_API_KEY", "test-key"):
        async with httpx.AsyncClient(transport=httpx.MockTransport(ok_handler)) as c_ok:
            v = await embed_text("steam boiler", client=c_ok)
            assert len(v) == EMBEDDING_DIM
            assert math.isclose(float(np.linalg.norm(v)), 1.0, rel_tol=1e-4)

        async with httpx.AsyncClient(transport=httpx.MockTransport(err_handler)) as c_err:
            v_fb = await embed_text("steam boiler", client=c_err)
            assert v_fb == embed_text_local("steam boiler")


@pytest.mark.asyncio
async def test_knowledge_base_indexes_all_11_metadata_fields_pgvector_and_deduplicates(
    db_session: AsyncSession,
) -> None:
    kb = KnowledgeBaseAgent()
    payload = DocumentIndexPayload(
        dedup_hash="test_kb_dedup_hash_001",
        original_title="Повышение КПД паровых котлов на ТЭС",
        uzbek_title="IES bug' qozonlarining foydali ish koeffitsiyentini oshirish",
        authors=["Петров А.В.", "Иванов И.И."],
        publication_year=2023,
        publisher="Журнал Теплоэнергетика",
        language="ru",
        doi_or_url="https://doi.org/10.1000/kb.boiler.1",
        license_info="CC-BY-4.0",
        translation_status="translated",
        verification_status="verified",
        chapter_page_refs=[{"chapter": "Глава 1. Тепловой баланс", "page_start": 1, "page_end": 2}],
        category="boilers_turbines",
        doi="10.1000/kb.boiler.1",
        source_provider="openalex",
        copyright_mode="full_translation_permitted",
        credibility_score=0.92,
        validation_score=1.0,
        abstract_original="Повышение КПД парового котла путем снижения температуры уходящих газов.",
        summary_uzbek="Chiqindi tutun gazlari haroratini pasaytirish orqali bug' qozoni FIK oshirish.",
        document_type="paper",
    )
    chunks = chunk_text_by_pages(
        [(1, "Глава 1. Тепловой баланс", "Повышение КПД парового котла: η_b = 100 - (q_2 + q_3).")],
        translated_text="Bug' qozonining FIK oshirish: η_b = 100 - (q_2 + q_3).",
        formulas=[{"page_number": 1, "raw_text": "η_b = 100 - (q_2 + q_3)"}],
    )

    doc, created = await kb.index_document(db_session, payload, chunks)
    assert created is True
    assert doc.is_indexed is True

    # Verify ALL 11 required metadata fields persisted in PostgreSQL
    stored = (
        await db_session.execute(select(ResearchDocument).where(ResearchDocument.id == doc.id))
    ).scalar_one()
    assert stored.original_title == payload.original_title
    assert stored.uzbek_title == payload.uzbek_title
    assert stored.authors == payload.authors
    assert stored.publication_year == 2023
    assert stored.publisher == payload.publisher
    assert stored.language == "ru"
    assert stored.doi_or_url == payload.doi_or_url
    assert stored.license_info == "CC-BY-4.0"
    assert stored.translation_status == "translated"
    assert stored.verification_status == "verified"
    assert len(stored.chapter_page_refs) == 1

    # Verify pgvector embedding (384-dim L2-normalized) and search_tsv populated
    chunk_rows = (
        await db_session.execute(select(DocumentChunk).where(DocumentChunk.document_id == doc.id))
    ).scalars().all()
    assert len(chunk_rows) == 1
    assert chunk_rows[0].embedding is not None
    assert len(chunk_rows[0].embedding) == 384
    assert math.isclose(float(np.linalg.norm(chunk_rows[0].embedding)), 1.0, rel_tol=1e-4)
    assert chunk_rows[0].search_tsv is not None

    # Deduplication prevents duplicate rows
    doc2, created2 = await kb.index_document(db_session, payload, chunks)
    assert created2 is False
    assert doc2.id == doc.id

    # overwrite_chunks_if_exists=True updates cleanly
    payload.validation_score = 0.99
    new_chunks = [
        DocumentChunkInput(
            chunk_index=0,
            chapter_title="Глава 1 (обновлено)",
            page_start=1,
            page_end=1,
            content_original="Обновленный текст о КПД котла.",
            content_uzbek="Yangilangan qozon FIK matni.",
        )
    ]
    doc3, created3 = await kb.index_document(
        db_session, payload, new_chunks, overwrite_chunks_if_exists=True
    )
    assert created3 is False
    assert doc3.validation_score == 0.99
    updated_chunks = (
        await db_session.execute(select(DocumentChunk).where(DocumentChunk.document_id == doc.id))
    ).scalars().all()
    assert len(updated_chunks) == 1
    assert updated_chunks[0].chapter_title == "Глава 1 (обновлено)"
