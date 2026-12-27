import pytest
from fastapi.testclient import TestClient
from main import app
import database
@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "DB_PATH", tmp_path / "test.db")
    with TestClient(app) as test_client:
        yield test_client
def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to Task Management API"
def test_create_and_read_task(client):
    response = client.post("/tasks", json={
        "title": "Test task",
        "description": "Created during testing",
        "completed": False
    })
    assert response.status_code == 201
    task_id = response.json()["id"]
    result = client.get(f"/tasks/{task_id}")
    assert result.status_code == 200
    assert result.json()["title"] == "Test task"
def test_missing_task(client):
    response = client.get("/tasks/99999")
    assert response.status_code == 404