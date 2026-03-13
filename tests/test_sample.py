from fastapi.testclient import TestClient

from sample_fastapi_app.main import app

client = TestClient(app)


def test_create_todo():
    response = client.post("/todos/", json={"title": "Learn FastAPI today"})
    assert response.status_code == 200
    assert response.json()["title"] == "Learn FastAPI today"


def test_list_todos():
    response = client.get("/todos/")
    assert response.status_code == 200
