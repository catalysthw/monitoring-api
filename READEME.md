# Scalable Monitoring Anomaly API 🌡️

![Python](https://img.shields.io/badge/Python-3.9-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Latest-green)
![Docker](https://img.shields.io/badge/Docker-Enabled-blue)

A cloud-native RESTful API designed to detect anomalies in HVAC systems using physics-informed logic.

## Features
- **FastAPI:** High-performance API for real-time inference.
- **Docker:** Containerized for consistent deployment.
- **Testing:** Automated unit tests with `pytest`.
- **Type Safety:** Data validation using Pydantic.

## How to Run
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run server
uvicorn app.main:app --reload