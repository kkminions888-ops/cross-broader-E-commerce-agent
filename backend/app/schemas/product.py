from pydantic import BaseModel


class CandidateProductRead(BaseModel):
    id: str
    platform: str
    url: str
    title: str
    price: float | None
    currency: str | None
    rating: float | None
    review_count: int | None
    image_url: str | None
    description: str | None
    included: bool
    user_note: str | None
    manual_tags: list[str]


class CandidateListRead(BaseModel):
    job_id: str
    candidates: list[CandidateProductRead]


class CandidateUpdate(BaseModel):
    id: str
    included: bool | None = None
    user_note: str | None = None
    manual_tags: list[str] | None = None


class CandidateBatchUpdate(BaseModel):
    updates: list[CandidateUpdate]
