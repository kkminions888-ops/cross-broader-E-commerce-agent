from dataclasses import dataclass, field


@dataclass
class TraceEntry:
    step_index: int
    action_name: str
    observation_summary: str


@dataclass
class AgentState:
    job_id: str
    user_query: str
    target_market: str
    step_count: int = 0
    search_queries: list[str] = field(default_factory=list)
    search_results: list[dict[str, str]] = field(default_factory=list)
    candidate_table_ready: bool = False
    trace_entries: list[TraceEntry] = field(default_factory=list)

    def add_step(self, action_name: str, observation_summary: str) -> None:
        self.trace_entries.append(
            TraceEntry(
                step_index=self.step_count + 1,
                action_name=action_name,
                observation_summary=observation_summary,
            )
        )
        self.step_count += 1
