from pydantic import BaseModel

class DynamicDBRequest(BaseModel):
    db_host: str
    db_port: str
    db_user: str
    db_password: str
    db_name: str
    table_name: str
    incoming_log_key: int

class PredictionResponse(BaseModel):
    anomaly_score: float
    is_fault: bool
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