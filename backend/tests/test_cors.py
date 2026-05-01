from fastapi.testclient import TestClient

from app.main import app


def test_cors_allows_vite_frontend_origin() -> None:
    client = TestClient(app)

    response = client.options(
        "/research/start",
        headers={
            "Origin": "http://127.0.0.1:5173",
            "Access-Control-Request-Method": "POST",
        },
    )

    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "http://127.0.0.1:5173"
