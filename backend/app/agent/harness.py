from app.agent.actions import AgentAction
from app.agent.state import AgentState


class AgentHarness:
    def __init__(self, max_steps: int = 5) -> None:
        self.max_steps = max_steps

    def validate_action(self, action: AgentAction, available_tools: list[str]) -> None:
        if action.stop:
            return
        if action.action not in available_tools:
            raise ValueError(f"Action '{action.action}' is not allowed for this agent.")

    def should_stop(self, state: AgentState) -> bool:
        return state.step_count >= self.max_steps or state.candidate_table_ready
