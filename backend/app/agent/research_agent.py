from dataclasses import dataclass

from sqlalchemy.orm import Session

from app.agent.harness import AgentHarness
from app.agent.runner import ReActRunner
from app.agent.state import AgentState
from app.agent.trace import TraceLogger
from app.core.config import Settings, get_settings
from app.models.enums import ResearchJobStatus
from app.models.product_snapshot import ProductSnapshot
from app.models.research_job import ResearchJob
from app.providers.demo_dataset import get_demo_candidates
from app.providers.mock_provider import MockLLMActionDecider, MockSearchProvider
from app.providers.qwen_provider import QwenActionDecider
from app.providers.serpapi_provider import SerpAPISearchProvider
from app.tools.registry import ToolRegistry


@dataclass(frozen=True)
class ResearchRuntime:
    decider: object
    search_provider: object


def build_research_runtime(settings: Settings) -> ResearchRuntime:
    if settings.llm_provider == "qwen" and settings.dashscope_api_key:
        decider = QwenActionDecider(
            api_key=settings.dashscope_api_key,
            model=settings.qwen_model,
        )
    else:
        decider = MockLLMActionDecider()

    if settings.search_provider == "serpapi" and settings.serpapi_api_key:
        search_provider = SerpAPISearchProvider(
            api_key=settings.serpapi_api_key,
            engine=settings.serpapi_engine,
        )
    else:
        search_provider = MockSearchProvider()

    return ResearchRuntime(decider=decider, search_provider=search_provider)


def run_mock_research_agent_for_job(session: Session, research_job: ResearchJob) -> None:
    research_job.status = ResearchJobStatus.RUNNING
    session.commit()
    session.refresh(research_job)

    state = AgentState(
        job_id=research_job.id,
        user_query=research_job.user_query,
        target_market=research_job.target_market,
    )
    runtime = build_research_runtime(get_settings())
    runner = ReActRunner(
        decider=runtime.decider,
        tool_registry=ToolRegistry.for_research_agent(search_provider=runtime.search_provider),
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
