
from fastapi import FastAPI
from pydantic import BaseModel
from backend.predict import predict_crop

# Create the FastAPI application
app = FastAPI(
    title="AgriMind AI",
    description="AI-Powered Smart Agriculture Decision Copilot",
    version="1.0.0"
)

# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to AgriMind AI",
        "status": "Application is running"
    }


# Health Check API
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "AgriMind AI"
    }


# Dashboard API
@app.get("/api/dashboard")
def dashboard():
    return {
        "total_crops": 22,
        "ai_modules": 4,
        "project_status": "Development",
        "message": "Welcome to Smart Agriculture"
    }


# Input Data Structure for Crop Prediction
class CropInput(BaseModel):
    N: float
    P: float
    K: float
    temperature: float
    humidity: float
    ph: float
    rainfall: float


# Crop Prediction API
@app.post("/api/predict-crop")
def predict_crop_api(data: CropInput):

    result = predict_crop(
        N=data.N,
        P=data.P,
        K=data.K,
        temperature=data.temperature,
        humidity=data.humidity,
        ph=data.ph,
        rainfall=data.rainfall
    )

    return {
        "status": "success",
        "recommended_crop": result,
        "message": f"AgriMind AI recommends {result}"
    }
