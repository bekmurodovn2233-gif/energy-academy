"""Central AI Agent Orchestrator: 12-step autonomous pipeline, concurrency, retries, logging & HITL."""

from __future__ import annotations

import asyncio
import time
import uuid
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import httpx
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.agents.knowledge_base_agent import (
    DocumentIndexPayload,
    KnowledgeBaseAgent,
    chunk_text_by_pages,
)
from app.agents.research_agent import DiscoveryBatch, ResearchAgent
from app.agents.retrieval_agent import DocumentRetrievalAgent, ExtractedDocument
from app.agents.translation_agent import RussianUzbekTranslationAgent, TranslationResult
from app.agents.tutor_agent import AITutorAgent, CitedTutorResponse
from app.agents.validation_agent import EngineeringValidationAgent, ValidationReport
from app.agents.verification_agent import SourceVerificationAgent, VerificationResult
from app.core.database import AsyncSessionLocal
from app.models.research import (
    AgentActivityLog,
    ApprovalQueue,
    DocumentChunk,
    ResearchDocument,
    ResearchJob,
    TranslationHistory,
)


class AgentOrchestrator:
    """Central coordinator orchestrating all 7 specialized agents across the 12-step pipeline."""

    def __init__(
        self,
        *,
        research_agent: ResearchAgent | None = None,
        verification_agent: SourceVerificationAgent | None = None,
        retrieval_agent: DocumentRetrievalAgent | None = None,
        translation_agent: RussianUzbekTranslationAgent | None = None,
        validation_agent: EngineeringValidationAgent | None = None,
        kb_agent: KnowledgeBaseAgent | None = None,
        tutor_agent: AITutorAgent | None = None,
        client: httpx.AsyncClient | None = None,
        storage_dir: str | Path = "storage/documents",
        max_concurrent_retrievals: int = 3,
    ) -> None:
        self.research_agent = research_agent or ResearchAgent(client=client)
        self.verification_agent = verification_agent or SourceVerificationAgent(client=client)
        self.retrieval_agent = retrieval_agent or DocumentRetrievalAgent(
            storage_dir=storage_dir, client=client
        )
        self.translation_agent = translation_agent or RussianUzbekTranslationAgent(client=client)
        self.validation_agent = validation_agent or EngineeringValidationAgent()
        self.kb_agent = kb_agent or KnowledgeBaseAgent()
        self.tutor_agent = tutor_agent or AITutorAgent(kb_agent=self.kb_agent, client=client)
        self._retrieval_sem = asyncio.Semaphore(max_concurrent_retrievals)

    async def _log_activity(
        self,
        db: AsyncSession,
        *,
        job_id: uuid.UUID | None,
        agent_name: str,
        step_number: int,
        action: str,
        status: str = "ok",
        duration_ms: int = 0,
        document_id: uuid.UUID | None = None,
        details: dict[str, Any] | None = None,
        error_message: str | None = None,
    ) -> AgentActivityLog:
        entry = AgentActivityLog(
            job_id=job_id,
            document_id=document_id,
            agent_name=agent_name,
            step_number=step_number,
            action=action,
            status=status,
            duration_ms=duration_ms,
            details=details or {},
            error_message=error_message,
        )
        db.add(entry)
        await db.flush()
        return entry

    async def run_research_pipeline(
        self,
        db: AsyncSession,
        *,
        query: str,
        category: str | None = None,
        user_id: uuid.UUID | None = None,
        languages: list[str] | None = None,
        limit_per_provider: int = 4,
        max_documents: int = 6,
    ) -> tuple[ResearchJob, list[ResearchDocument]]:
        """Execute the full 12-step autonomous literature discovery, verification, retrieval, translation, validation, and KB indexing pipeline."""
        job = ResearchJob(
            user_id=user_id,
            query=query,
            category=category,
            status="running",
            current_step=1,
            total_steps=12,
            stats={},
            result_summary={},
        )
        db.add(job)
        await db.commit()
        await db.refresh(job)
        return await self._execute_pipeline_for_job(
            db,
            job,
            query=query,
            category=category,
            user_id=user_id,
            languages=languages,
            limit_per_provider=limit_per_provider,
            max_documents=max_documents,
        )

    async def run_job_background(
        self,
        job_id: uuid.UUID,
        *,
        query: str,
        category: str | None = None,
        user_id: uuid.UUID | None = None,
        languages: list[str] | None = None,
        limit_per_provider: int = 3,
        max_documents: int = 5,
    ) -> None:
        """Run a queued ResearchJob in a fresh AsyncSessionLocal (never reusing request-scoped DB)."""
        async with AsyncSessionLocal() as bg_db:
            res = await bg_db.execute(select(ResearchJob).where(ResearchJob.id == job_id))
            job = res.scalar_one_or_none()
            if job is None:
                return
            job.status = "running"
            job.current_step = 1
            await bg_db.commit()
            await bg_db.refresh(job)
            try:
                await self._execute_pipeline_for_job(
                    bg_db,
                    job,
                    query=query,
                    category=category,
                    user_id=user_id,
                    languages=languages,
                    limit_per_provider=limit_per_provider,
                    max_documents=max_documents,
                )
            except Exception:
                # Failure status & error log are already persisted by _execute_pipeline_for_job
                return

    async def _execute_pipeline_for_job(
        self,
        db: AsyncSession,
        job: ResearchJob,
        *,
        query: str,
        category: str | None = None,
        user_id: uuid.UUID | None = None,
        languages: list[str] | None = None,
        limit_per_provider: int = 4,
        max_documents: int = 6,
    ) -> tuple[ResearchJob, list[ResearchDocument]]:
        indexed_docs: list[ResearchDocument] = []
        approvals_created = 0
        translated_count = 0
        validation_passed_count = 0

        try:
            # STEP 1: Search engineering literature across all providers concurrently
            t0 = time.monotonic()
            discovery: DiscoveryBatch = await self.research_agent.discover(
                query,
                category=category,
                languages=languages or ["ru", "en"],
                limit_per_provider=limit_per_provider,
            )
            await self._log_activity(
                db,
                job_id=job.id,
                agent_name=self.research_agent.agent_name,
                step_number=1,
                action="search_engineering_literature",
                duration_ms=int((time.monotonic() - t0) * 1000),
                details={
                    "ru_query": discovery.ru_query,
                    "en_query": discovery.en_query,
                    "raw_found": discovery.total_raw_found,
                    "providers": discovery.provider_statuses,
                },
            )

            # STEP 2: Identify relevant publications (deduplicated & RU-prioritized)
            job.current_step = 2
            selected_candidates = discovery.candidates[:max_documents]
            await self._log_activity(
                db,
                job_id=job.id,
                agent_name=self.research_agent.agent_name,
                step_number=2,
                action="identify_relevant_publications",
                details={
                    "unique_candidates": len(discovery.candidates),
                    "duplicates_removed": discovery.duplicates_removed,
                    "selected_for_processing": len(selected_candidates),
                },
            )

            # STEP 3: Verify bibliographic info & licenses concurrently
            job.current_step = 3
            t3 = time.monotonic()
            verifications: list[VerificationResult] = await asyncio.gather(
                *(self.verification_agent.verify(cand) for cand in selected_candidates)
            )
            await self._log_activity(
                db,
                job_id=job.id,
                agent_name=self.verification_agent.agent_name,
                step_number=3,
                action="verify_bibliographic_and_licenses",
                duration_ms=int((time.monotonic() - t3) * 1000),
                details={
                    "verified": sum(1 for v in verifications if v.verification_status == "verified"),
                    "needs_review": sum(1 for v in verifications if v.verification_status == "needs_review"),
                    "excerpt_only": sum(1 for v in verifications if v.copyright_mode == "excerpt_only"),
                },
            )

            # STEP 4: Check full-text availability
            job.current_step = 4
            oa_available = sum(1 for v in verifications if v.candidate.is_oa and v.candidate.pdf_url)
            await self._log_activity(
                db,
                job_id=job.id,
                agent_name=self.verification_agent.agent_name,
                step_number=4,
                action="check_full_text_availability",
                details={"oa_pdf_candidates": oa_available, "total_checked": len(verifications)},
            )

            # STEPS 5, 6, 7: Retrieve permitted documents, extract text/tables/formulas, detect language
            job.current_step = 5
            t5 = time.monotonic()

            async def _bounded_retrieve(ver: VerificationResult) -> ExtractedDocument:
                async with self._retrieval_sem:
                    return await self.retrieval_agent.retrieve_and_extract(ver)

            extracted_docs: list[ExtractedDocument] = await asyncio.gather(
                *(_bounded_retrieve(v) for v in verifications)
            )
            await self._log_activity(
                db,
                job_id=job.id,
                agent_name=self.retrieval_agent.agent_name,
                step_number=5,
                action="retrieve_permitted_documents",
                duration_ms=int((time.monotonic() - t5) * 1000),
                details={
                    "retrieved_pdfs": sum(1 for e in extracted_docs if e.retrieved_from_pdf),
                    "metadata_or_excerpt": sum(1 for e in extracted_docs if not e.retrieved_from_pdf),
                },
            )

            job.current_step = 6
            await self._log_activity(
                db,
                job_id=job.id,
                agent_name=self.retrieval_agent.agent_name,
                step_number=6,
                action="extract_pdf_text_tables_formulas",
                details={
                    "total_pages": sum(len(e.pages) for e in extracted_docs),
                    "total_tables": sum(len(e.tables) for e in extracted_docs),
                    "total_formulas": sum(len(e.formulas) for e in extracted_docs),
                },
            )

            job.current_step = 7
            lang_dist: dict[str, int] = {}
            for e in extracted_docs:
                lang_dist[e.detected_language] = lang_dist.get(e.detected_language, 0) + 1
            await self._log_activity(
                db,
                job_id=job.id,
                agent_name=self.retrieval_agent.agent_name,
                step_number=7,
                action="detect_document_language",
                details={"languages_detected": lang_dist},
            )

            # STEPS 8, 9, 10: Translate eligible RU -> UZ, Validate, Index into PostgreSQL + pgvector
            for ext in extracted_docs:
                ver = ext.verification
                cand = ver.candidate

                # STEP 8: Translate
                job.current_step = 8
                t8 = time.monotonic()
                translation: TranslationResult = await self.translation_agent.translate(
                    ext, copyright_mode=ver.copyright_mode
                )
                if translation.translation_status == "translated":
                    translated_count += 1
                await self._log_activity(
                    db,
                    job_id=job.id,
                    agent_name=self.translation_agent.agent_name,
                    step_number=8,
                    action="translate_eligible_material",
                    duration_ms=int((time.monotonic() - t8) * 1000),
                    details={
                        "title": cand.original_title[:100],
                        "copyright_mode": ver.copyright_mode,
                        "translation_status": translation.translation_status,
                        "engine_used": translation.engine_used,
                    },
                )

                # STEP 9: Validate translation & technical accuracy (with 1 safe retry if fixable)
                job.current_step = 9
                t9 = time.monotonic()
                source_formula_strs = [f.raw_text for f in ext.formulas]
                val_report: ValidationReport = await self.validation_agent.validate(
                    ext.full_text,
                    translation,
                    source_formulas=source_formula_strs if translation.translation_status == "translated" else [],
                )
                if not val_report.passed and translation.translation_status == "translated":
                    # Retry once using deterministic placeholder-locking path
                    translation = await self.translation_agent.translate_text(
                        ext.full_text, source_lang=ext.detected_language, include_bilingual=True
                    )
                    val_report = await self.validation_agent.validate(
                        ext.full_text, translation, source_formulas=source_formula_strs
                    )
                if val_report.passed:
                    validation_passed_count += 1

                await self._log_activity(
                    db,
                    job_id=job.id,
                    agent_name=self.validation_agent.agent_name,
                    step_number=9,
                    action="validate_translation_and_accuracy",
                    status="ok" if val_report.passed else "warning",
                    duration_ms=int((time.monotonic() - t9) * 1000),
                    details=val_report.to_dict(),
                )

                # STEP 10: Index content in PostgreSQL + pgvector
                job.current_step = 10
                t10 = time.monotonic()
                payload = DocumentIndexPayload(
                    dedup_hash=ver.dedup_hash,
                    original_title=cand.original_title,
                    uzbek_title=translation.uzbek_title,
                    authors=cand.authors,
                    publication_year=cand.publication_year,
                    publisher=cand.publisher,
                    language=ext.detected_language,
                    doi_or_url=cand.doi_or_url,
                    license_info=ver.license_normalized,
                    translation_status=translation.translation_status,
                    verification_status=ver.verification_status,
                    chapter_page_refs=ext.chapter_page_refs,
                    category=category,
                    doi=cand.doi,
                    source_provider=cand.source_provider,
                    pdf_url=cand.pdf_url,
                    local_pdf_path=ext.local_pdf_path,
                    file_sha256=ext.file_sha256,
                    copyright_mode=ver.copyright_mode,
                    credibility_score=ver.credibility_score,
                    validation_score=val_report.score,
                    abstract_original=cand.abstract_original,
                    summary_uzbek=translation.translated_text[:1000],
                    document_type=cand.document_type,
                )
                page_tuples = [(p.page_number, p.chapter_heading, p.text) for p in ext.pages]
                chunks_in = chunk_text_by_pages(
                    page_tuples,
                    translated_text=translation.translated_text,
                    formulas=[asdict(f) for f in ext.formulas],
                    tables=[asdict(t) for t in ext.tables],
                )
                doc_row, created_new = await self.kb_agent.index_document(db, payload, chunks_in)
                indexed_docs.append(doc_row)

                # Persist translation history when translated
                if translation.translation_status == "translated" and created_new:
                    db.add(
                        TranslationHistory(
                            document_id=doc_row.id,
                            user_id=user_id,
                            source_lang=translation.source_lang,
                            target_lang=translation.target_lang,
                            source_text=ext.full_text[:8000],
                            translated_text=translation.translated_text[:8000],
                            preserved_formulas=translation.preserved_formulas,
                            terminology_pairs=translation.terminology_pairs,
                            validation_report=val_report.to_dict(),
                            engine_used=translation.engine_used,
                        )
                    )

                # Create Human-in-the-Loop approval item for uncertain sources / pending translations
                if ver.needs_human_approval and created_new:
                    action_type = (
                        "approve_translation"
                        if ver.copyright_mode == "needs_human_review"
                        else "verify_uncertain_source"
                    )
                    db.add(
                        ApprovalQueue(
                            document_id=doc_row.id,
                            action_type=action_type,
                            reason=ver.approval_reason or "Uncertain source or license requires admin review",
                            status="pending",
                        )
                    )
                    approvals_created += 1

                await self._log_activity(
                    db,
                    job_id=job.id,
                    document_id=doc_row.id,
                    agent_name=self.kb_agent.agent_name,
                    step_number=10,
                    action="index_document_in_pgvector",
                    duration_ms=int((time.monotonic() - t10) * 1000),
                    details={"created_new": created_new, "chunks": len(chunks_in)},
                )

            # STEP 11: Make material searchable via AI Tutor
            job.current_step = 11
            await self._log_activity(
                db,
                job_id=job.id,
                agent_name=self.tutor_agent.agent_name,
                step_number=11,
                action="make_searchable_via_ai_tutor",
                details={"indexed_documents": len(indexed_docs)},
            )

            # STEP 12: Display original source & publication info
            job.current_step = 12
            had_provider_errors = any(
                s.get("status") == "error" for s in discovery.provider_statuses
            )
            job.status = "partial" if (had_provider_errors and indexed_docs) else "completed"
            job.completed_at = datetime.now(timezone.utc)
            job.stats = {
                "raw_discovered": discovery.total_raw_found,
                "duplicates_removed": discovery.duplicates_removed,
                "processed": len(extracted_docs),
                "indexed": len(indexed_docs),
                "translated": translated_count,
                "validation_passed": validation_passed_count,
                "approvals_queued": approvals_created,
            }
            job.result_summary = {
                "ru_query": discovery.ru_query,
                "en_query": discovery.en_query,
                "provider_statuses": discovery.provider_statuses,
                "document_ids": [str(d.id) for d in indexed_docs],
            }
            await self._log_activity(
                db,
                job_id=job.id,
                agent_name="orchestrator",
                step_number=12,
                action="pipeline_completed_with_citations",
                details=job.stats,
            )
            await db.commit()
            await db.refresh(job)
            return job, indexed_docs
        except Exception as exc:
            job.status = "failed"
            job.completed_at = datetime.now(timezone.utc)
            await self._log_activity(
                db,
                job_id=job.id,
                agent_name="orchestrator",
                step_number=job.current_step,
                action="pipeline_error",
                status="error",
                error_message=str(exc),
            )
            await db.commit()
            raise

    async def ask_autonomous(
        self,
        db: AsyncSession,
        *,
        question: str,
        category: str | None = None,
        language: str = "uz",
        user_id: uuid.UUID | None = None,
    ) -> tuple[ResearchJob | None, CitedTutorResponse]:
        """Run end-to-end autonomous pipeline if needed and return cited Uzbek engineering answer."""
        existing_hits = await self.kb_agent.hybrid_search(
            db, question, category=category, verified_only=True, top_k=5
        )
        job: ResearchJob | None = None
        if len(existing_hits) < 2:
            job, _ = await self.run_research_pipeline(
                db,
                query=question,
                category=category,
                user_id=user_id,
                limit_per_provider=3,
                max_documents=5,
            )
        response = await self.tutor_agent.answer_research_query(
            db,
            question,
            language=language,
            category=category,
            auto_discover_if_sparse=False,
        )
        response.auto_discovered = job is not None
        return job, response

    async def process_approval_decision(
        self,
        db: AsyncSession,
        *,
        approval_id: uuid.UUID,
        decision: str,  # approved | rejected
        reviewer_id: uuid.UUID,
        review_note: str | None = None,
    ) -> ApprovalQueue:
        """Process admin HITL approval/rejection and resume pipeline from Step 8 when approved."""
        res = await db.execute(select(ApprovalQueue).where(ApprovalQueue.id == approval_id))
        approval = res.scalar_one_or_none()
        if approval is None:
            raise ValueError("Approval queue item not found")

        doc_res = await db.execute(
            select(ResearchDocument).where(ResearchDocument.id == approval.document_id)
        )
        doc = doc_res.scalar_one_or_none()
        if doc is None:
            raise ValueError("Linked research document not found")

        approval.status = decision
        approval.reviewed_by = reviewer_id
        approval.review_note = review_note
        approval.reviewed_at = datetime.now(timezone.utc)

        if decision == "rejected":
            doc.verification_status = "rejected"
            await self._log_activity(
                db,
                job_id=None,
                document_id=doc.id,
                agent_name="orchestrator",
                step_number=8,
                action="hitl_approval_rejected",
                details={"approval_id": str(approval.id), "review_note": review_note},
            )
            await db.commit()
            await db.refresh(approval)
            return approval

        # Approved: resume from Step 8 (translate -> validate -> re-index as verified)
        if approval.action_type == "delete_verified_doc":
            # Snapshot approval fields into a detached copy BEFORE cascading doc delete
            # so callers/FastAPI serialization never encounter ObjectDeletedError.
            approval_snapshot = ApprovalQueue(
                id=approval.id,
                document_id=approval.document_id,
                action_type=approval.action_type,
                reason=approval.reason,
                status=approval.status,
                reviewed_by=approval.reviewed_by,
                review_note=approval.review_note,
                created_at=approval.created_at,
                reviewed_at=approval.reviewed_at,
            )
            await self._log_activity(
                db,
                job_id=None,
                document_id=doc.id,
                agent_name="orchestrator",
                step_number=10,
                action="hitl_approved_delete_verified_doc",
                details={"approval_id": str(approval.id), "review_note": review_note},
            )
            await db.delete(doc)
            await db.commit()
            return approval_snapshot

        source_text = doc.abstract_original or doc.original_title
        tr_result = await self.translation_agent.translate_text(
            source_text, source_lang=doc.language, include_bilingual=True
        )
        val_report = await self.validation_agent.validate(source_text, tr_result)

        payload = DocumentIndexPayload(
            dedup_hash=doc.dedup_hash,
            original_title=doc.original_title,
            uzbek_title=tr_result.uzbek_title or doc.uzbek_title,
            authors=doc.authors,
            publication_year=doc.publication_year,
            publisher=doc.publisher,
            language=doc.language,
            doi_or_url=doc.doi_or_url,
            license_info=doc.license_info,
            translation_status="translated",
            verification_status="verified",
            chapter_page_refs=doc.chapter_page_refs,
            category=doc.category,
            doi=doc.doi,
            source_provider=doc.source_provider,
            pdf_url=doc.pdf_url,
            local_pdf_path=doc.local_pdf_path,
            file_sha256=doc.file_sha256,
            copyright_mode="full_translation_permitted",
            credibility_score=doc.credibility_score,
            validation_score=val_report.score,
            abstract_original=doc.abstract_original,
            summary_uzbek=tr_result.translated_text[:1000],
            document_type=doc.document_type,
        )
        existing_chunk_id = (
            await db.execute(
                select(DocumentChunk.id).where(DocumentChunk.document_id == doc.id).limit(1)
            )
        ).scalar_one_or_none()
        if existing_chunk_id is not None:
            await self.kb_agent.index_document(db, payload, [], overwrite_chunks_if_exists=False)
        else:
            chunks = chunk_text_by_pages(
                [(1, "Approved Content", source_text)],
                translated_text=tr_result.translated_text,
            )
            await self.kb_agent.index_document(db, payload, chunks, overwrite_chunks_if_exists=True)

        await self._log_activity(
            db,
            job_id=None,
            document_id=doc.id,
            agent_name="orchestrator",
            step_number=10,
            action="hitl_approved_and_reindexed",
            details={
                "approval_id": str(approval.id),
                "validation_score": val_report.score,
            },
        )
        await db.commit()
        await db.refresh(approval)
        return approval
