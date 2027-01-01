"""Autonomous AI Research & Engineering Agents REST API (/api/v1/research/*)."""

from __future__ import annotations

import time
from typing import Literal
from uuid import UUID

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Query, status
from sqlalchemy import func, or_, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.agents.orchestrator import AgentOrchestrator
from app.agents.verification_agent import classify_copyright_mode
from app.core.config import settings
from app.core.deps import get_current_user, get_db, require_roles
from app.core.rate_limit import enforce_research_rate_limit
from app.models.core import User
from app.models.research import (
    AgentActivityLog,
    ApprovalQueue,
    ResearchDocument,
    ResearchJob,
    TranslationHistory,
)
from app.schemas.research import (
    AgentActivityListResponse,
    AgentActivityLogItem,
    ApprovalActionType,
    ApprovalDecisionRequest,
    ApprovalItem,
    ApprovalListResponse,
    ApprovalStatus,
    CandidatePublicationItem,
    CitationOut,
    CopyrightMode,
    DocumentChunkItem,
    DocumentType,
    KBSearchHitItem,
    KBSearchRequest,
    KBSearchResponse,
    ProviderRateLimitItem,
    ProviderStatusItem,
    RAGQueryRequest,
    RAGQueryResponse,
    ResearchAskRequest,
    ResearchAskResponse,
    ResearchCategory,
    ResearchDocumentDetail,
    ResearchDocumentListResponse,
    ResearchDocumentSummary,
    ResearchJobCreateRequest,
    ResearchJobResponse,
    ResearchSearchRequest,
    ResearchSearchResponse,
    ResearchSourceItem,
    TranslateRequest,
    TranslateResponse,
    TranslationListResponse,
)
from app.services.pdf_extractor import detect_si_units, extract_formulas_from_text
from app.services.research_providers.base import global_rate_limit_tracker

router = APIRouter(prefix="/research", tags=["research"])

_ORCHESTRATOR_SINGLETON: AgentOrchestrator | None = None


def get_orchestrator() -> AgentOrchestrator:
    """FastAPI dependency providing the Central Agent Orchestrator singleton (overridable in tests)."""
    global _ORCHESTRATOR_SINGLETON
    if _ORCHESTRATOR_SINGLETON is None:
        _ORCHESTRATOR_SINGLETON = AgentOrchestrator()
    return _ORCHESTRATOR_SINGLETON


def _resolve_translation_copyright_mode(
    payload: TranslateRequest,
    doc: ResearchDocument | None,
) -> CopyrightMode:
    """Enforce 3-tier copyright compliance gating via verification_agent.classify_copyright_mode."""
    if payload.is_copyrighted_book or payload.copyright_mode == "excerpt_only":
        return "excerpt_only"

    lic_raw = (payload.license or (doc.license_info if doc else "") or "").strip()
    if lic_raw:
        mode, _, _ = classify_copyright_mode(
            is_oa=bool(doc and (doc.pdf_url or doc.copyright_mode != "excerpt_only")),
            license_info=lic_raw,
            pdf_url=doc.pdf_url if doc else None,
            credibility_score=(
                doc.credibility_score if (doc and doc.credibility_score is not None) else 0.85
            ),
        )
        return mode  # type: ignore[return-value]

    if payload.copyright_mode == "needs_human_review":
        return "needs_human_review"
    if payload.copyright_mode == "full_translation_permitted":
        return "excerpt_only"

    if doc is not None and doc.copyright_mode in ("excerpt_only", "needs_human_review"):
        return doc.copyright_mode  # type: ignore[return-value]

    return "full_translation_permitted"


def _job_to_response(
    job: ResearchJob,
    logs: list[AgentActivityLog] | None = None,
) -> ResearchJobResponse:
    return ResearchJobResponse(
        id=job.id,
        job_id=job.id,
        user_id=job.user_id,
        query=job.query,
        category=job.category,
        status=job.status,  # type: ignore[arg-type]
        current_step=job.current_step,
        total_steps=job.total_steps,
        stats=dict(job.stats or {}),
        result_summary=dict(job.result_summary or {}),
        created_at=job.created_at,
        completed_at=job.completed_at,
        recent_logs=[AgentActivityLogItem.model_validate(log) for log in (logs or [])],
    )


