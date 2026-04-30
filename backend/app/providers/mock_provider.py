from app.agent.actions import AgentAction
from app.agent.state import AgentState


class MockLLMActionDecider:
    def decide(self, state: AgentState, available_tools: list[str]) -> AgentAction:
        if state.step_count == 0:
            return AgentAction(
                reason_summary="Need to expand the user query into public web search terms.",
                action="build_search_queries",
                action_input={
                    "query": state.user_query,
                    "target_market": state.target_market,
                },
            )
        if state.step_count == 1:
            return AgentAction(
                reason_summary="Need to search public web results for candidate products.",
                action="search_public_web",
                action_input={"queries": state.search_queries},
            )
        if state.step_count == 2:
            return AgentAction(
                reason_summary="Need to turn search results into a candidate table for review.",
                action="generate_candidate_table",
                action_input={"results": state.search_results},
            )
        return AgentAction(
            reason_summary="Candidate table is ready, so the research phase can stop.",
            action="finish",
            stop=True,
        )
