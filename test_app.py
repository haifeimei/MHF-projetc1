import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_get_tasks_empty(client):
    rv = client.get("/tasks")
    assert rv.status_code == 200
    assert rv.get_json() == []


def test_create_task(client):
    rv = client.post("/tasks", json={"title": "Buy milk"})
    assert rv.status_code == 201
    data = rv.get_json()
    assert data["title"] == "Buy milk"
    assert data["done"] is False


def test_delete_task(client):
    client.post("/tasks", json={"title": "Buy milk"})
    rv = client.delete("/tasks/1")
    assert rv.status_code == 200
    assert rv.get_json()["message"] == "deleted"


def test_get_single_task(client):
    client.post("/tasks", json={"title": "Buy milk"})
    rv = client.get("/tasks/1")
    assert rv.status_code == 200
    assert rv.get_json()["title"] == "Buy milk"


def test_update_task_title(client):
    client.post("/tasks", json={"title": "Buy milk"})
    rv = client.patch("/tasks/1", json={"title": "Buy oat milk"})
    assert rv.status_code == 200
    assert rv.get_json()["title"] == "Buy oat milk"


def test_update_task_done(client):
    client.post("/tasks", json={"title": "Buy milk"})
    rv = client.patch("/tasks/1", json={"done": True})
    assert rv.status_code == 200
    assert rv.get_json()["done"] is True


def test_delete_nonexistent(client):
    rv = client.delete("/tasks/999")
    assert rv.status_code == 404