def _translation_row_to_response(row: TranslationHistory) -> TranslateResponse:
    report = dict(row.validation_report or {})
    mode = report.get("copyright_mode", "full_translation_permitted")
    if mode not in ("full_translation_permitted", "needs_human_review", "excerpt_only"):
        mode = "full_translation_permitted"
    preserved_si = list(report.get("preserved_si_units") or detect_si_units(row.translated_text))
    return TranslateResponse(
        id=row.id,
        document_id=row.document_id,
        source_lang=row.source_lang,
        target_lang=row.target_lang,
        source_text=row.source_text,
        translated_text=row.translated_text,
        uzbek_title=report.get("uzbek_title"),
        copyright_mode=mode,  # type: ignore[arg-type]
        translation_status=str(report.get("translation_status", "translated")),
        copyright_notice=report.get("copyright_notice"),
        preserved_formulas=list(row.preserved_formulas or []),
        preserved_si_units=preserved_si,
        terminology_pairs=list(row.terminology_pairs or []),
        validation_report=report,
        engine_used=row.engine_used,
        created_at=row.created_at,
    )


def _doc_to_source_item(doc: ResearchDocument) -> ResearchSourceItem:
    return ResearchSourceItem(
        document_id=doc.id,
        original_title=doc.original_title,
        uzbek_title=doc.uzbek_title,
        title=doc.uzbek_title or doc.original_title,
        authors=list(doc.authors or []),
        publication_year=doc.publication_year,
        publisher=doc.publisher,
        language=doc.language,
        doi=doc.doi,
        doi_or_url=doc.doi_or_url,
        url=doc.doi_or_url,
        license_info=doc.license_info,
        copyright_mode=doc.copyright_mode,
        verification_status=doc.verification_status,
        translation_status=doc.translation_status,
        source_provider=doc.source_provider,
        chapter_page_refs=list(doc.chapter_page_refs or []),
    )


# ---------------------------------------------------------------------------
# 1. POST /api/v1/research/ask
# ---------------------------------------------------------------------------
@router.post(
    "/ask",
    response_model=ResearchAskResponse,
    dependencies=[Depends(enforce_research_rate_limit)],
)
async def ask_autonomous_research(
    payload: ResearchAskRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
    orchestrator: AgentOrchestrator = Depends(get_orchestrator),
) -> ResearchAskResponse:
    """Run autonomous multi-agent research pipeline and return a cited Uzbek/RU/EN answer."""
    job, cited = await orchestrator.ask_autonomous(
        db,
        question=payload.query,
        category=payload.category,
        language=payload.lang,
        user_id=current_user.id,
    )

    doc_ids: list[UUID] = []
    seen_ids: set[UUID] = set()
    for c in cited.citations:
        if c.document_id not in seen_ids:
            seen_ids.add(c.document_id)
            doc_ids.append(c.document_id)
    if job is not None:
        for raw_id in (job.result_summary or {}).get("document_ids", []):
            try:
                uid = UUID(str(raw_id))
            except ValueError:
                continue
            if uid not in seen_ids:
                seen_ids.add(uid)
                doc_ids.append(uid)

    docs_by_id: dict[UUID, ResearchDocument] = {}
    if doc_ids:
        res = await db.execute(
            select(ResearchDocument).where(ResearchDocument.id.in_(doc_ids))
        )
        for doc in res.scalars().all():
            docs_by_id[doc.id] = doc

    sources: list[ResearchSourceItem] = [
        _doc_to_source_item(docs_by_id[uid])
        for uid in doc_ids
        if uid in docs_by_id
    ][: payload.max_results]

    citations_out: list[CitationOut] = [
        CitationOut(
            index=c.index,
            document_id=c.document_id,
            original_title=c.original_title,
            uzbek_title=c.uzbek_title,
            title=c.uzbek_title or c.original_title,
            authors=list(c.authors or []),
            publication_year=c.publication_year,
            publisher=c.publisher,
            language=c.language,
            doi_or_url=c.doi_or_url,
            url=c.doi_or_url,
            license_info=c.license_info,
            chapter_page_ref=c.chapter_page_ref,
            verification_status=c.verification_status,
            translation_status=c.translation_status,
        )
        for c in cited.citations
    ]

    answer = cited.answer
    if not citations_out and sources:
        # Pipeline discovered real publications (e.g. pending review / excerpt_only)
        lines = [
            f"### Muhandislik tadqiqoti: {payload.query}",
            "",
            "Ilmiy ma'lumotlar bazalaridan quyidagi dolzarb manbalar aniqlandi va tahlil qilindi:",
            "",
        ]
        for idx, src in enumerate(sources, start=1):
            authors_txt = ", ".join(src.authors[:3]) if src.authors else "Muallif ko'rsatilmagan"
            lines.append(
                f"[{idx}] **{src.title}** ({src.publication_year or 'n/a'}) — {authors_txt}. "
                f"Manba: {src.doi_or_url} | Holat: {src.verification_status}"
            )
            citations_out.append(
                CitationOut(
                    index=idx,
                    document_id=src.document_id,
                    original_title=src.original_title,
                    uzbek_title=src.uzbek_title,
                    title=src.title,
                    authors=src.authors,
                    publication_year=src.publication_year,
                    publisher=src.publisher,
                    language=src.language,
                    doi_or_url=src.doi_or_url,
                    url=src.url,
                    license_info=src.license_info,
                    chapter_page_ref="Metadata & Summary",
                    verification_status=src.verification_status,
                    translation_status=src.translation_status,
                )
            )
        answer = "\n".join(lines)

    return ResearchAskResponse(
        query=payload.query,
        category=payload.category,
        lang=payload.lang,
        job_id=job.id if job is not None else None,
        answer=answer,
        sources=sources,
        citations=citations_out,
        indexed_documents_count=len(sources),
        pipeline_steps_completed=job.current_step if job is not None else 12,
        auto_discovered=cited.auto_discovered,
        engine_used=cited.engine_used,
    )


