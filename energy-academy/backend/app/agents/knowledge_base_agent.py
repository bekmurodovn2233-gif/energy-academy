"""AGENT 6 — Knowledge Base Agent: PostgreSQL + pgvector(384) + tsvector indexing & RRF hybrid search."""

from __future__ import annotations

import re
import uuid
from dataclasses import dataclass, field
from typing import Any

from sqlalchemy import delete, func, select, text
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.research import DocumentChunk, ResearchDocument
from app.services.embeddings import embed_text
from app.services.glossary_ru_uz import expand_query_multilingual


@dataclass
class DocumentChunkInput:
    """Input chunk to embed and index into PostgreSQL + pgvector."""

    chunk_index: int
    chapter_title: str | None
    page_start: int | None
    page_end: int | None
    content_original: str
    content_uzbek: str | None = None
    formulas: list[dict[str, Any]] = field(default_factory=list)
    tables: list[dict[str, Any]] = field(default_factory=list)


@dataclass
class DocumentIndexPayload:
    """Complete 11-field metadata payload for indexing a ResearchDocument."""

    dedup_hash: str
    original_title: str
    uzbek_title: str | None
    authors: list[str]
    publication_year: int | None
    publisher: str | None
    language: str
    doi_or_url: str
    license_info: str | None
    translation_status: str
    verification_status: str
    chapter_page_refs: list[dict[str, Any]]
    category: str | None = None
    doi: str | None = None
    source_provider: str | None = None
    pdf_url: str | None = None
    local_pdf_path: str | None = None
    file_sha256: str | None = None
    copyright_mode: str = "excerpt_only"
    credibility_score: float | None = None
    validation_score: float | None = None
    abstract_original: str | None = None
    summary_uzbek: str | None = None
    document_type: str = "paper"


@dataclass
class RetrievedChunk:
    """Hybrid RAG search result with RRF score and full bibliographic citation metadata."""

    chunk_id: uuid.UUID
    document_id: uuid.UUID
    rrf_score: float
    vector_distance: float | None
    fts_rank: float | None
    chapter_title: str | None
    page_start: int | None
    page_end: int | None
    content_original: str
    content_uzbek: str | None
    formulas: list[dict[str, Any]]
    original_title: str
    uzbek_title: str | None
    authors: list[str]
    publication_year: int | None
    publisher: str | None
    language: str
    doi_or_url: str
    license_info: str | None
    verification_status: str
    translation_status: str
    copyright_mode: str


def chunk_text_by_pages(
    pages: list[tuple[int, str | None, str]],
    translated_text: str | None = None,
    formulas: list[dict[str, Any]] | None = None,
    tables: list[dict[str, Any]] | None = None,
    max_chars: int = 1600,
) -> list[DocumentChunkInput]:
    """Split extracted pages into chapter/page-tagged chunks preserving formulas and tables."""
    chunks: list[DocumentChunkInput] = []
    idx = 0
    for page_num, chapter, page_text in pages:
        clean = (page_text or "").strip()
        if not clean:
            continue
        page_formulas = [f for f in (formulas or []) if f.get("page_number", 1) == page_num]
        page_tables = [t for t in (tables or []) if t.get("page_number", 1) == page_num]

        # Split long page text on paragraph boundaries
        if len(clean) <= max_chars:
            chunks.append(
                DocumentChunkInput(
                    chunk_index=idx,
                    chapter_title=chapter or "Main Section",
                    page_start=page_num,
                    page_end=page_num,
                    content_original=clean,
                    content_uzbek=translated_text if idx == 0 else None,
                    formulas=page_formulas,
                    tables=page_tables,
                )
            )
            idx += 1
        else:
            start = 0
            while start < len(clean):
                piece = clean[start : start + max_chars].strip()
                if piece:
                    chunks.append(
                        DocumentChunkInput(
                            chunk_index=idx,
                            chapter_title=chapter or "Main Section",
                            page_start=page_num,
                            page_end=page_num,
                            content_original=piece,
                            content_uzbek=translated_text if idx == 0 else None,
                            formulas=page_formulas if start == 0 else [],
                            tables=page_tables if start == 0 else [],
                        )
                    )
                    idx += 1
                start += max_chars
    return chunks


