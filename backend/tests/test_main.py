from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_analyze_endpoint():
    response = client.post("/analyze", json={"url": "https://github.com/user/test-repo"})
    assert response.status_code == 200
    data = response.json()
    assert "repository_name" in data
    assert "primary_language" in data