# ---------------------------------------------------------------------------
# 2. POST /api/v1/research/search
# ---------------------------------------------------------------------------
@router.post(
    "/search",
    response_model=ResearchSearchResponse,
    dependencies=[Depends(enforce_research_rate_limit)],
)
async def search_scientific_literature(
    payload: ResearchSearchRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
    orchestrator: AgentOrchestrator = Depends(get_orchestrator),
) -> ResearchSearchResponse:
    """Execute live multi-provider scientific literature search with RU-first ranking & dedup."""
    t0 = time.monotonic()
    batch = await orchestrator.research_agent.discover(
        payload.query,
        category=payload.category,
        languages=payload.languages,
        providers_filter=payload.providers,
        limit_per_provider=min(payload.limit, 10),
    )
    duration_ms = int((time.monotonic() - t0) * 1000)

    db.add(
        AgentActivityLog(
            job_id=None,
            agent_name=orchestrator.research_agent.agent_name,
            step_number=1,
            action="api_literature_search",
            status="ok",
            duration_ms=duration_ms,
            details={
                "user_id": str(current_user.id),
                "query": payload.query,
                "category": payload.category,
                "raw_found": batch.total_raw_found,
                "unique": len(batch.candidates),
            },
        )
    )
    await db.commit()

    selected = batch.candidates[: payload.limit]
    items = [
        CandidatePublicationItem(
            original_title=c.original_title,
            title=c.original_title,
            authors=list(c.authors or []),
            publication_year=c.publication_year,
            publisher=c.publisher,
            language=c.language,
            doi=c.doi,
            doi_or_url=c.doi_or_url,
            url=c.doi_or_url,
            pdf_url=c.pdf_url,
            license_info=c.license_info,
            is_oa=c.is_oa,
            source_provider=c.source_provider,
            document_type=c.document_type,
            abstract_original=c.abstract_original,
            citations_count=c.citations_count,
            relevance_score=c.relevance_score,
        )
        for c in selected
    ]
    provider_statuses = [
        ProviderStatusItem(
            provider=str(s.get("provider", "")),
            language=str(s.get("language", "")),
            status=str(s.get("status", "unknown")),
            count=int(s.get("count", 0) or 0),
            total_available=int(s.get("total_available", 0) or 0),
            latency_ms=int(s.get("latency_ms", 0) or 0),
            error_message=str(s["error_message"]) if s.get("error_message") else None,
        )
        for s in batch.provider_statuses
    ]
    providers_queried = list(dict.fromkeys(ps.provider for ps in provider_statuses))

    return ResearchSearchResponse(
        query=payload.query,
        ru_query=batch.ru_query,
        en_query=batch.en_query,
        category=payload.category,
        total=len(items),
        duplicates_removed=batch.duplicates_removed,
        providers_queried=providers_queried,
        provider_statuses=provider_statuses,
        items=items,
    )


