from fastapi import APIRouter, HTTPException, Depends
from config.database import get_db
from sqlalchemy.orm import Session
from schemas.log_schemas import DynamicDBRequest, PredictionResponse, TrainingRequest, TrainingResponse
from services.predictor import predict_fault
from services.database_service import fetch_logs_dynamically
from services.training_service import train_user_specific_model

router = APIRouter()

@router.post("/predict/dynamic", response_model=PredictionResponse)
def analyze_sequence_dynamically(request: DynamicDBRequest):
    credentials = {
        "db_user": request.db_user,
        "db_password": request.db_password,
        "db_host": request.db_host,
        "db_port": request.db_port,
        "db_name": request.db_name
    }
    
    try:
        recent_log_keys = fetch_logs_dynamically(credentials, request.table_name, limit=10)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    if len(recent_log_keys) != 10:
        raise HTTPException(status_code=400, detail="Not enough historical logs.")
    
    score, is_fault = predict_fault(recent_log_keys, request.incoming_log_key)
    
    return PredictionResponse(
        anomaly_score=score,
        is_fault=is_fault,
        status="Proactive Fault Warning" if is_fault else "Normal"
    )

@router.post("/train/onboard", response_model=TrainingResponse)
def onboard_user_model(request: TrainingRequest, db: Session = Depends(get_db)):
    path, result = train_user_specific_model(db, request)
    
    if not path:
        raise HTTPException(status_code=400, detail=result)
        
    return TrainingResponse(
        user_id=request.user_id,
        status="Model trained and saved successfully",
        model_path=path,
        logs_processed=result
    )