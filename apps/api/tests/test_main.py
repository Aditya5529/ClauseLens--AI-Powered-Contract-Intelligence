from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_analyze_validation():
    # Test missing fields
    response = client.post("/api/analyze", json={})
    assert response.status_code == 422

# Note: We can't easily test the full analyze flow without mocking the LLM agent, which is out of scope for basic smoke tests.
