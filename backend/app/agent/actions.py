from pydantic import BaseModel, Field


class AgentAction(BaseModel):
    reason_summary: str
    action: str
    action_input: dict[str, object] = Field(default_factory=dict)
    stop: bool = False


class ToolObservation(BaseModel):
    summary: str
    payload: dict[str, object] = Field(default_factory=dict)
