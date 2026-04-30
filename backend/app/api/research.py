from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db_session
from app.schemas.research import ResearchJobCreate, ResearchJobCreated, ResearchJobStatusRead
from app.services.research_service import ResearchService

router = APIRouter(prefix="/research", tags=["research"])


@router.post("/start", response_model=ResearchJobCreated, status_code=status.HTTP_201_CREATED)
def start_research_job(
    payload: ResearchJobCreate,
    session: Session = Depends(get_db_session),
) -> ResearchJobCreated:
    service = ResearchService(session)
    return service.create_research_job(payload)


@router.get("/{job_id}/status", response_model=ResearchJobStatusRead)
def get_research_job_status(
    job_id: str,
    session: Session = Depends(get_db_session),
) -> ResearchJobStatusRead:
    service = ResearchService(session)
    job_status = service.get_research_job_status(job_id)
    if job_status is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Research job not found.")
    return job_status
