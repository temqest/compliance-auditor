import pytest
from fastapi.testclient import TestClient
from main import app

# Create a synchronous test client
client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_query_endpoint():
    # Test the API structure even if the vector DB is empty
    # It should fail gracefully and still return the expected schema
    response = client.post("/query/", json={"question": "What is the policy on data retention?"})
    
    assert response.status_code == 200
    data = response.json()
    
    assert "query" in data
    assert "answer" in data
    assert "traceable_citations" in data
    
    assert data["query"] == "What is the policy on data retention?"
    # Since DB is likely empty on first test run, it should hit the graceful exit
    assert isinstance(data["traceable_citations"], list)
