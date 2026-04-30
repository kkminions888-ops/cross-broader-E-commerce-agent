import json
from collections.abc import Callable
from threading import Thread

from sqlalchemy.orm import Session, joinedload

from app.agent.report_agent import build_mock_report_for_candidates
from app.agent.research_agent import run_mock_research_agent_for_job
from app.db.session import SessionLocal
from app.models.agent_trace_step import AgentTraceStep
from app.models.enums import ResearchJobStatus
from app.models.product_snapshot import ProductSnapshot
from app.models.research_job import ResearchJob
from app.models.research_report import ResearchReport
from app.schemas.agent import AgentTraceStepRead
from app.schemas.product import CandidateBatchUpdate, CandidateListRead, CandidateProductRead
from app.schemas.report import ReportHeroProductRead, ResearchReportRead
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

    def get_candidates(self, job_id: str) -> CandidateListRead | None:
        research_job = self.session.query(ResearchJob).filter(ResearchJob.id == job_id).one_or_none()
        if research_job is None:
            return None

        candidates = (
            self.session.query(ProductSnapshot)
            .filter(ProductSnapshot.research_job_id == job_id)
            .order_by(ProductSnapshot.created_at.asc())
            .all()
        )
        return CandidateListRead(
            job_id=job_id,
            candidates=[
                CandidateProductRead(
                    id=item.id,
                    platform=item.platform,
                    url=item.url,
                    title=item.title,
                    price=item.price,
                    currency=item.currency,
                    rating=item.rating,
                    review_count=item.review_count,
                    image_url=item.image_url,
                    description=item.description,
                    included=item.included,
                    user_note=item.user_note,
                    manual_tags=self._parse_tags(item.manual_tags),
                )
                for item in candidates
            ],
        )

    def update_candidates(self, job_id: str, payload: CandidateBatchUpdate) -> CandidateListRead | None:
        research_job = self.session.query(ResearchJob).filter(ResearchJob.id == job_id).one_or_none()
        if research_job is None:
            return None

        for update in payload.updates:
            candidate = (
                self.session.query(ProductSnapshot)
                .filter(
                    ProductSnapshot.research_job_id == job_id,
                    ProductSnapshot.id == update.id,
                )
                .one()
            )
            if update.included is not None:
                candidate.included = update.included
            if update.user_note is not None:
                candidate.user_note = update.user_note
            if update.manual_tags is not None:
                candidate.manual_tags = ",".join(update.manual_tags)

        self.session.commit()
        return self.get_candidates(job_id)

    def run_mock_research_agent(self, job_id: str) -> None:
        research_job = (
            self.session.query(ResearchJob)
            .options(joinedload(ResearchJob.trace_steps))
            .filter(ResearchJob.id == job_id)
            .one()
        )
        run_mock_research_agent_for_job(session=self.session, research_job=research_job)

    def generate_report(self, job_id: str) -> ResearchReportRead | None:
        research_job = self.session.query(ResearchJob).filter(ResearchJob.id == job_id).one_or_none()
        if research_job is None:
            return None

        included_candidates = (
            self.session.query(ProductSnapshot)
            .filter(
                ProductSnapshot.research_job_id == job_id,
                ProductSnapshot.included.is_(True),
            )
            .order_by(ProductSnapshot.created_at.asc())
            .all()
        )
        if not included_candidates:
            raise ValueError("At least one included candidate is required before generating a report.")

        research_job.status = ResearchJobStatus.GENERATING_REPORT
        self.session.commit()

        draft = build_mock_report_for_candidates(research_job.user_query, included_candidates)
        existing_report = (
            self.session.query(ResearchReport)
            .filter(ResearchReport.research_job_id == job_id)
            .one_or_none()
        )
        if existing_report is None:
            report = ResearchReport(
                research_job_id=job_id,
                query=research_job.user_query,
                report_status=draft.report_status,
                confirmed_candidate_count=draft.confirmed_candidate_count,
                summary_points_json=json.dumps(draft.summary_points),
                risk_flags_json=json.dumps(draft.risk_flags),
                owner_signals_json=json.dumps(draft.owner_signals),
                hero_products_json=json.dumps([hero.__dict__ for hero in draft.hero_products]),
            )
            self.session.add(report)
        else:
            report = existing_report
            report.query = research_job.user_query
            report.report_status = draft.report_status
            report.confirmed_candidate_count = draft.confirmed_candidate_count
            report.summary_points_json = json.dumps(draft.summary_points)
            report.risk_flags_json = json.dumps(draft.risk_flags)
            report.owner_signals_json = json.dumps(draft.owner_signals)
            report.hero_products_json = json.dumps([hero.__dict__ for hero in draft.hero_products])

        research_job.status = ResearchJobStatus.COMPLETED
        trace_count = (
            self.session.query(AgentTraceStep)
            .filter(AgentTraceStep.job_id == job_id)
            .count()
        )
        self.session.add(
            AgentTraceStep(
                job_id=job_id,
                agent_type="report",
                step_index=trace_count,
                action_name="generate_report",
                action_input_summary=f"included_candidates={draft.confirmed_candidate_count}",
                observation_summary="Report draft generated from confirmed candidates and saved.",
                status="completed",
            )
        )
        self.session.commit()
        self.session.refresh(report)
        return self._build_report_read(report)

    def get_report(self, job_id: str) -> ResearchReportRead | None:
        research_job = self.session.query(ResearchJob).filter(ResearchJob.id == job_id).one_or_none()
        if research_job is None:
            return None

        report = self.session.query(ResearchReport).filter(ResearchReport.research_job_id == job_id).one_or_none()
        if report is None:
            return None
        return self._build_report_read(report)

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

    @staticmethod
    def _parse_tags(raw_tags: str | None) -> list[str]:
        if not raw_tags:
            return []
        return [tag for tag in raw_tags.split(",") if tag]

    @staticmethod
    def _build_report_read(report: ResearchReport) -> ResearchReportRead:
        return ResearchReportRead(
            job_id=report.research_job_id,
            query=report.query,
            report_status=report.report_status,
            confirmed_candidate_count=report.confirmed_candidate_count,
            summary_points=json.loads(report.summary_points_json),
            risk_flags=json.loads(report.risk_flags_json),
            owner_signals=json.loads(report.owner_signals_json),
            hero_products=[
                ReportHeroProductRead(**item)
                for item in json.loads(report.hero_products_json)
            ],
        )
