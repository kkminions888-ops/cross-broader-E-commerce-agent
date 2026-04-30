from pydantic import BaseModel


class AgentTraceStepRead(BaseModel):
    step_index: int
    action_name: str
    status: str
    observation_summary: str | None
