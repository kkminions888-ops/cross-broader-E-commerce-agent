from app.agent.actions import ToolObservation


def generate_candidate_table(action_input: dict[str, object]) -> ToolObservation:
    results = action_input.get("results", [])
    candidate_count = len(results) if isinstance(results, list) else 0
    return ToolObservation(
        summary="Generated mock candidate table and marked it ready for human confirmation.",
        payload={"candidate_count": candidate_count, "ready_for_confirmation": True},
    )
