from pydantic import BaseModel, ConfigDict

from app.schemas.agent import AgentTraceStepRead


class ResearchJobCreate(BaseModel):
    user_query: str
    target_market: str


class ResearchJobCreated(BaseModel):
    job_id: str
    status: str


class ResearchJobStatusRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    job_id: str
    status: str
    trace_steps: list[AgentTraceStepRead]
