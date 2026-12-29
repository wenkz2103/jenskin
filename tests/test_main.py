from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Hello from the Jenkins Demo API!"

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_create_and_get_task():
    response = client.post("/tasks", json={"title": "Learn Jenkins"})
    assert response.status_code == 201
    task = response.json()
    assert task["title"] == "Learn Jenkins"

    get_response = client.get(f"/tasks/{task['id']}")
    assert get_response.status_code == 200
    assert get_response.json()["title"] == "Learn Jenkins"

def test_missing_task():
    response = client.get("/tasks/999999")
    assert response.status_code == 404
