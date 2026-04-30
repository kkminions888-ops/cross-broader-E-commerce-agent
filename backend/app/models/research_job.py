from datetime import datetime
from uuid import uuid4

from sqlalchemy import DateTime, Enum, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.enums import ResearchJobErrorType, ResearchJobStatus


class ResearchJob(Base):
    __tablename__ = "research_jobs"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    user_query: Mapped[str] = mapped_column(Text, nullable=False)
    target_market: Mapped[str] = mapped_column(String(32), nullable=False)
    status: Mapped[ResearchJobStatus] = mapped_column(
        Enum(
            ResearchJobStatus,
            name="research_job_status",
            values_callable=lambda enum_cls: [item.value for item in enum_cls],
        ),
        nullable=False,
        default=ResearchJobStatus.CREATED,
    )
    error_type: Mapped[ResearchJobErrorType | None] = mapped_column(
        Enum(
            ResearchJobErrorType,
            name="research_job_error_type",
            values_callable=lambda enum_cls: [item.value for item in enum_cls],
        ),
        nullable=True,
    )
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

    trace_steps = relationship(
        "AgentTraceStep",
        back_populates="research_job",
        cascade="all, delete-orphan",
        order_by="AgentTraceStep.step_index",
    )
