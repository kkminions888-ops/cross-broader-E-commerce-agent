from app.agent.actions import ToolObservation


def search_public_web(action_input: dict[str, object]) -> ToolObservation:
    queries = [str(item) for item in action_input.get("queries", [])]
    results = [
        {
            "title": f"Mock result for {query}",
            "url": f"https://example.com/{index}",
            "snippet": f"Snippet for {query}",
        }
        for index, query in enumerate(queries, start=1)
    ]
    return ToolObservation(
        summary="Collected mock public search results for candidate discovery.",
        payload={"results": results},
    )
