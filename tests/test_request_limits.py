from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_rejects_oversized_request_body() -> None:
    response = client.post(
        "/api/v1/health",
        content=b"x" * 10,
        headers={"content-length": "999999999"},
    )

    assert response.status_code == 413
    assert response.json() == {"detail": "Request body too large"}
