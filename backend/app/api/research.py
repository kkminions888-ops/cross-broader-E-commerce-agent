from collections.abc import Generator

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db_session
from app.schemas.product import CandidateBatchUpdate, CandidateListRead
from app.schemas.report import ResearchReportRead
from app.schemas.research import ResearchJobCreate, ResearchJobCreated, ResearchJobStatusRead
from app.services.research_service import ResearchService

router = APIRouter(prefix="/research", tags=["research"])


def get_research_service(
    session: Session = Depends(get_db_session),
) -> Generator[ResearchService, None, None]:
    yield ResearchService(session)


@router.post("/start", response_model=ResearchJobCreated, status_code=status.HTTP_201_CREATED)
def start_research_job(
    payload: ResearchJobCreate,
    service: ResearchService = Depends(get_research_service),
) -> ResearchJobCreated:
    return service.create_research_job(payload)


@router.get("/{job_id}/status", response_model=ResearchJobStatusRead)
def get_research_job_status(
    job_id: str,
    service: ResearchService = Depends(get_research_service),
) -> ResearchJobStatusRead:
    job_status = service.get_research_job_status(job_id)
    if job_status is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Research job not found.")
    return job_status


@router.get("/{job_id}/candidates", response_model=CandidateListRead)
def get_candidates(
    job_id: str,
    service: ResearchService = Depends(get_research_service),
) -> CandidateListRead:
    candidates = service.get_candidates(job_id)
    if candidates is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Research job not found.")
    return candidates


@router.patch("/{job_id}/candidates", response_model=CandidateListRead)
def update_candidates(
    job_id: str,
    payload: CandidateBatchUpdate,
    service: ResearchService = Depends(get_research_service),
) -> CandidateListRead:
    candidates = service.update_candidates(job_id, payload)
    if candidates is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Research job not found.")
    return candidates


@router.post("/{job_id}/report", response_model=ResearchReportRead, status_code=status.HTTP_201_CREATED)
def generate_report(
    job_id: str,
    service: ResearchService = Depends(get_research_service),
) -> ResearchReportRead:
    try:
        report = service.generate_report(job_id)
    except ValueError as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error)) from error

    if report is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Research job not found.")
    return report


@router.get("/{job_id}/report", response_model=ResearchReportRead)
def get_report(
    job_id: str,
    service: ResearchService = Depends(get_research_service),
) -> ResearchReportRead:
    report = service.get_report(job_id)
    if report is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Research report not found.")
    return report
