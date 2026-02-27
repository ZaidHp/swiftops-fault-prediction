import numpy as np
import tensorflow as tf
import os

MODEL_PATH = os.path.join(os.path.dirname(__file__), "../ml_models/lstm_fault_model.keras")

try:
    model = tf.keras.models.load_model(MODEL_PATH)
except Exception:
    model = None

TOP_K = 5 

def predict_fault(log_sequence: list, actual_next_log: int) -> tuple:
    if not model:
        return 0.0, False
        
    input_seq = np.array([log_sequence])
    predictions = model.predict(input_seq, verbose=0)[0]
    
    top_k_indices = np.argsort(predictions)[-TOP_K:]
    is_fault = actual_next_log not in top_k_indices
    
    anomaly_score = float(1.0 - predictions[actual_next_log])
    return anomaly_score, is_fault