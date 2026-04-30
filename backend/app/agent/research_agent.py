from sqlalchemy.orm import Session

from app.agent.harness import AgentHarness
from app.agent.runner import ReActRunner
from app.agent.state import AgentState
from app.agent.trace import TraceLogger
from app.models.enums import ResearchJobStatus
from app.models.research_job import ResearchJob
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
    session.commit()
