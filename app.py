from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="CI/CD ML API")

class Features(BaseModel):
    x1: float
    x2: float

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/predict")
def predict(data: Features):
    prediction = 1 if (data.x1 + data.x2) > 5.0 else 0
    return {"prediction": prediction}
