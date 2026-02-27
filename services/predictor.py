import numpy as np
import tensorflow as tf
import os

model_cache = {}

def load_user_model(model_path: str):
    if model_path not in model_cache:
        if not os.path.exists(model_path):
            raise ValueError(f"Trained model not found at {model_path}")
        model_cache[model_path] = tf.keras.models.load_model(model_path)
    return model_cache[model_path]

def predict_fault(model_path: str, log_sequence: list, actual_next_log: int) -> tuple:
    model = load_user_model(model_path)
    input_seq = np.array([log_sequence])
    
    predictions = model.predict(input_seq, verbose=0)[0]
    
    TOP_K = 5 
    top_k_indices = np.argsort(predictions)[-TOP_K:]
    
    is_fault = actual_next_log not in top_k_indices
    
    if actual_next_log < len(predictions):
        actual_prob = float(predictions[actual_next_log])
    else:
        actual_prob = 0.0
    anomaly_score = 1.0 - actual_prob
    
    confidence_score = float(predictions[top_k_indices[-1]])
    
    return is_fault, anomaly_score, confidence_score