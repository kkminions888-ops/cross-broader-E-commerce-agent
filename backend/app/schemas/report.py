from pydantic import BaseModel


class ReportHeroProductRead(BaseModel):
    id: str
    title: str
    platform: str
    price: float | None
    currency: str | None
    note: str | None


class ResearchReportRead(BaseModel):
    job_id: str
    query: str
    report_status: str
    confirmed_candidate_count: int
    summary_points: list[str]
    risk_flags: list[str]
    owner_signals: list[str]
    hero_products: list[ReportHeroProductRead]
