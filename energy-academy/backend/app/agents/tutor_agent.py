"""AGENT 7 — AI Tutor Agent: Hybrid RAG retrieval over verified KB with strict inline citations."""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any

import httpx
from sqlalchemy.ext.asyncio import AsyncSession

from app.agents.knowledge_base_agent import KnowledgeBaseAgent, RetrievedChunk
from app.core.config import settings

if TYPE_CHECKING:
    from app.agents.orchestrator import AgentOrchestrator

GEMINI_GENERATE_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"


@dataclass
class CitationItem:
    """Strictly DB-backed bibliographic citation mapped to inline [index] reference."""

    index: int
    document_id: uuid.UUID
    original_title: str
    uzbek_title: str | None
    authors: list[str]
    publication_year: int | None
    publisher: str | None
    language: str
    doi_or_url: str
    license_info: str | None
    chapter_page_ref: str
    verification_status: str
    translation_status: str


@dataclass
class CitedTutorResponse:
    """Cited engineering response from Agent 7."""

    question: str
    language: str
    answer: str
    citations: list[CitationItem] = field(default_factory=list)
    retrieved_chunks_count: int = 0
    auto_discovered: bool = False
    engine_used: str = "rag_deterministic"


def _format_chapter_page_ref(chunk: RetrievedChunk) -> str:
    chapter = chunk.chapter_title or "Main Section"
    if chunk.page_start and chunk.page_end and chunk.page_start != chunk.page_end:
        return f"{chapter}, pp. {chunk.page_start}-{chunk.page_end}"
    if chunk.page_start:
        return f"{chapter}, p. {chunk.page_start}"
    return chapter


