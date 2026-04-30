from app.agent.harness import AgentHarness
from app.agent.runner import ReActRunner
from app.agent.state import AgentState
from app.agent.trace import TraceLogger
from app.providers.mock_provider import MockLLMActionDecider
from app.tools.registry import ToolRegistry


class InMemoryTraceLogger(TraceLogger):
    def __init__(self) -> None:
        self.saved_steps: list[tuple[int, str]] = []

    def save(
        self,
        job_id: str,
        step_index: int,
        action_name: str,
        action_input_summary: str,
        observation_summary: str,
    ) -> None:
        self.saved_steps.append((step_index, action_name))


def test_mock_llm_runner_reaches_waiting_candidate_confirmation() -> None:
    state = AgentState(
        job_id="job-123",
        user_query="toddler boys pants",
        target_market="US",
    )
    trace_logger = InMemoryTraceLogger()
    runner = ReActRunner(
        decider=MockLLMActionDecider(),
        tool_registry=ToolRegistry.for_research_agent(),
        harness=AgentHarness(max_steps=5),
        trace_logger=trace_logger,
    )

    class FakeJob:
        status = None

    runner.run(state=state, research_job=FakeJob())

    assert state.candidate_table_ready is True
    assert trace_logger.saved_steps == [
        (1, "build_search_queries"),
        (2, "search_public_web"),
        (3, "generate_candidate_table"),
    ]
