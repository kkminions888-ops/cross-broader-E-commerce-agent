from app.agent.actions import ToolObservation


def build_search_queries(action_input: dict[str, object]) -> ToolObservation:
    query = str(action_input.get("query", ""))
    target_market = str(action_input.get("target_market", "US"))
    queries = [
        f"{query} {target_market} amazon",
        f"{query} {target_market} walmart",
    ]
    return ToolObservation(
        summary="Built mock search queries for public web research.",
        payload={"queries": queries},
    )
