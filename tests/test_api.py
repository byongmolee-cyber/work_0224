from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_input_api():
    response = client.post("/api/input", json={"text": "안녕하세요"})

    assert response.status_code == 200
    assert response.json()["text"] == "안녕하세요"


def test_output_api_bad_request_when_empty_text():
    response = client.post("/api/output", json={"text": ""})

    assert response.status_code == 422
