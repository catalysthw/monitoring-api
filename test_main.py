from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Monitoring System is Running"}

def test_anomaly_detection():
    # Test Case: Overheating (Should be Anomaly)
    payload = {"temperature": 150.0, "pressure": 100.0, "vibration": 1.0}
    response = client.post("/predict", json=payload)
    
    assert response.status_code == 200
    assert response.json()["is_anomaly"] is True
    assert "Overheating" in response.json()["diagnosis"]

def test_normal_operation():
    # Test Case: Normal
    payload = {"temperature": 80.0, "pressure": 100.0, "vibration": 0.5}
    response = client.post("/predict", json=payload)
    
    assert response.status_code == 200
    assert response.json()["is_anomaly"] is False