# ---------------------------------------------------------------------------
# 3. POST /api/v1/research/jobs
# ---------------------------------------------------------------------------
@router.post(
    "/jobs",
    response_model=ResearchJobResponse,
    status_code=status.HTTP_202_ACCEPTED,
    dependencies=[Depends(enforce_research_rate_limit)],
)
async def create_research_job(
    payload: ResearchJobCreateRequest,
    background_tasks: BackgroundTasks,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
    orchestrator: AgentOrchestrator = Depends(get_orchestrator),
) -> ResearchJobResponse:
    """Create a 12-step autonomous research job and execute it asynchronously in a fresh DB session."""
    job = ResearchJob(
        user_id=current_user.id,
        query=payload.query,
        category=payload.category,
        status="queued",
        current_step=0,
        total_steps=12,
        stats={},
        result_summary={},
    )
    db.add(job)
    await db.commit()
    await db.refresh(job)

    background_tasks.add_task(
        orchestrator.run_job_background,
        job.id,
        query=payload.query,
        category=payload.category,
        user_id=current_user.id,
        languages=payload.languages,
        limit_per_provider=payload.limit_per_provider,
        max_documents=payload.max_results,
    )

    return _job_to_response(job)


# ---------------------------------------------------------------------------
# 4. GET /api/v1/research/jobs/{job_id}
# ---------------------------------------------------------------------------
@router.get("/jobs/{job_id}", response_model=ResearchJobResponse)
async def get_research_job(
    job_id: UUID,
    _current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> ResearchJobResponse:
    """Fetch execution status, progress step, stats, and recent agent logs for a research job."""
    res = await db.execute(select(ResearchJob).where(ResearchJob.id == job_id))
    job = res.scalar_one_or_none()
    if job is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Research job not found")
    if getattr(job, "user_id", None) and job.user_id != _current_user.id and _current_user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied to this research job")

    logs_res = await db.execute(
        select(AgentActivityLog)
        .where(AgentActivityLog.job_id == job.id)
        .order_by(AgentActivityLog.step_number.asc(), AgentActivityLog.created_at.asc())
        .limit(50)
    )
    logs = list(logs_res.scalars().all())
    return _job_to_response(job, logs=logs)


# ---------------------------------------------------------------------------
# 5. GET /api/v1/research/documents
# ---------------------------------------------------------------------------
@router.get("/documents", response_model=ResearchDocumentListResponse)
async def list_research_documents(
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    category: ResearchCategory | None = None,
    document_type: DocumentType | None = None,
    language: str | None = None,
    verification_status: str | None = None,
    verified_only: bool | None = None,
    translation_status: str | None = None,
    copyright_mode: CopyrightMode | None = None,
    q: str | None = None,
    _current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> ResearchDocumentListResponse:
    """List indexed Knowledge Base documents with all 11 metadata fields and strict pagination."""
    conditions = []
    if category:
        conditions.append(ResearchDocument.category == category)
    if document_type:
        conditions.append(ResearchDocument.document_type == document_type)
    if language:
        conditions.append(ResearchDocument.language == language)
    if verification_status:
        conditions.append(ResearchDocument.verification_status == verification_status)
    elif verified_only is True:
        conditions.append(ResearchDocument.verification_status == "verified")
    if translation_status:
        conditions.append(ResearchDocument.translation_status == translation_status)
    if copyright_mode:
        conditions.append(ResearchDocument.copyright_mode == copyright_mode)
    if q and q.strip():
        like = f"%{q.strip()}%"
        conditions.append(
            or_(
                ResearchDocument.original_title.ilike(like),
                ResearchDocument.uzbek_title.ilike(like),
                ResearchDocument.publisher.ilike(like),
            )
        )

    count_stmt = select(func.count(ResearchDocument.id))
    list_stmt = select(ResearchDocument)
    if conditions:
        count_stmt = count_stmt.where(*conditions)
        list_stmt = list_stmt.where(*conditions)

    total = int((await db.execute(count_stmt)).scalar_one() or 0)
    rows = (
        await db.execute(
            list_stmt.order_by(ResearchDocument.created_at.desc()).limit(limit).offset(offset)
        )
    ).scalars().all()

    return ResearchDocumentListResponse(
        items=[ResearchDocumentSummary.model_validate(doc) for doc in rows],
        total=total,
        limit=limit,
        offset=offset,
    )


# ---------------------------------------------------------------------------
# 6. GET /api/v1/research/documents/{document_id}
# ---------------------------------------------------------------------------
@router.get("/documents/{document_id}", response_model=ResearchDocumentDetail)
async def get_research_document(
    document_id: UUID,
    _current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> ResearchDocumentDetail:
    """Fetch full document metadata (all 11 fields) plus extracted/translated chunks."""
    res = await db.execute(
        select(ResearchDocument)
        .options(selectinload(ResearchDocument.chunks))
        .where(ResearchDocument.id == document_id)
    )
    doc = res.scalar_one_or_none()
    if doc is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Research document not found"
        )

    sorted_chunks = sorted(doc.chunks, key=lambda c: c.chunk_index)
    summary = ResearchDocumentSummary.model_validate(doc)
    return ResearchDocumentDetail(
        **summary.model_dump(),
        chunks=[DocumentChunkItem.model_validate(c) for c in sorted_chunks],
    )


# ---------------------------------------------------------------------------
# 7. POST /api/v1/research/translate
# ---------------------------------------------------------------------------
@router.post(
    "/translate",
    response_model=TranslateResponse,
    dependencies=[Depends(enforce_research_rate_limit)],
)
async def translate_engineering_text(
    payload: TranslateRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
    orchestrator: AgentOrchestrator = Depends(get_orchestrator),
) -> TranslateResponse:
    """Translate RU->UZ engineering text with formula/SI locking, validation, and 3-tier copyright guard."""
    doc: ResearchDocument | None = None
    if payload.document_id is not None:
        res = await db.execute(
            select(ResearchDocument).where(ResearchDocument.id == payload.document_id)
        )
        doc = res.scalar_one_or_none()
        if doc is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Research document not found"
            )

    source_text = payload.text or (doc.abstract_original if doc else None) or (doc.original_title if doc else "")
    source_text = source_text.strip()
    if not source_text:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Source text must not be empty",
        )

    effective_mode = _resolve_translation_copyright_mode(payload, doc)
    t0 = time.monotonic()

    if effective_mode == "excerpt_only":
        excerpt_words = source_text.split()[:40]
        short_excerpt = " ".join(excerpt_words)
        if len(short_excerpt) > 280:
            short_excerpt = short_excerpt[:277].rstrip() + "..."
        notice = (
            "Mualliflik huquqi bilan himoyalangan manba: to'liq tarjima taqiqlangan. "
            "Faqat ruxsat etilgan qisqa parcha va asl tildagi qisqacha ma'lumot taqdim etiladi."
        )
        translated_body = (
            f"[Mualliflik huquqi cheklovi — excerpt_only]\n"
            f"{notice}\n"
            f"Ruxsat etilgan qisqa parcha (asl tilda): {short_excerpt}"
        )
        preserved_formulas = [f.raw_text for f in extract_formulas_from_text(short_excerpt)]
        preserved_si = detect_si_units(translated_body)
        terminology_pairs: list[dict[str, str]] = []
        engine_used = "copyright_guard"
        translation_status = "excerpt_only"
        uzbek_title = (doc.uzbek_title or doc.original_title) if doc else None
        validation_dict = {
            "passed": True,
            "is_valid": True,
            "score": 1.0,
            "formula_match_rate": 1.0,
            "formulas_intact": True,
            "si_unit_integrity": True,
            "si_units_intact": True,
            "physical_bounds_ok": True,
            "terminology_consistent": True,
            "issues": [],
            "copyright_mode": "excerpt_only",
            "translation_status": "excerpt_only",
            "copyright_notice": notice,
            "preserved_si_units": preserved_si,
            "uzbek_title": uzbek_title,
        }
    elif effective_mode == "needs_human_review":
        short_excerpt = " ".join(source_text.split()[:60])
        notice = "Litsenziya aniqlashtirilishi kutilmoqda: to'liq tarjima uchun admin tasdig'i talab etiladi."
        translated_body = f"{notice}\nAsl qisqa mazmun: {short_excerpt}"
        preserved_formulas = [f.raw_text for f in extract_formulas_from_text(short_excerpt)]
        preserved_si = detect_si_units(translated_body)
        terminology_pairs = []
        engine_used = "copyright_guard"
        translation_status = "pending_approval"
        uzbek_title = (doc.uzbek_title or doc.original_title) if doc else None
        validation_dict = {
            "passed": True,
            "is_valid": True,
            "score": 1.0,
            "formula_match_rate": 1.0,
            "formulas_intact": True,
            "si_unit_integrity": True,
            "si_units_intact": True,
            "physical_bounds_ok": True,
            "terminology_consistent": True,
            "issues": [],
            "copyright_mode": "needs_human_review",
            "translation_status": "pending_approval",
            "copyright_notice": notice,
            "preserved_si_units": preserved_si,
            "uzbek_title": uzbek_title,
        }
    else:
        tr_result = await orchestrator.translation_agent.translate_text(
            source_text,
            source_lang=payload.source_lang,
            include_bilingual=payload.include_bilingual,
        )
        val_report = await orchestrator.validation_agent.validate(source_text, tr_result)
        translated_body = tr_result.translated_text
        preserved_formulas = list(tr_result.preserved_formulas)
        preserved_si = detect_si_units(translated_body)
        terminology_pairs = list(tr_result.terminology_pairs)
        engine_used = tr_result.engine_used
        translation_status = tr_result.translation_status
        uzbek_title = tr_result.uzbek_title
        notice = tr_result.copyright_notice
        validation_dict = {
            **val_report.to_dict(),
            "is_valid": val_report.passed,
            "formulas_intact": val_report.formula_match_rate == 1.0,
            "si_units_intact": val_report.si_unit_integrity,
            "copyright_mode": "full_translation_permitted",
            "translation_status": translation_status,
            "copyright_notice": notice,
            "preserved_si_units": preserved_si,
            "uzbek_title": uzbek_title,
        }

    duration_ms = int((time.monotonic() - t0) * 1000)

    history_row = TranslationHistory(
        document_id=doc.id if doc is not None else None,
        user_id=current_user.id,
        source_lang=payload.source_lang,
        target_lang=payload.target_lang,
        source_text=source_text,
        translated_text=translated_body,
        preserved_formulas=preserved_formulas,
        terminology_pairs=terminology_pairs,
        validation_report=validation_dict,
        engine_used=engine_used,
    )
    db.add(history_row)
    db.add(
        AgentActivityLog(
            job_id=None,
            document_id=doc.id if doc is not None else None,
            agent_name=orchestrator.translation_agent.agent_name,
            step_number=8,
            action="api_translate_ru_to_uz",
            status="ok",
            duration_ms=duration_ms,
            details={
                "user_id": str(current_user.id),
                "copyright_mode": effective_mode,
                "translation_status": translation_status,
                "engine_used": engine_used,
            },
        )
    )
    await db.commit()
    await db.refresh(history_row)

    return _translation_row_to_response(history_row)


