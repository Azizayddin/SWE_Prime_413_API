from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline

# FastAPI uygulamasını başlat
app = FastAPI(title="Sentiment Analysis API")

# Modeli yükle (ilk çalıştırmada indireceği için biraz sürebilir)
print("Loading model...")
sentiment_pipeline = pipeline("sentiment-analysis")

# Gelen isteğin formatını tanımla (sadece bir metin alanı)
class TextRequest(BaseModel):
    text: str

# Ana sayfa (test için)
@app.get("/")
def read_root():
    return {"message": "Welcome to the Sentiment Analysis API"}

# Tahmin endpoint'i (POST isteği)
@app.post("/predict")
def predict_sentiment(request: TextRequest):
    # Modeli çalıştır
    result = sentiment_pipeline(request.text)[0]
    
    # Sonucu döndür
    return {
        "text": request.text,
        "label": result['label'],
        "score": result['score']
    }