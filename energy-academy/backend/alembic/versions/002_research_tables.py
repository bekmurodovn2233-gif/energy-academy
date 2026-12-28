"""Research knowledge base, pgvector chunks, jobs, activity logs, translations, and HITL approvals.

Revision ID: 002_research_tables
Revises: 001_initial_core
Create Date: 2026-12-26 20:05:00
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op
from pgvector.sqlalchemy import Vector
from sqlalchemy.dialects import postgresql

revision: str = "002_research_tables"
down_revision: str | None = "001_initial_core"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.execute("CREATE EXTENSION IF NOT EXISTS vector;")

    op.create_table(
        "research_documents",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, nullable=False),
        sa.Column("dedup_hash", sa.String(length=64), nullable=False),
        sa.Column("category", sa.String(length=64), nullable=True),
        sa.Column("original_title", sa.Text(), nullable=False),
        sa.Column("uzbek_title", sa.Text(), nullable=True),
        sa.Column(
            "authors",
            postgresql.JSONB(astext_type=sa.Text()),
            nullable=False,
            server_default=sa.text("'[]'::jsonb"),
        ),
        sa.Column("publication_year", sa.Integer(), nullable=True),
        sa.Column("publisher", sa.Text(), nullable=True),
        sa.Column("language", sa.String(length=16), nullable=False),
        sa.Column("doi_or_url", sa.Text(), nullable=False),
        sa.Column("license_info", sa.String(length=128), nullable=True),
        sa.Column(
            "translation_status",
            sa.String(length=32),
            nullable=False,
            server_default=sa.text("'pending'"),
        ),
        sa.Column(
            "verification_status",
            sa.String(length=32),
            nullable=False,
            server_default=sa.text("'pending'"),
        ),
        sa.Column(
            "chapter_page_refs",
            postgresql.JSONB(astext_type=sa.Text()),
            nullable=False,
            server_default=sa.text("'[]'::jsonb"),
        ),
        sa.Column("doi", sa.String(length=255), nullable=True),
        sa.Column("source_provider", sa.String(length=64), nullable=True),
        sa.Column("pdf_url", sa.Text(), nullable=True),
        sa.Column("local_pdf_path", sa.Text(), nullable=True),
        sa.Column("file_sha256", sa.String(length=64), nullable=True),
        sa.Column(
            "copyright_mode",
            sa.String(length=32),
            nullable=False,
            server_default=sa.text("'excerpt_only'"),
        ),
        sa.Column("credibility_score", sa.Float(), nullable=True),
        sa.Column("validation_score", sa.Float(), nullable=True),
        sa.Column("abstract_original", sa.Text(), nullable=True),
        sa.Column("summary_uzbek", sa.Text(), nullable=True),
        sa.Column(
            "document_type",
            sa.String(length=32),
            nullable=False,
            server_default=sa.text("'paper'"),
        ),
        sa.Column(
            "is_indexed",
            sa.Boolean(),
            nullable=False,
            server_default=sa.text("false"),
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.text("now()"),
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.text("now()"),
        ),
        sa.CheckConstraint(
            "copyright_mode IN ('full_translation_permitted', 'needs_human_review', 'excerpt_only')",
            name="ck_research_documents_copyright_mode",
        ),
        sa.CheckConstraint(
            "document_type IN ('paper', 'book', 'thesis', 'report')",
            name="ck_research_documents_document_type",
        ),
        sa.UniqueConstraint("dedup_hash", name="uq_research_documents_dedup_hash"),
    )
    op.create_index("ix_research_documents_dedup_hash", "research_documents", ["dedup_hash"], unique=True)
    op.create_index("ix_research_documents_category", "research_documents", ["category"], unique=False)
    op.create_index("ix_research_documents_doi", "research_documents", ["doi"], unique=False)
    op.create_index("ix_research_documents_file_sha256", "research_documents", ["file_sha256"], unique=False)

    op.create_table(
        "document_chunks",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, nullable=False),
        sa.Column(
            "document_id",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("research_documents.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("chunk_index", sa.Integer(), nullable=False, server_default=sa.text("0")),
        sa.Column("chapter_title", sa.Text(), nullable=True),
        sa.Column("page_start", sa.Integer(), nullable=True),
        sa.Column("page_end", sa.Integer(), nullable=True),
        sa.Column("content_original", sa.Text(), nullable=False),
        sa.Column("content_uzbek", sa.Text(), nullable=True),
        sa.Column(
            "formulas",
            postgresql.JSONB(astext_type=sa.Text()),
            nullable=False,
            server_default=sa.text("'[]'::jsonb"),
        ),
        sa.Column(
            "tables",
            postgresql.JSONB(astext_type=sa.Text()),
            nullable=False,
            server_default=sa.text("'[]'::jsonb"),
        ),
        sa.Column("embedding", Vector(384), nullable=True),
        sa.Column("search_tsv", postgresql.TSVECTOR(), nullable=True),
    )
    op.create_index("ix_document_chunks_document_id", "document_chunks", ["document_id"], unique=False)
    op.execute(
        "CREATE INDEX ix_document_chunks_embedding_hnsw "
        "ON document_chunks USING hnsw (embedding vector_cosine_ops);"
    )
    op.execute(
        "CREATE INDEX ix_document_chunks_search_tsv "
        "ON document_chunks USING gin (search_tsv);"
    )

    op.create_table(
        "research_jobs",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, nullable=False),
        sa.Column(
            "user_id",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("users.id", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column("query", sa.Text(), nullable=False),
        sa.Column("category", sa.String(length=64), nullable=True),
        sa.Column(
            "status",
            sa.String(length=32),
            nullable=False,
            server_default=sa.text("'queued'"),
        ),
        sa.Column("current_step", sa.Integer(), nullable=False, server_default=sa.text("0")),
        sa.Column("total_steps", sa.Integer(), nullable=False, server_default=sa.text("12")),
        sa.Column(
            "stats",
            postgresql.JSONB(astext_type=sa.Text()),
            nullable=False,
            server_default=sa.text("'{}'::jsonb"),
        ),
        sa.Column(
            "result_summary",
            postgresql.JSONB(astext_type=sa.Text()),
            nullable=False,
            server_default=sa.text("'{}'::jsonb"),
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.text("now()"),
        ),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.CheckConstraint(
            "status IN ('queued', 'running', 'completed', 'partial', 'failed')",
            name="ck_research_jobs_status",
        ),
    )
    op.create_index("ix_research_jobs_user_id", "research_jobs", ["user_id"], unique=False)

    op.create_table(
        "agent_activity_logs",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, nullable=False),
        sa.Column(
            "job_id",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("research_jobs.id", ondelete="CASCADE"),
            nullable=True,
        ),
        sa.Column("document_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("agent_name", sa.String(length=64), nullable=False),
        sa.Column("step_number", sa.Integer(), nullable=True),
        sa.Column("action", sa.String(length=128), nullable=False),
        sa.Column("status", sa.String(length=32), nullable=False, server_default=sa.text("'ok'")),
        sa.Column("duration_ms", sa.Integer(), nullable=False, server_default=sa.text("0")),
        sa.Column(
            "details",
            postgresql.JSONB(astext_type=sa.Text()),
            nullable=False,
            server_default=sa.text("'{}'::jsonb"),
        ),
        sa.Column("error_message", sa.Text(), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.text("now()"),
        ),
    )
    op.create_index("ix_agent_activity_logs_job_id", "agent_activity_logs", ["job_id"], unique=False)
    op.create_index("ix_agent_activity_logs_agent_name", "agent_activity_logs", ["agent_name"], unique=False)
    op.create_index("ix_agent_activity_logs_created_at", "agent_activity_logs", ["created_at"], unique=False)

    op.create_table(
        "translation_history",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, nullable=False),
        sa.Column(
            "document_id",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("research_documents.id", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column(
            "user_id",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("users.id", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column("source_lang", sa.String(length=16), nullable=False, server_default=sa.text("'ru'")),
        sa.Column("target_lang", sa.String(length=16), nullable=False, server_default=sa.text("'uz'")),
        sa.Column("source_text", sa.Text(), nullable=False),
        sa.Column("translated_text", sa.Text(), nullable=False),
        sa.Column(
            "preserved_formulas",
            postgresql.JSONB(astext_type=sa.Text()),
            nullable=False,
            server_default=sa.text("'[]'::jsonb"),
        ),
        sa.Column(
            "terminology_pairs",
            postgresql.JSONB(astext_type=sa.Text()),
            nullable=False,
            server_default=sa.text("'[]'::jsonb"),
        ),
        sa.Column(
            "validation_report",
            postgresql.JSONB(astext_type=sa.Text()),
            nullable=False,
            server_default=sa.text("'{}'::jsonb"),
        ),
        sa.Column(
            "engine_used",
            sa.String(length=32),
            nullable=False,
            server_default=sa.text("'glossary_engine'"),
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.text("now()"),
        ),
    )
    op.create_index("ix_translation_history_document_id", "translation_history", ["document_id"], unique=False)
    op.create_index("ix_translation_history_user_id", "translation_history", ["user_id"], unique=False)
    op.create_index("ix_translation_history_created_at", "translation_history", ["created_at"], unique=False)

    op.create_table(
        "approval_queue",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, nullable=False),
        sa.Column(
            "document_id",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("research_documents.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("action_type", sa.String(length=64), nullable=False),
        sa.Column("reason", sa.Text(), nullable=False),
        sa.Column("status", sa.String(length=32), nullable=False, server_default=sa.text("'pending'")),
        sa.Column(
            "reviewed_by",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("users.id", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column("review_note", sa.Text(), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.text("now()"),
        ),
        sa.Column("reviewed_at", sa.DateTime(timezone=True), nullable=True),
        sa.CheckConstraint(
            "action_type IN ('verify_uncertain_source', 'approve_translation', 'delete_verified_doc')",
            name="ck_approval_queue_action_type",
        ),
        sa.CheckConstraint(
            "status IN ('pending', 'approved', 'rejected')",
            name="ck_approval_queue_status",
        ),
    )
    op.create_index("ix_approval_queue_document_id", "approval_queue", ["document_id"], unique=False)
    op.create_index("ix_approval_queue_status", "approval_queue", ["status"], unique=False)


def downgrade() -> None:
    op.drop_table("approval_queue")
    op.drop_table("translation_history")
    op.drop_table("agent_activity_logs")
    op.drop_table("research_jobs")
    op.drop_table("document_chunks")
    op.drop_table("research_documents")
