import os
import datetime
import numpy as np
import tensorflow as tf
from sqlalchemy.orm import Session
from config.database import UserModelRecord
from services.database_service import fetch_logs_dynamically

MODEL_DIR = "ml_models/user_models/"
os.makedirs(MODEL_DIR, exist_ok=True)

def train_user_specific_model(db: Session, req):
    """
    Connects to client DB, validates log count, trains model, 
    and securely updates the SwiftOps internal database.
    """
    creds = {
        "db_user": req.db_user, "db_password": req.db_password,
        "db_host": req.db_host, "db_port": req.db_port, "db_name": req.db_name
    }
    
    try:
        log_keys = fetch_logs_dynamically(creds, req.table_name, limit=5000)
    except Exception as e:
        return None, f"Database fetch failed: {str(e)}"
    
    if len(log_keys) < req.min_logs_required:
        return None, f"Insufficient logs: Found {len(log_keys)}, need {req.min_logs_required}"

    WINDOW_SIZE = 10
    X, y = [], []
    for i in range(len(log_keys) - WINDOW_SIZE):
        X.append(log_keys[i:i + WINDOW_SIZE])
        y.append(log_keys[i + WINDOW_SIZE])
    
    X, y = np.array(X), np.array(y)

    vocab_size = max(log_keys) + 1 
    vocab_size = max(vocab_size, 100)

    try:
        model = tf.keras.models.Sequential([
            tf.keras.layers.Embedding(input_dim=vocab_size, output_dim=32),
            tf.keras.layers.LSTM(64),
            tf.keras.layers.Dense(vocab_size, activation='softmax')
        ])
        
        model.compile(optimizer='adam', loss='sparse_categorical_crossentropy')
        
        model.fit(X, y, epochs=5, batch_size=32, verbose=0)

        model_filename = f"{req.user_id}_lstm.keras"
        model_path = os.path.join(MODEL_DIR, model_filename)
        model.save(model_path)
    except Exception as e:
        return None, f"Machine Learning failure: {str(e)}"

    try:
        user_rec = db.query(UserModelRecord).filter(UserModelRecord.user_id == req.user_id).first()
        if not user_rec:
            user_rec = UserModelRecord(user_id=req.user_id)
            db.add(user_rec)
        
        user_rec.db_host = req.db_host
        user_rec.table_name = req.table_name
        user_rec.model_path = model_path
        user_rec.is_trained = True
        user_rec.last_trained = datetime.datetime.utcnow()
        
        db.commit()
    except Exception as e:
        db.rollback()
        return None, f"SwiftOps metadata update failed: {str(e)}"

    return model_path, len(log_keys)