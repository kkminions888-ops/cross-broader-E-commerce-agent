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


def test_get_candidates_returns_demo_dataset_records(client: TestClient) -> None:
    create_response = client.post(
        "/research/start",
        json={
            "user_query": "toddler boys pants",
            "target_market": "US",
        },
    )
    job_id = create_response.json()["job_id"]

    _wait_for_candidates_ready(client, job_id)
    response = client.get(f"/research/{job_id}/candidates")

    assert response.status_code == 200
    payload = response.json()
    assert payload["job_id"] == job_id
    assert len(payload["candidates"]) >= 3
    first_candidate = payload["candidates"][0]
    assert first_candidate["platform"] in {"Amazon", "Walmart", "Target"}
    assert isinstance(first_candidate["title"], str)
    assert isinstance(first_candidate["included"], bool)


def test_patch_candidates_persists_included_notes_and_tags(client: TestClient) -> None:
    create_response = client.post(
        "/research/start",
        json={
            "user_query": "girls summer dress",
            "target_market": "US",
        },
    )
    job_id = create_response.json()["job_id"]

    _wait_for_candidates_ready(client, job_id)
    candidates_response = client.get(f"/research/{job_id}/candidates")
    candidates = candidates_response.json()["candidates"]
    candidate_id = candidates[0]["id"]

    patch_response = client.patch(
        f"/research/{job_id}/candidates",
        json={
            "updates": [
                {
                    "id": candidate_id,
                    "included": False,
                    "user_note": "Skip this for now",
                    "manual_tags": ["too-basic", "price-risk"],
                }
            ]
        },
    )

    assert patch_response.status_code == 200
    refreshed = client.get(f"/research/{job_id}/candidates").json()
    updated_candidate = next(item for item in refreshed["candidates"] if item["id"] == candidate_id)
    assert updated_candidate["included"] is False
    assert updated_candidate["user_note"] == "Skip this for now"
    assert updated_candidate["manual_tags"] == ["too-basic", "price-risk"]
