
import pytest
from app import app, tasks

@pytest.fixture
def client():
    tasks.clear()
    app.config.update(TESTING=True)

    with app.test_client() as client:
        yield client

    tasks.clear()

def test_home(client):
    response = client.get("/")
    assert response.status_code == 200

def test_get_tasks(client):
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.json == []

def test_add_task(client):
    response = client.post(
        "/tasks",
        json={"title": "Learn Jenkins"}
    )
    assert response.status_code == 201
    assert response.json["title"] == "Learn Jenkins"

def test_add_empty_task(client):
    response = client.post("/tasks", json={"title": ""})
    assert response.status_code == 400

def test_delete_task(client):
    response = client.post(
        "/tasks",
        json={"title": "Test task"}
    )
    task_id = response.json["id"]

    delete_response = client.delete(f"/tasks/{task_id}")
    assert delete_response.status_code == 204
