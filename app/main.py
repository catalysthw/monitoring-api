from fastapi import FastAPI
from app.schemas import SensorData, PredictionResponse
from app.models import MonitoringSystem

app = FastAPI(title="Anomaly Monitoring API")
model = MonitoringSystem()

@app.get("/")
def home():
    return {"message": "Monitoring System is Running"}

@app.post("/predict", response_model=PredictionResponse)
def predict(data: SensorData):
    result = model.predict(data)
    return result