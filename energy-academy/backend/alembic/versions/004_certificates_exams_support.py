"""Add final_exam_data on courses, exam_attempts, certificates, and support_tickets tables.

Revision ID: 004_certificates_exams_support
Revises: 003_username_admin_analytics
Create Date: 2026-12-28
"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = "004_certificates_exams_support"
down_revision = "003_username_admin_analytics"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        "courses",
        sa.Column(
            "final_exam_data",
            postgresql.JSONB(astext_type=sa.Text()),
            nullable=False,
            server_default=sa.text("'[]'::jsonb"),
        ),
    )

    op.create_table(
        "exam_attempts",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column(
            "user_id",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("users.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column(
            "course_id",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("courses.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("score_pct", sa.Float(), nullable=False),
        sa.Column("correct_count", sa.Integer(), nullable=False),
        sa.Column("total_questions", sa.Integer(), nullable=False),
        sa.Column("passed", sa.Boolean(), nullable=False, server_default=sa.text("false")),
        sa.Column("is_distinction", sa.Boolean(), nullable=False, server_default=sa.text("false")),
        sa.Column(
            "weak_topics",
            postgresql.JSONB(astext_type=sa.Text()),
            nullable=False,
            server_default=sa.text("'[]'::jsonb"),
        ),
        sa.Column(
            "attempted_at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.func.now(),
        ),
        sa.Column("next_retake_at", sa.DateTime(timezone=True), nullable=True),
    )
    op.create_index("ix_exam_attempts_user_id", "exam_attempts", ["user_id"])
    op.create_index("ix_exam_attempts_course_id", "exam_attempts", ["course_id"])
    op.create_index("ix_exam_attempts_attempted_at", "exam_attempts", ["attempted_at"])

    op.create_table(
        "certificates",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("serial_number", sa.String(length=40), nullable=False, unique=True),
        sa.Column(
            "user_id",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("users.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column(
            "course_id",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("courses.id", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column("module_type", sa.String(length=30), nullable=False),
        sa.Column("recipient_name", sa.String(length=150), nullable=False),
        sa.Column("course_title_uz", sa.String(length=200), nullable=False),
        sa.Column("score_pct", sa.Float(), nullable=False),
        sa.Column("is_distinction", sa.Boolean(), nullable=False, server_default=sa.text("false")),
        sa.Column("is_master", sa.Boolean(), nullable=False, server_default=sa.text("false")),
        sa.Column(
            "status",
            sa.String(length=20),
            nullable=False,
            server_default=sa.text("'valid'"),
        ),
        sa.Column("revoked_reason", sa.Text(), nullable=True),
        sa.Column(
            "issued_at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.func.now(),
        ),
        sa.Column("revoked_at", sa.DateTime(timezone=True), nullable=True),
        sa.CheckConstraint(
            "module_type IN ('thermal', 'solar', 'electrical', 'audit', 'master')",
            name="ck_certificates_module_type",
        ),
        sa.CheckConstraint("status IN ('valid', 'revoked')", name="ck_certificates_status"),
        sa.UniqueConstraint("user_id", "module_type", name="uq_certificates_user_module"),
    )
    op.create_index("ix_certificates_serial_number", "certificates", ["serial_number"], unique=True)
    op.create_index("ix_certificates_user_id", "certificates", ["user_id"])
    op.create_index("ix_certificates_module_type", "certificates", ["module_type"])
    op.create_index("ix_certificates_issued_at", "certificates", ["issued_at"])

    op.create_table(
        "support_tickets",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column(
            "user_id",
            postgresql.UUID(as_uuid=True),
            sa.ForeignKey("users.id", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column("username", sa.String(length=64), nullable=True),
        sa.Column("contact_info", sa.String(length=120), nullable=True),
        sa.Column(
            "category",
            sa.String(length=30),
            nullable=False,
            server_default=sa.text("'other'"),
        ),
        sa.Column("message", sa.Text(), nullable=False),
        sa.Column(
            "status",
            sa.String(length=20),
            nullable=False,
            server_default=sa.text("'open'"),
        ),
        sa.Column("admin_note", sa.Text(), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.func.now(),
        ),
        sa.Column("resolved_at", sa.DateTime(timezone=True), nullable=True),
        sa.CheckConstraint(
            "category IN ('password_reset', 'name_fix', 'bug', 'other')",
            name="ck_support_tickets_category",
        ),
        sa.CheckConstraint("status IN ('open', 'resolved')", name="ck_support_tickets_status"),
    )
    op.create_index("ix_support_tickets_user_id", "support_tickets", ["user_id"])
    op.create_index("ix_support_tickets_created_at", "support_tickets", ["created_at"])


def downgrade() -> None:
    op.drop_table("support_tickets")
    op.drop_table("certificates")
    op.drop_table("exam_attempts")
    op.drop_column("courses", "final_exam_data")
