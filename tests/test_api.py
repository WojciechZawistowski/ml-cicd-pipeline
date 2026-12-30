from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "healthy"}

def test_predict_positive():
    res = client.post("/predict", json={"x1": 4.0, "x2": 3.0})
    assert res.status_code == 200
    assert res.json()["prediction"] == 1

def test_predict_negative():
    res = client.post("/predict", json={"x1": 1.0, "x2": 2.0})
    assert res.status_code == 200
    assert res.json()["prediction"] == 0
