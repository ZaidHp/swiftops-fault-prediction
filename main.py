from fastapi import FastAPI
from api.routes import router as predict_router
from config.database import init_db

app = FastAPI(title="SwiftOps Fault Prediction")

@app.on_event("startup")
def startup_event():
    init_db()

app.include_router(predict_router, prefix="/api/v1", tags=["Prediction"])

@app.get("/")
def health_check():
    return {"status": "healthy", "service": "swiftops-fault-prediction"}