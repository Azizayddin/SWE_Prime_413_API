from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_root():
    # Ana sayfanın çalışıp çalışmadığını test et
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the Sentiment Analysis API"}

def test_predict_positive():
    # Olumlu bir cümlenin doğru tahmin edilip edilmediğini test et
    response = client.post("/predict", json={"text": "I love this API, it is amazing!"})
    assert response.status_code == 200
    assert response.json()["label"] == "POSITIVE"

def test_predict_negative():
    # Olumsuz bir cümlenin doğru tahmin edilip edilmediğini test et
    response = client.post("/predict", json={"text": "This is the worst thing ever."})
    assert response.status_code == 200
    assert response.json()["label"] == "NEGATIVE"