class KnowledgeBaseAgent:
    """AGENT 6: Manages persistent PostgreSQL + pgvector(384) + tsvector knowledge base & RRF search."""

    agent_name = "knowledge_base_agent"

    async def index_document(
        self,
        db: AsyncSession,
        payload: DocumentIndexPayload,
        chunks: list[DocumentChunkInput],
        *,
        overwrite_chunks_if_exists: bool = False,
    ) -> tuple[ResearchDocument, bool]:
        """Persist document with all 11 metadata fields and embed/index chunks.

        Returns (ResearchDocument, created_new). Deduplicates cleanly on `dedup_hash`.
        """
        existing_res = await db.execute(
            select(ResearchDocument).where(ResearchDocument.dedup_hash == payload.dedup_hash)
        )
        existing = existing_res.scalar_one_or_none()

        if existing is not None:
            if not overwrite_chunks_if_exists:
                return existing, False
            # Update mutable metadata on re-indexing (e.g. after admin approval)
            existing.uzbek_title = payload.uzbek_title or existing.uzbek_title
            existing.translation_status = payload.translation_status
            existing.verification_status = payload.verification_status
            existing.copyright_mode = payload.copyright_mode
            existing.validation_score = payload.validation_score
            existing.summary_uzbek = payload.summary_uzbek or existing.summary_uzbek
            existing.is_indexed = True
            await db.execute(delete(DocumentChunk).where(DocumentChunk.document_id == existing.id))
            doc = existing
            created_new = False
        else:
            doc = ResearchDocument(
                dedup_hash=payload.dedup_hash,
                category=payload.category,
                original_title=payload.original_title,
                uzbek_title=payload.uzbek_title,
                authors=payload.authors,
                publication_year=payload.publication_year,
                publisher=payload.publisher,
                language=payload.language,
                doi_or_url=payload.doi_or_url,
                license_info=payload.license_info,
                translation_status=payload.translation_status,
                verification_status=payload.verification_status,
                chapter_page_refs=payload.chapter_page_refs,
                doi=payload.doi,
                source_provider=payload.source_provider,
                pdf_url=payload.pdf_url,
                local_pdf_path=payload.local_pdf_path,
                file_sha256=payload.file_sha256,
                copyright_mode=payload.copyright_mode,
                credibility_score=payload.credibility_score,
                validation_score=payload.validation_score,
                abstract_original=payload.abstract_original,
                summary_uzbek=payload.summary_uzbek,
                document_type=payload.document_type,
                is_indexed=True,
            )
            db.add(doc)
            await db.flush()
            created_new = True

        # Ensure at least one chunk exists even for metadata-only records
        effective_chunks = chunks or [
            DocumentChunkInput(
                chunk_index=0,
                chapter_title="Metadata & Summary",
                page_start=1,
                page_end=1,
                content_original=payload.abstract_original or payload.original_title,
                content_uzbek=payload.summary_uzbek or payload.uzbek_title,
            )
        ]

        for ch in effective_chunks:
            combined_for_index = " ".join(
                part
                for part in (
                    payload.original_title,
                    payload.uzbek_title or "",
                    ch.chapter_title or "",
                    ch.content_original,
                    ch.content_uzbek or "",
                )
                if part
            )
            vec = await embed_text(combined_for_index)
            chunk_row = DocumentChunk(
                document_id=doc.id,
                chunk_index=ch.chunk_index,
                chapter_title=ch.chapter_title,
                page_start=ch.page_start,
                page_end=ch.page_end,
                content_original=ch.content_original,
                content_uzbek=ch.content_uzbek,
                formulas=ch.formulas,
                tables=ch.tables,
                embedding=vec,
                search_tsv=func.to_tsvector("simple", combined_for_index),
            )
            db.add(chunk_row)

        await db.commit()
        await db.refresh(doc)
        return doc, created_new

    async def hybrid_search(
        self,
        db: AsyncSession,
        query: str,
        *,
        category: str | None = None,
        language: str | None = None,
        verified_only: bool = True,
        top_k: int = 8,
    ) -> list[RetrievedChunk]:
        """Execute real PostgreSQL pgvector cosine + tsvector FTS Reciprocal Rank Fusion (RRF) search."""
        expanded = expand_query_multilingual(query)
        enriched_query = f"{query} {expanded.ru_query} {expanded.en_query}".strip()
        q_vec = await embed_text(enriched_query)
        q_vec_literal = "[" + ",".join(f"{v:.6f}" for v in q_vec) + "]"

        # Build OR-joined tsquery tokens for multilingual FTS matching; guard empty tokens safely
        tokens = list(dict.fromkeys(re.findall(r"[a-zа-яё0-9]{2,}", enriched_query.lower())))[:14]
        fts_or_query = " | ".join(tokens)

        filters = ["d.is_indexed = true"]
        params: dict[str, Any] = {
            "q_vec": q_vec_literal,
            "fts_q": fts_or_query,
            "plain_q": query,
            "cand_limit": max(top_k * 4, 24),
            "top_k": top_k,
        }
        if verified_only:
            filters.append("d.verification_status = 'verified'")
        if category:
            filters.append("d.category = :category")
            params["category"] = category
        if language:
            filters.append("d.language = :language")
            params["language"] = language

        where_clause = " AND ".join(filters)

        if fts_or_query:
            fts_cte = f"""
            fts_ranked AS (
                SELECT
                    c.id AS chunk_id,
                    GREATEST(
                        ts_rank_cd(c.search_tsv, to_tsquery('simple', :fts_q)),
                        ts_rank_cd(c.search_tsv, plainto_tsquery('simple', :plain_q))
                    ) AS fts_score,
                    ROW_NUMBER() OVER (
                        ORDER BY GREATEST(
                            ts_rank_cd(c.search_tsv, to_tsquery('simple', :fts_q)),
                            ts_rank_cd(c.search_tsv, plainto_tsquery('simple', :plain_q))
                        ) DESC
                    ) AS rank_fts
                FROM document_chunks c
                JOIN research_documents d ON d.id = c.document_id
                WHERE {where_clause}
                  AND c.search_tsv IS NOT NULL
                  AND (
                      c.search_tsv @@ to_tsquery('simple', :fts_q)
                      OR c.search_tsv @@ plainto_tsquery('simple', :plain_q)
                  )
                ORDER BY fts_score DESC
                LIMIT :cand_limit
            ),
            """
        else:
            fts_cte = f"""
            fts_ranked AS (
                SELECT
                    c.id AS chunk_id,
                    ts_rank_cd(c.search_tsv, plainto_tsquery('simple', :plain_q)) AS fts_score,
                    ROW_NUMBER() OVER (
                        ORDER BY ts_rank_cd(c.search_tsv, plainto_tsquery('simple', :plain_q)) DESC
                    ) AS rank_fts
                FROM document_chunks c
                JOIN research_documents d ON d.id = c.document_id
                WHERE {where_clause}
                  AND c.search_tsv IS NOT NULL
                  AND c.search_tsv @@ plainto_tsquery('simple', :plain_q)
                ORDER BY fts_score DESC
                LIMIT :cand_limit
            ),
            """

        sql = text(
            f"""
            WITH vec_ranked AS (
                SELECT
                    c.id AS chunk_id,
                    (c.embedding <=> CAST(:q_vec AS vector)) AS vec_dist,
                    ROW_NUMBER() OVER (ORDER BY (c.embedding <=> CAST(:q_vec AS vector)) ASC) AS rank_vec
                FROM document_chunks c
                JOIN research_documents d ON d.id = c.document_id
                WHERE {where_clause} AND c.embedding IS NOT NULL
                ORDER BY vec_dist ASC
                LIMIT :cand_limit
            ),
            {fts_cte}
            fused AS (
                SELECT
                    COALESCE(v.chunk_id, f.chunk_id) AS chunk_id,
                    v.vec_dist,
                    f.fts_score,
                    (
                        COALESCE(1.0 / (60.0 + v.rank_vec), 0.0)
                        + COALESCE(1.0 / (60.0 + f.rank_fts), 0.0)
                    ) AS rrf_score
                FROM vec_ranked v
                FULL OUTER JOIN fts_ranked f ON v.chunk_id = f.chunk_id
            )
            SELECT
                c.id AS chunk_id,
                c.document_id,
                fused.rrf_score,
                fused.vec_dist,
                fused.fts_score,
                c.chapter_title,
                c.page_start,
                c.page_end,
                c.content_original,
                c.content_uzbek,
                c.formulas,
                d.original_title,
                d.uzbek_title,
                d.authors,
                d.publication_year,
                d.publisher,
                d.language,
                d.doi_or_url,
                d.license_info,
                d.verification_status,
                d.translation_status,
                d.copyright_mode
            FROM fused
            JOIN document_chunks c ON c.id = fused.chunk_id
            JOIN research_documents d ON d.id = c.document_id
            ORDER BY fused.rrf_score DESC, COALESCE(fused.vec_dist, 999.0) ASC
            LIMIT :top_k
            """
        )

        result = await db.execute(sql, params)
        rows = result.mappings().all()

        return [
            RetrievedChunk(
                chunk_id=row["chunk_id"],
                document_id=row["document_id"],
                rrf_score=round(float(row["rrf_score"]), 6),
                vector_distance=round(float(row["vec_dist"]), 6) if row["vec_dist"] is not None else None,
                fts_rank=round(float(row["fts_score"]), 6) if row["fts_score"] is not None else None,
                chapter_title=row["chapter_title"],
                page_start=row["page_start"],
                page_end=row["page_end"],
                content_original=row["content_original"],
                content_uzbek=row["content_uzbek"],
                formulas=list(row["formulas"] or []),
                original_title=row["original_title"],
                uzbek_title=row["uzbek_title"],
                authors=list(row["authors"] or []),
                publication_year=row["publication_year"],
                publisher=row["publisher"],
                language=row["language"],
                doi_or_url=row["doi_or_url"],
                license_info=row["license_info"],
                verification_status=row["verification_status"],
                translation_status=row["translation_status"],
                copyright_mode=row["copyright_mode"],
            )
            for row in rows
        ]
