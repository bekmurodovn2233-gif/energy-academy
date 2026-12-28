"""Add username login and Founder activity tracking columns to users table.

Revision ID: 003_username_admin_analytics
Revises: 002_research_tables
Create Date: 2026-12-28
"""

from alembic import op
import sqlalchemy as sa

revision = "003_username_admin_analytics"
down_revision = "002_research_tables"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("users", sa.Column("username", sa.String(length=64), nullable=True))
    op.add_column("users", sa.Column("last_login_at", sa.DateTime(timezone=True), nullable=True))
    op.add_column("users", sa.Column("last_seen_at", sa.DateTime(timezone=True), nullable=True))
    op.add_column(
        "users",
        sa.Column("login_count", sa.Integer(), nullable=False, server_default=sa.text("0")),
    )

    # Backfill username for any pre-existing rows from email prefix + short id suffix
    op.execute(
        """
        UPDATE users
        SET username = LOWER(REGEXP_REPLACE(SPLIT_PART(COALESCE(email, id::text), '@', 1), '[^a-zA-Z0-9_.-]', '', 'g'))
            || '_' || SUBSTRING(id::text, 1, 6)
        WHERE username IS NULL
        """
    )

    op.alter_column("users", "username", nullable=False)
    op.alter_column("users", "email", existing_type=sa.String(length=255), nullable=True)
    op.create_index("ix_users_username", "users", ["username"], unique=True)
    op.create_index("ix_users_last_seen_at", "users", ["last_seen_at"], unique=False)


def downgrade() -> None:
    op.drop_index("ix_users_last_seen_at", table_name="users")
    op.drop_index("ix_users_username", table_name="users")
    op.drop_column("users", "login_count")
    op.drop_column("users", "last_seen_at")
    op.drop_column("users", "last_login_at")
    op.drop_column("users", "username")
