import json
from urllib import error, request

from app.agent.actions import AgentAction
from app.agent.state import AgentState


class QwenActionDecider:
    def __init__(self, api_key: str, model: str) -> None:
        self.api_key = api_key
        self.model = model

    def decide(self, state: AgentState, available_tools: list[str]) -> AgentAction:
        prompt = self._build_prompt(state, available_tools)
        payload = json.dumps(
            {
                "model": self.model,
                "input": {
                    "messages": [
                        {
                            "role": "system",
                            "content": [
                                {
                                    "text": (
                                        "You are a research agent action decider. "
                                        "Return strict JSON with keys: reason_summary, action, action_input, stop."
                                    )
                                }
                            ],
                        },
                        {"role": "user", "content": [{"text": prompt}]},
                    ]
                },
                "parameters": {"result_format": "message"},
            }
        ).encode("utf-8")
        http_request = request.Request(
            url="https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation",
            data=payload,
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with request.urlopen(http_request, timeout=30) as response:
                response_body = response.read().decode("utf-8")
        except error.URLError as exc:
            raise RuntimeError(f"Qwen provider request failed: {exc}") from exc

        return self._parse_response(response_body, available_tools)

    @staticmethod
    def _build_prompt(state: AgentState, available_tools: list[str]) -> str:
        return (
            f"user_query={state.user_query}\n"
            f"target_market={state.target_market}\n"
            f"step_count={state.step_count}\n"
            f"search_queries={state.search_queries}\n"
            f"search_results_count={len(state.search_results)}\n"
            f"available_tools={available_tools}\n"
            "Choose the next tool action for a product research workflow. "
            "Use build_search_queries first, then search_public_web, then generate_candidate_table, then finish."
        )

    @staticmethod
    def _parse_response(response_body: str, available_tools: list[str]) -> AgentAction:
        raw_payload = json.loads(response_body)
        content = (
            raw_payload.get("output", {})
            .get("choices", [{}])[0]
            .get("message", {})
            .get("content", "")
        )
        if not content:
            raise RuntimeError("Qwen provider returned an empty action response.")

        action_payload = json.loads(content)
        agent_action = AgentAction(**action_payload)
        if not agent_action.stop and agent_action.action not in available_tools:
            raise RuntimeError(f"Qwen provider selected unsupported action: {agent_action.action}")
        return agent_action
