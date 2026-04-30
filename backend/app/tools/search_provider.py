from app.agent.actions import ToolObservation
from app.providers.mock_provider import MockSearchProvider


def build_search_public_web_tool(search_provider: MockSearchProvider):
    def search_public_web(action_input: dict[str, object]) -> ToolObservation:
        queries = [str(item) for item in action_input.get("queries", [])]
        results = search_provider.search(queries)
        provider_name = search_provider.__class__.__name__
        return ToolObservation(
            summary=f"Collected public search results for candidate discovery via {provider_name}.",
            payload={"results": results, "provider": provider_name},
        )

    return search_public_web
