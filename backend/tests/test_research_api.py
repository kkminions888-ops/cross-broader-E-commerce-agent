import time

from fastapi.testclient import TestClient


def test_start_research_job_returns_created_job(client: TestClient) -> None:
    response = client.post(
        "/research/start",
        json={
            "user_query": "toddler boys pants",
            "target_market": "US",
        },
    )

    assert response.status_code == 201
    payload = response.json()
    assert isinstance(payload["job_id"], str)
    assert payload["status"] == "created"


def test_get_research_job_status_returns_trace_steps(client: TestClient) -> None:
    create_response = client.post(
        "/research/start",
        json={
            "user_query": "girls summer dress",
            "target_market": "US",
        },
    )
    job_id = create_response.json()["job_id"]

    payload = None
    for _ in range(20):
        response = client.get(f"/research/{job_id}/status")
        payload = response.json()
        if payload["status"] == "waiting_candidate_confirmation":
            break
        time.sleep(0.05)

    assert response.status_code == 200
    assert payload is not None
    assert payload["job_id"] == job_id
    assert payload["status"] == "waiting_candidate_confirmation"
    assert len(payload["trace_steps"]) >= 4
    assert [step["action_name"] for step in payload["trace_steps"]] == [
        "job_created",
        "build_search_queries",
        "search_public_web",
        "generate_candidate_table",
    ]
