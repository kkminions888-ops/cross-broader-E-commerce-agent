from sqlalchemy.orm import Session

from app.models.agent_trace_step import AgentTraceStep


class TraceLogger:
    def __init__(self, session: Session) -> None:
        self.session = session

    def save(
        self,
        job_id: str,
        step_index: int,
        action_name: str,
        action_input_summary: str,
        observation_summary: str,
    ) -> None:
        self.session.add(
            AgentTraceStep(
                job_id=job_id,
                agent_type="research",
                step_index=step_index,
                action_name=action_name,
                action_input_summary=action_input_summary,
                observation_summary=observation_summary,
                status="completed",
            )
        )
        self.session.commit()
