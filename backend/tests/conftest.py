from collections.abc import Generator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.db.base import Base
from app.db.session import get_db_session
from app.api.research import get_research_service
from app.main import app
from app.services.research_service import ResearchService


@pytest.fixture
def db_session(tmp_path: Path) -> Generator[Session, None, None]:
    database_path = tmp_path / "test_phase_02.db"
    engine = create_engine(f"sqlite:///{database_path}", future=True)
    TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)
    Base.metadata.create_all(bind=engine)
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(bind=engine)
        engine.dispose()


@pytest.fixture
def client(db_session: Session) -> Generator[TestClient, None, None]:
    def override_get_db_session() -> Generator[Session, None, None]:
        yield db_session

    def override_get_research_service() -> Generator[ResearchService, None, None]:
        service = ResearchService(
            db_session,
            async_dispatcher=lambda job_id: ResearchService(
                db_session,
                async_dispatcher=lambda _: None,
            ).run_mock_research_agent(job_id),
        )
        yield service

    app.dependency_overrides[get_db_session] = override_get_db_session
    app.dependency_overrides[get_research_service] = override_get_research_service
    try:
        yield TestClient(app)
    finally:
        app.dependency_overrides.clear()
