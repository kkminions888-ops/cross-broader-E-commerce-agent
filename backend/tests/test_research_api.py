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

    response = client.get(f"/research/{job_id}/status")

    assert response.status_code == 200
    payload = response.json()
    assert payload["job_id"] == job_id
    assert payload["status"] == "created"
    assert payload["trace_steps"] == [
        {
            "step_index": 0,
            "action_name": "job_created",
            "status": "completed",
            "observation_summary": "Research job created and queued for future processing.",
        }
    ]
