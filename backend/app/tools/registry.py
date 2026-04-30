from app.agent.actions import AgentAction, ToolObservation
from app.providers.mock_provider import MockSearchProvider
from app.tools.page_extractor import generate_candidate_table
from app.tools.query_builder import build_search_queries
from app.tools.search_provider import build_search_public_web_tool


class ToolRegistry:
    def __init__(self, tools: dict[str, callable]) -> None:
        self._tools = tools

    @classmethod
    def for_research_agent(cls, search_provider: MockSearchProvider | None = None) -> "ToolRegistry":
        resolved_search_provider = search_provider or MockSearchProvider()
        return cls(
            {
                "build_search_queries": build_search_queries,
                "search_public_web": build_search_public_web_tool(resolved_search_provider),
                "generate_candidate_table": generate_candidate_table,
            }
        )

    def available_tool_names(self) -> list[str]:
        return list(self._tools.keys())

    def execute(self, action: AgentAction) -> ToolObservation:
        tool = self._tools[action.action]
        return tool(action.action_input)
