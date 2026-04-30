"""create research reports table

Revision ID: 20260430_03
Revises: 20260430_02
Create Date: 2026-04-30
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20260430_03"
down_revision: str | None = "20260430_02"
branch_labels: Sequence[str] | None = None
depends_on: Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "research_reports",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("research_job_id", sa.String(length=36), sa.ForeignKey("research_jobs.id"), nullable=False),
        sa.Column("query", sa.Text(), nullable=False),
        sa.Column("report_status", sa.String(length=32), nullable=False),
        sa.Column("confirmed_candidate_count", sa.Integer(), nullable=False),
        sa.Column("summary_points_json", sa.Text(), nullable=False),
        sa.Column("risk_flags_json", sa.Text(), nullable=False),
        sa.Column("owner_signals_json", sa.Text(), nullable=False),
        sa.Column("hero_products_json", sa.Text(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )
    op.create_index("ix_research_reports_research_job_id", "research_reports", ["research_job_id"], unique=True)


def downgrade() -> None:
    op.drop_index("ix_research_reports_research_job_id", table_name="research_reports")
    op.drop_table("research_reports")
