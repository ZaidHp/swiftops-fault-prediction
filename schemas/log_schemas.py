from pydantic import BaseModel

class PredictionRequest(BaseModel):
    user_id: str
    db_host: str
    db_port: str
    db_user: str
    db_password: str
    db_name: str
    table_name: str
    incoming_log_key: int
    sequence_override: list[int] | None = None  

class PredictionResponse(BaseModel):
    is_fault: bool
    anomaly_score: float
    confidence_score: float
    logs_causing_anomaly: list[int]
    incident_report: str | None = None
    status: str

class TrainingRequest(BaseModel):
    user_id: str
    db_host: str
    db_port: str
    db_user: str
    db_password: str
    db_name: str
    table_name: str
    min_logs_required: int = 2000

class TrainingResponse(BaseModel):
    user_id: str
    status: str
    model_path: str
    logs_processed: int