# ---------------------------------------------------------------------------
# 8. GET /api/v1/research/translations
# ---------------------------------------------------------------------------
@router.get("/translations", response_model=TranslationListResponse)
async def list_translation_history(
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    document_id: UUID | None = None,
    all_users: bool = False,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> TranslationListResponse:
    """List persisted RU->UZ translation history (current user + pipeline translations)."""
    conditions = []
    if not (all_users and current_user.role == "admin"):
        conditions.append(
            or_(
                TranslationHistory.user_id == current_user.id,
                TranslationHistory.user_id.is_(None),
            )
        )
    if document_id is not None:
        conditions.append(TranslationHistory.document_id == document_id)

    count_stmt = select(func.count(TranslationHistory.id))
    list_stmt = select(TranslationHistory)
    if conditions:
        count_stmt = count_stmt.where(*conditions)
        list_stmt = list_stmt.where(*conditions)

    total = int((await db.execute(count_stmt)).scalar_one() or 0)
    rows = (
        await db.execute(
            list_stmt.order_by(TranslationHistory.created_at.desc()).limit(limit).offset(offset)
        )
    ).scalars().all()

    return TranslationListResponse(
        items=[_translation_row_to_response(r) for r in rows],
        total=total,
        limit=limit,
        offset=offset,
    )


# ---------------------------------------------------------------------------
# 9. POST /api/v1/research/kb/search
# ---------------------------------------------------------------------------
@router.post(
    "/kb/search",
    response_model=KBSearchResponse,
    dependencies=[Depends(enforce_research_rate_limit)],
)
async def search_knowledge_base(
    payload: KBSearchRequest,
    _current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
    orchestrator: AgentOrchestrator = Depends(get_orchestrator),
) -> KBSearchResponse:
    """Execute real PostgreSQL pgvector cosine + tsvector RRF hybrid search."""
    hits = await orchestrator.kb_agent.hybrid_search(
        db,
        payload.query,
        category=payload.category,
        language=payload.language,
        verified_only=payload.verified_only,
        top_k=payload.limit,
    )
    items = [
        KBSearchHitItem(
            chunk_id=h.chunk_id,
            document_id=h.document_id,
            original_title=h.original_title,
            uzbek_title=h.uzbek_title,
            authors=list(h.authors or []),
            publication_year=h.publication_year,
            publisher=h.publisher,
            doi_or_url=h.doi_or_url,
            language=h.language,
            license_info=h.license_info,
            verification_status=h.verification_status,
            translation_status=h.translation_status,
            copyright_mode=h.copyright_mode,
            chapter_title=h.chapter_title,
            page_start=h.page_start,
            page_end=h.page_end,
            content_original=h.content_original,
            content_uzbek=h.content_uzbek,
            formulas=list(h.formulas or []),
            score=h.rrf_score,
            rrf_score=h.rrf_score,
            vector_distance=h.vector_distance,
            fts_rank=h.fts_rank,
        )
        for h in hits
    ]
    return KBSearchResponse(query=payload.query, total=len(items), items=items)


# ---------------------------------------------------------------------------
# 10. POST /api/v1/research/tutor/query
# ---------------------------------------------------------------------------
@router.post(
    "/tutor/query",
    response_model=RAGQueryResponse,
    dependencies=[Depends(enforce_research_rate_limit)],
)
async def query_rag_tutor(
    payload: RAGQueryRequest,
    _current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
    orchestrator: AgentOrchestrator = Depends(get_orchestrator),
) -> RAGQueryResponse:
    """Answer engineering questions via Agent 7 (RAG AI Tutor) with exact DB citations."""
    cited = await orchestrator.tutor_agent.answer_research_query(
        db,
        payload.query,
        language=payload.lang,
        category=payload.category,
        auto_discover_if_sparse=payload.auto_discover_if_sparse,
        orchestrator=orchestrator if payload.auto_discover_if_sparse else None,
        top_k=payload.top_k,
    )

    citations = [
        CitationOut(
            index=c.index,
            document_id=c.document_id,
            original_title=c.original_title,
            uzbek_title=c.uzbek_title,
            title=c.uzbek_title or c.original_title,
            authors=list(c.authors or []),
            publication_year=c.publication_year,
            publisher=c.publisher,
            language=c.language,
            doi_or_url=c.doi_or_url,
            url=c.doi_or_url,
            license_info=c.license_info,
            chapter_page_ref=c.chapter_page_ref,
            verification_status=c.verification_status,
            translation_status=c.translation_status,
        )
        for c in cited.citations
    ]

    return RAGQueryResponse(
        query=payload.query,
        lang=payload.lang,
        answer=cited.answer,
        citations=citations,
        retrieved_chunks_count=cited.retrieved_chunks_count,
        auto_discovered=cited.auto_discovered,
        ai_mode=settings.ai_mode,
        engine_used=cited.engine_used,
    )


# ---------------------------------------------------------------------------
# 11. GET /api/v1/research/monitor/activity
# ---------------------------------------------------------------------------
@router.get("/monitor/activity", response_model=AgentActivityListResponse)
async def get_agent_activity_monitor(
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
    agent_name: str | None = None,
    job_id: UUID | None = None,
    status_filter: str | None = Query(default=None, alias="status"),
    _current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> AgentActivityListResponse:
    """Return paginated agent activity logs, active jobs, provider rate-limits, and pending approval count."""
    conditions = []
    if agent_name:
        conditions.append(AgentActivityLog.agent_name == agent_name)
    if job_id is not None:
        conditions.append(AgentActivityLog.job_id == job_id)
    if status_filter:
        conditions.append(AgentActivityLog.status == status_filter)

    count_stmt = select(func.count(AgentActivityLog.id))
    list_stmt = select(AgentActivityLog)
    if conditions:
        count_stmt = count_stmt.where(*conditions)
        list_stmt = list_stmt.where(*conditions)

    total = int((await db.execute(count_stmt)).scalar_one() or 0)
    log_rows = (
        await db.execute(
            list_stmt.order_by(AgentActivityLog.created_at.desc()).limit(limit).offset(offset)
        )
    ).scalars().all()

    active_jobs_rows = (
        await db.execute(
            select(ResearchJob)
            .where(ResearchJob.status.in_(("queued", "running")))
            .order_by(ResearchJob.created_at.desc())
            .limit(10)
        )
    ).scalars().all()

    pending_approvals_count = int(
        (
            await db.execute(
                select(func.count(ApprovalQueue.id)).where(ApprovalQueue.status == "pending")
            )
        ).scalar_one()
        or 0
    )

    rate_limits = [
        ProviderRateLimitItem(**entry) for entry in global_rate_limit_tracker.snapshot()
    ]

    return AgentActivityListResponse(
        items=[AgentActivityLogItem.model_validate(r) for r in log_rows],
        total=total,
        limit=limit,
        offset=offset,
        rate_limits=rate_limits,
        active_jobs=[_job_to_response(j) for j in active_jobs_rows],
        pending_approvals_count=pending_approvals_count,
    )


# ---------------------------------------------------------------------------
# 12. GET /api/v1/research/approvals
# ---------------------------------------------------------------------------
@router.get("/approvals", response_model=ApprovalListResponse)
async def list_approval_queue(
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    status_filter: ApprovalStatus | None = Query(default=None, alias="status"),
    action_type: ApprovalActionType | None = None,
    _current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> ApprovalListResponse:
    """List Human-in-the-Loop approval queue items (readable by student/engineer/admin)."""
    conditions = []
    if status_filter:
        conditions.append(ApprovalQueue.status == status_filter)
    if action_type:
        conditions.append(ApprovalQueue.action_type == action_type)

    count_stmt = select(func.count(ApprovalQueue.id))
    list_stmt = select(ApprovalQueue, ResearchDocument.original_title).outerjoin(
        ResearchDocument, ApprovalQueue.document_id == ResearchDocument.id
    )
    if conditions:
        count_stmt = count_stmt.where(*conditions)
        list_stmt = list_stmt.where(*conditions)

    total = int((await db.execute(count_stmt)).scalar_one() or 0)
    rows = (
        await db.execute(
            list_stmt.order_by(ApprovalQueue.created_at.desc()).limit(limit).offset(offset)
        )
    ).all()

    items = [
        ApprovalItem(
            id=approval.id,
            document_id=approval.document_id,
            document_title=doc_title,
            action_type=approval.action_type,  # type: ignore[arg-type]
            reason=approval.reason,
            status=approval.status,  # type: ignore[arg-type]
            reviewed_by=approval.reviewed_by,
            review_note=approval.review_note,
            created_at=approval.created_at,
            reviewed_at=approval.reviewed_at,
        )
        for approval, doc_title in rows
    ]

    return ApprovalListResponse(
        items=items,
        total=total,
        limit=limit,
        offset=offset,
    )


# ---------------------------------------------------------------------------
# 13. POST /api/v1/research/approvals/{approval_id}/decision
# ---------------------------------------------------------------------------
@router.post("/approvals/{approval_id}/decision", response_model=ApprovalItem)
async def decide_approval_item(
    approval_id: UUID,
    payload: ApprovalDecisionRequest,
    admin_user: User = Depends(require_roles("admin")),
    db: AsyncSession = Depends(get_db),
    orchestrator: AgentOrchestrator = Depends(get_orchestrator),
) -> ApprovalItem:
    """Admin-only HITL approval/rejection decision (RBAC enforced BEFORE any DB lookup)."""
    try:
        updated = await orchestrator.process_approval_decision(
            db,
            approval_id=approval_id,
            decision=payload.decision,
            reviewer_id=admin_user.id,
            review_note=payload.notes,
        )
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc

    doc_title: str | None = None
    doc_res = await db.execute(
        select(ResearchDocument.original_title).where(ResearchDocument.id == updated.document_id)
    )
    doc_title = doc_res.scalar_one_or_none()

    return ApprovalItem(
        id=updated.id,
        document_id=updated.document_id,
        document_title=doc_title,
        action_type=updated.action_type,  # type: ignore[arg-type]
        reason=updated.reason,
        status=updated.status,  # type: ignore[arg-type]
        reviewed_by=updated.reviewed_by,
        review_note=updated.review_note,
        created_at=updated.created_at,
        reviewed_at=updated.reviewed_at,
    )
