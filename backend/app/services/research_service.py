from collections.abc import Callable
from threading import Thread

from sqlalchemy.orm import Session, joinedload

from app.agent.research_agent import run_mock_research_agent_for_job
from app.db.session import SessionLocal
from app.models.agent_trace_step import AgentTraceStep
from app.models.enums import ResearchJobStatus
from app.models.research_job import ResearchJob
from app.schemas.agent import AgentTraceStepRead
from app.schemas.research import ResearchJobCreate, ResearchJobCreated, ResearchJobStatusRead


class ResearchService:
    def __init__(
        self,
        session: Session,
        async_dispatcher: Callable[[str], None] | None = None,
    ) -> None:
        self.session = session
        self.async_dispatcher = async_dispatcher or self._dispatch_research_job

    def create_research_job(self, payload: ResearchJobCreate) -> ResearchJobCreated:
        research_job = ResearchJob(
            user_query=payload.user_query,
            target_market=payload.target_market,
            status=ResearchJobStatus.CREATED,
        )
        trace_step = AgentTraceStep(
            research_job=research_job,
            agent_type="system",
            step_index=0,
            action_name="job_created",
            action_input_summary=f"query={payload.user_query}; market={payload.target_market}",
            observation_summary="Research job created and queued for future processing.",
            status="completed",
        )
        self.session.add(research_job)
        self.session.add(trace_step)
        self.session.commit()
        self.session.refresh(research_job)
        created_response = ResearchJobCreated(job_id=research_job.id, status=research_job.status.value)
        self.async_dispatcher(research_job.id)
        return created_response

    def get_research_job_status(self, job_id: str) -> ResearchJobStatusRead | None:
        research_job = (
            self.session.query(ResearchJob)
            .options(joinedload(ResearchJob.trace_steps))
            .filter(ResearchJob.id == job_id)
            .one_or_none()
        )
        if research_job is None:
            return None

        trace_steps = [
            AgentTraceStepRead(
                step_index=step.step_index,
                action_name=step.action_name,
                status=step.status,
                observation_summary=step.observation_summary,
            )
            for step in research_job.trace_steps
        ]
        return ResearchJobStatusRead(
            job_id=research_job.id,
            status=research_job.status.value,
            trace_steps=trace_steps,
        )

    def run_mock_research_agent(self, job_id: str) -> None:
        research_job = (
            self.session.query(ResearchJob)
            .options(joinedload(ResearchJob.trace_steps))
            .filter(ResearchJob.id == job_id)
            .one()
        )
        run_mock_research_agent_for_job(session=self.session, research_job=research_job)

    def _dispatch_research_job(self, job_id: str) -> None:
        thread = Thread(target=self._run_job_in_background, args=(job_id,), daemon=True)
        thread.start()

    @staticmethod
    def _run_job_in_background(job_id: str) -> None:
        background_session = SessionLocal()
        try:
            ResearchService(background_session, async_dispatcher=lambda _: None).run_mock_research_agent(job_id)
        finally:
            background_session.close()
