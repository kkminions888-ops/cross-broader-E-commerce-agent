import time

from fastapi.testclient import TestClient


def _wait_for_candidates_ready(client: TestClient, job_id: str) -> dict[str, object]:
    for _ in range(20):
        response = client.get(f"/research/{job_id}/status")
        payload = response.json()
        if payload["status"] == "waiting_candidate_confirmation":
            return payload
        time.sleep(0.05)
    raise AssertionError("Research job did not reach waiting_candidate_confirmation in time.")


def test_generate_report_uses_confirmed_candidates_and_completes_job(client: TestClient) -> None:
    create_response = client.post(
        "/research/start",
        json={
            "user_query": "girls summer dress",
            "target_market": "US",
        },
    )
    job_id = create_response.json()["job_id"]

    _wait_for_candidates_ready(client, job_id)
    candidates = client.get(f"/research/{job_id}/candidates").json()["candidates"]

    client.patch(
        f"/research/{job_id}/candidates",
        json={
            "updates": [
                {
                    "id": candidates[0]["id"],
                    "included": True,
                    "user_note": "Keep this floral direction",
                    "manual_tags": ["hero-style", "owner-picked"],
                },
                {
                    "id": candidates[1]["id"],
                    "included": False,
                    "user_note": "Too basic",
                    "manual_tags": ["remove"],
                },
            ]
        },
    )

    generate_response = client.post(f"/research/{job_id}/report")

    assert generate_response.status_code == 201
    payload = generate_response.json()
    assert payload["job_id"] == job_id
    assert payload["report_status"] == "completed"
    assert payload["confirmed_candidate_count"] == 2
    assert "Girls Ruffle Sleeve Floral Summer Dress" in payload["hero_products"][0]["title"]
    assert any("Keep this floral direction" in line for line in payload["owner_signals"])

    status_response = client.get(f"/research/{job_id}/status")
    assert status_response.status_code == 200
    assert status_response.json()["status"] == "completed"


def test_get_report_returns_saved_report_for_job(client: TestClient) -> None:
    create_response = client.post(
        "/research/start",
        json={
            "user_query": "toddler boys pants",
            "target_market": "US",
        },
    )
    job_id = create_response.json()["job_id"]

    _wait_for_candidates_ready(client, job_id)
    generate_response = client.post(f"/research/{job_id}/report")
    assert generate_response.status_code == 201

    report_response = client.get(f"/research/{job_id}/report")

    assert report_response.status_code == 200
    payload = report_response.json()
    assert payload["job_id"] == job_id
    assert payload["query"] == "toddler boys pants"
    assert payload["report_status"] == "completed"
    assert len(payload["hero_products"]) >= 1
    assert len(payload["summary_points"]) >= 2
    assert len(payload["risk_flags"]) >= 1
