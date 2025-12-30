from pydantic import BaseModel, Field

class SensorData(BaseModel):
    temperature: float = Field(..., description="Temperature in Celsius", json_schema_extra={"example": 120.5})
    pressure: float = Field(..., description="Pressure in PSI", json_schema_extra={"example": 100.0})
    vibration: float = Field(..., description="Vibration level", json_schema_extra={"example": 0.5})

class PredictionResponse(BaseModel):
    is_anomaly: bool
    diagnosis: str
    confidence_score: float