class AITutorAgent:
    """AGENT 7: Answers engineering questions from verified Knowledge Base with exact citations."""

    agent_name = "tutor_agent"

    def __init__(
        self,
        *,
        kb_agent: KnowledgeBaseAgent | None = None,
        client: httpx.AsyncClient | None = None,
    ) -> None:
        self.kb_agent = kb_agent or KnowledgeBaseAgent()
        self._external_client = client

    async def _synthesize_via_gemini(
        self,
        question: str,
        language: str,
        chunks: list[RetrievedChunk],
        citations: list[CitationItem],
    ) -> str | None:
        api_key = settings.GEMINI_API_KEY.strip()
        if not api_key:
            return None

        context_lines = []
        for cit, chunk in zip(citations, chunks, strict=False):
            body = chunk.content_uzbek or chunk.content_original
            context_lines.append(
                f"[{cit.index}] {cit.original_title} ({cit.publication_year or 'n/a'}) — "
                f"{cit.chapter_page_ref}:\n{body[:900]}"
            )
        context_block = "\n\n".join(context_lines)
        prompt = (
            f"You are an expert Energy Engineering AI Tutor. Answer in language='{language}' (default Uzbek Latin).\n"
            "Use ONLY the verified engineering sources below. Cite sources inline as [1], [2], etc.\n"
            "NEVER invent citations or formulas not present in the sources.\n\n"
            f"Question: {question}\n\n"
            f"Verified Sources:\n{context_block}"
        )
        url = GEMINI_GENERATE_URL.format(model=settings.GEMINI_MODEL)
        owns_client = self._external_client is None
        client = self._external_client or httpx.AsyncClient(timeout=25.0)
        try:
            resp = await client.post(
                url,
                params={"key": api_key},
                json={"contents": [{"parts": [{"text": prompt}]}]},
            )
            resp.raise_for_status()
            data = resp.json()
            candidates = data.get("candidates") or []
            if candidates:
                parts = (candidates[0].get("content") or {}).get("parts") or []
                if parts and parts[0].get("text"):
                    return str(parts[0]["text"]).strip()
        except Exception:
            return None
        finally:
            if owns_client:
                await client.aclose()
        return None

    def _build_deterministic_cited_answer(
        self,
        question: str,
        chunks: list[RetrievedChunk],
        citations: list[CitationItem],
    ) -> str:
        """Synthesize a structured Uzbek engineering answer strictly grounded in retrieved DB chunks."""
        if not chunks:
            return (
                f"Savol: «{question}».\n\n"
                "Tasdiqlangan bilimlar bazasida (Verified Knowledge Base) ushbu mavzu bo'yicha "
                "hali indekslangan ilmiy manbalar topilmadi. Iltimos, avtonom tadqiqot qidiruvini "
                "(Autonomous Research Pipeline) ishga tushiring."
            )

        lines: list[str] = [
            f"### Muhandislik tahlili: {question}",
            "",
            "Tasdiqlangan ilmiy manbalar (Verified Knowledge Base) asosida quyidagi asosiy muhandislik xulosalari aniqlandi:",
            "",
        ]

        all_formulas: list[tuple[int, str]] = []
        for cit, chunk in zip(citations, chunks, strict=False):
            excerpt_text = (chunk.content_uzbek or chunk.content_original).strip()
            snippet = excerpt_text[:450] + ("..." if len(excerpt_text) > 450 else "")
            title_display = cit.uzbek_title or cit.original_title
            lines.append(
                f"- **{title_display}** ({cit.publication_year or 'n/a'}) [{cit.index}]: {snippet}"
            )
            for f in chunk.formulas:
                raw_f = f.get("raw_text") or f.get("normalized_latex")
                if raw_f:
                    all_formulas.append((cit.index, str(raw_f)))

        if all_formulas:
            lines.append("")
            lines.append("**Asosiy muhandislik formulalari:**")
            for idx, formula in all_formulas[:6]:
                lines.append(f"- `{formula}` [{idx}]")

        lines.append("")
        lines.append("**Foydalanilgan tasdiqlangan manbalar (Original Sources):**")
        for cit in citations:
            authors_str = ", ".join(cit.authors[:4]) if cit.authors else "Muallif ko'rsatilmagan"
            lines.append(
                f"[{cit.index}] {cit.original_title} — {authors_str} "
                f"({cit.publication_year or 'n/a'}, {cit.publisher or 'Nashriyot'}). "
                f"Manba: {cit.doi_or_url} | Bo'lim: {cit.chapter_page_ref} | "
                f"Litsenziya: {cit.license_info or 'n/a'} | Holat: {cit.verification_status}"
            )

        return "\n".join(lines)

    async def answer_research_query(
        self,
        db: AsyncSession,
        question: str,
        *,
        language: str = "uz",
        category: str | None = None,
        auto_discover_if_sparse: bool = True,
        orchestrator: AgentOrchestrator | None = None,
        top_k: int = 5,
    ) -> CitedTutorResponse:
        """Retrieve verified chunks via hybrid search, optionally auto-discover, and return cited answer."""
        chunks = await self.kb_agent.hybrid_search(
            db,
            question,
            category=category,
            verified_only=True,
            top_k=top_k,
        )

        auto_discovered = False
        if len(chunks) < 2 and auto_discover_if_sparse and orchestrator is not None:
            await orchestrator.run_research_pipeline(
                db,
                query=question,
                category=category,
                limit_per_provider=3,
                max_documents=4,
            )
            auto_discovered = True
            chunks = await self.kb_agent.hybrid_search(
                db,
                question,
                category=category,
                verified_only=True,
                top_k=top_k,
            )

        # Deduplicate citations by document_id while preserving order of top chunks
        citations: list[CitationItem] = []
        selected_chunks: list[RetrievedChunk] = []
        seen_docs: set[uuid.UUID] = set()
        for ch in chunks:
            if ch.document_id in seen_docs:
                continue
            seen_docs.add(ch.document_id)
            idx = len(citations) + 1
            citations.append(
                CitationItem(
                    index=idx,
                    document_id=ch.document_id,
                    original_title=ch.original_title,
                    uzbek_title=ch.uzbek_title,
                    authors=ch.authors,
                    publication_year=ch.publication_year,
                    publisher=ch.publisher,
                    language=ch.language,
                    doi_or_url=ch.doi_or_url,
                    license_info=ch.license_info,
                    chapter_page_ref=_format_chapter_page_ref(ch),
                    verification_status=ch.verification_status,
                    translation_status=ch.translation_status,
                )
            )
            selected_chunks.append(ch)

        gemini_answer = (
            await self._synthesize_via_gemini(question, language, selected_chunks, citations)
            if selected_chunks
            else None
        )
        if gemini_answer and any(f"[{c.index}]" in gemini_answer for c in citations):
            answer = gemini_answer
            engine_used = "rag_gemini"
        else:
            answer = self._build_deterministic_cited_answer(question, selected_chunks, citations)
            engine_used = "rag_deterministic"

        return CitedTutorResponse(
            question=question,
            language=language,
            answer=answer,
            citations=citations,
            retrieved_chunks_count=len(chunks),
            auto_discovered=auto_discovered,
            engine_used=engine_used,
        )
