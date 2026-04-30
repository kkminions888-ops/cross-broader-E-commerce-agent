from sqlalchemy.orm import Session

from app.agent.harness import AgentHarness
from app.agent.runner import ReActRunner
from app.agent.state import AgentState
from app.agent.trace import TraceLogger
from app.models.enums import ResearchJobStatus
from app.models.product_snapshot import ProductSnapshot
from app.models.research_job import ResearchJob
from app.providers.demo_dataset import get_demo_candidates
from app.providers.mock_provider import MockLLMActionDecider
from app.tools.registry import ToolRegistry


def run_mock_research_agent_for_job(session: Session, research_job: ResearchJob) -> None:
    research_job.status = ResearchJobStatus.RUNNING
    session.commit()
    session.refresh(research_job)

    state = AgentState(
        job_id=research_job.id,
        user_query=research_job.user_query,
        target_market=research_job.target_market,
    )
    runner = ReActRunner(
        decider=MockLLMActionDecider(),
        tool_registry=ToolRegistry.for_research_agent(),
        harness=AgentHarness(max_steps=5),
        trace_logger=TraceLogger(session),
    )
    runner.run(state=state, research_job=research_job)
    _save_demo_candidates(session=session, research_job=research_job)
    session.commit()


def _save_demo_candidates(session: Session, research_job: ResearchJob) -> None:
    session.query(ProductSnapshot).filter(ProductSnapshot.research_job_id == research_job.id).delete()
    for candidate in get_demo_candidates(research_job.user_query):
        session.add(
            ProductSnapshot(
                research_job_id=research_job.id,
                platform=candidate.platform,
                url=candidate.url,
                title=candidate.title,
                price=candidate.price,
                currency=candidate.currency,
                rating=candidate.rating,
                review_count=candidate.review_count,
                image_url=candidate.image_url,
                description=candidate.description,
                extraction_confidence=candidate.extraction_confidence,
                included=candidate.included,
                manual_tags="seasonal,phase4-demo",
            )
        )
