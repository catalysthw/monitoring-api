class MonitoringSystem:
    def __init__(self):
        # Thresholds defined based on physical constraints
        self.temp_threshold = 100.0
        self.vib_threshold = 5.0

    def predict(self, data) -> dict:
        is_anomaly = False
        diagnosis = "Normal Operation"
        confidence = 0.95

        # Physics-based Logic: High Temp or High Vibration indicates fault
        if data.temperature > self.temp_threshold:
            is_anomaly = True
            diagnosis = "Critical: Overheating detected"
            confidence = 0.99
        
        elif data.vibration > self.vib_threshold:
            is_anomaly = True
            diagnosis = "Warning: High vibration detected"
            confidence = 0.85
            
        return {
            "is_anomaly": is_anomaly,
            "diagnosis": diagnosis,
            "confidence_score": confidence
        }