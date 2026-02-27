from fastapi import APIRouter, HTTPException, Depends
from config.database import get_db, UserModelRecord
from sqlalchemy.orm import Session
from schemas.log_schemas import PredictionRequest, PredictionResponse, TrainingRequest, TrainingResponse
from services.predictor import predict_fault
from services.database_service import fetch_logs_dynamically, fetch_log_text_by_keys
from services.training_service import train_user_specific_model
from services.llm_service import generate_incident_report

router = APIRouter()

@router.post("/predict/dynamic", response_model=PredictionResponse)
def analyze_sequence_dynamically(request: PredictionRequest, db: Session = Depends(get_db)):
    user_rec = db.query(UserModelRecord).filter(UserModelRecord.user_id == request.user_id).first()
    
    if not user_rec or not user_rec.is_trained:
        raise HTTPException(status_code=404, detail="User model not found. Please run onboarding training first.")
    
    model_path = user_rec.model_path

    credentials = {
        "db_user": request.db_user,
        "db_password": request.db_password,
        "db_host": request.db_host,
        "db_port": request.db_port,
        "db_name": request.db_name
    }
    
    if request.sequence_override:
        if len(request.sequence_override) != 10:
            raise HTTPException(status_code=400, detail="Override sequence must be exactly 10 logs.")
        sequence_window = request.sequence_override
    else:
        try:
            recent_log_keys = fetch_logs_dynamically(credentials, request.table_name, limit=10)
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Failed to fetch logs: {str(e)}")

        if len(recent_log_keys) < 10:
            raise HTTPException(status_code=400, detail="Not enough historical logs to establish a sequence.")
        
        sequence_window = recent_log_keys[-10:]
    
    try:
        is_fault, anomaly_score, conf_score = predict_fault(
            model_path, 
            sequence_window, 
            request.incoming_log_key
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction engine failed: {str(e)}")
    
    logs_causing_anomaly = sequence_window + [request.incoming_log_key] if is_fault else []
    incident_report = None
    
    if is_fault:
        try:
            log_texts = fetch_log_text_by_keys(credentials, request.table_name, logs_causing_anomaly)
            incident_report = generate_incident_report(log_texts)
        except Exception as e:
            incident_report = f"Anomaly detected, but failed to generate AI report: {str(e)}"

    return PredictionResponse(
        is_fault=is_fault,
        anomaly_score=anomaly_score,
        confidence_score=conf_score,
        logs_causing_anomaly=logs_causing_anomaly,
        incident_report=incident_report,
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