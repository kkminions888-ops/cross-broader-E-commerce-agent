"""create research job and trace tables

Revision ID: 20260430_01
Revises:
Create Date: 2026-04-30
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "20260430_01"
down_revision: str | None = None
branch_labels: Sequence[str] | None = None
depends_on: Sequence[str] | None = None


def upgrade() -> None:
    research_job_status = sa.Enum(
        "created",
        "running",
        "waiting_candidate_confirmation",
        "generating_report",
        "completed",
        "partial_failed",
        "failed",
        name="research_job_status",
    )
    research_job_error_type = sa.Enum(
        "search_failed",
        "extract_failed",
        "low_coverage",
        "llm_failed",
        "timeout",
        name="research_job_error_type",
    )

    op.create_table(
        "research_jobs",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("user_query", sa.Text(), nullable=False),
        sa.Column("target_market", sa.String(length=32), nullable=False),
        sa.Column("status", research_job_status, nullable=False),
        sa.Column("error_type", research_job_error_type, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )
    op.create_table(
        "agent_trace_steps",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("job_id", sa.String(length=36), sa.ForeignKey("research_jobs.id"), nullable=False),
        sa.Column("agent_type", sa.String(length=32), nullable=False),
        sa.Column("step_index", sa.Integer(), nullable=False),
        sa.Column("action_name", sa.String(length=128), nullable=False),
        sa.Column("action_input_summary", sa.Text(), nullable=True),
        sa.Column("observation_summary", sa.Text(), nullable=True),
        sa.Column("status", sa.String(length=32), nullable=False),
        sa.Column("error_message", sa.Text(), nullable=True),
        sa.Column("duration_ms", sa.Integer(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )
    op.create_index("ix_agent_trace_steps_job_id", "agent_trace_steps", ["job_id"])


def downgrade() -> None:
    research_job_status = sa.Enum(name="research_job_status")
    research_job_error_type = sa.Enum(name="research_job_error_type")

    op.drop_index("ix_agent_trace_steps_job_id", table_name="agent_trace_steps")
    op.drop_table("agent_trace_steps")
    op.drop_table("research_jobs")
    research_job_error_type.drop(op.get_bind(), checkfirst=True)
    research_job_status.drop(op.get_bind(), checkfirst=True)
