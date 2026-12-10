from fastapi.testclient import TestClient
from backend.main import app 

client = TestClient(app) 

# Test health endpoint 
def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"message": "All okk and works fine"}




