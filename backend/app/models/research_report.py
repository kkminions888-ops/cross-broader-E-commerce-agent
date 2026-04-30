from datetime import datetime
from uuid import uuid4

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class ResearchReport(Base):
    __tablename__ = "research_reports"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    research_job_id: Mapped[str] = mapped_column(
        ForeignKey("research_jobs.id"),
        nullable=False,
        unique=True,
        index=True,
    )
    query: Mapped[str] = mapped_column(Text, nullable=False)
    report_status: Mapped[str] = mapped_column(String(32), nullable=False, default="completed")
    confirmed_candidate_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    summary_points_json: Mapped[str] = mapped_column(Text, nullable=False)
    risk_flags_json: Mapped[str] = mapped_column(Text, nullable=False)
    owner_signals_json: Mapped[str] = mapped_column(Text, nullable=False)
    hero_products_json: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )
