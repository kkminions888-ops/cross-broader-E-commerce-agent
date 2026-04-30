from enum import Enum


class ResearchJobStatus(str, Enum):
    CREATED = "created"
    RUNNING = "running"
    WAITING_CANDIDATE_CONFIRMATION = "waiting_candidate_confirmation"
    GENERATING_REPORT = "generating_report"
    COMPLETED = "completed"
    PARTIAL_FAILED = "partial_failed"
    FAILED = "failed"


class ResearchJobErrorType(str, Enum):
    SEARCH_FAILED = "search_failed"
    EXTRACT_FAILED = "extract_failed"
    LOW_COVERAGE = "low_coverage"
    LLM_FAILED = "llm_failed"
    TIMEOUT = "timeout"
