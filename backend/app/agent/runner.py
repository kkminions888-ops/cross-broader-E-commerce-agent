from app.agent.harness import AgentHarness
from app.agent.state import AgentState
from app.agent.trace import TraceLogger
from app.models.enums import ResearchJobStatus
from app.models.research_job import ResearchJob
from app.providers.mock_provider import MockLLMActionDecider
from app.tools.registry import ToolRegistry


class ReActRunner:
    def __init__(
        self,
        decider: MockLLMActionDecider,
        tool_registry: ToolRegistry,
        harness: AgentHarness,
        trace_logger: TraceLogger,
    ) -> None:
        self.decider = decider
        self.tool_registry = tool_registry
        self.harness = harness
        self.trace_logger = trace_logger

    def run(self, state: AgentState, research_job: ResearchJob) -> AgentState:
        available_tools = self.tool_registry.available_tool_names()
        while True:
            action = self.decider.decide(state=state, available_tools=available_tools)
            self.harness.validate_action(action=action, available_tools=available_tools)
            if action.stop:
                break

            observation = self.tool_registry.execute(action)
            if action.action == "build_search_queries":
                state.search_queries = [str(item) for item in observation.payload.get("queries", [])]
            elif action.action == "search_public_web":
                results = observation.payload.get("results", [])
                state.search_results = results if isinstance(results, list) else []
            elif action.action == "generate_candidate_table":
                state.candidate_table_ready = bool(observation.payload.get("ready_for_confirmation"))

            state.add_step(action_name=action.action, observation_summary=observation.summary)
            self.trace_logger.save(
                job_id=state.job_id,
                step_index=state.step_count,
                action_name=action.action,
                action_input_summary=str(action.action_input),
                observation_summary=observation.summary,
            )

            if self.harness.should_stop(state):
                break

        if state.candidate_table_ready:
            research_job.status = ResearchJobStatus.WAITING_CANDIDATE_CONFIRMATION
        return state
