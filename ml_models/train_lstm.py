import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Embedding
import os

WINDOW_SIZE = 10  
NUM_LOG_KEYS = 50 

def generate_dummy_data(num_samples=5000):
    sequences, next_events = [], []
    for _ in range(num_samples):
        start_key = np.random.randint(0, 10)
        seq = [(start_key + i) % NUM_LOG_KEYS for i in range(WINDOW_SIZE)]
        next_events.append((start_key + WINDOW_SIZE) % NUM_LOG_KEYS)
    return np.array(sequences), np.array(next_events)

def train_model():
    X_train, y_train = generate_dummy_data()
    
    model = Sequential([
        Embedding(input_dim=NUM_LOG_KEYS, output_dim=32, input_length=WINDOW_SIZE),
        LSTM(units=64),
        Dense(units=NUM_LOG_KEYS, activation='softmax')
    ])
    
    model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
    print("Training SwiftOps LSTM Model...")
    model.fit(X_train, y_train, epochs=10, batch_size=32, validation_split=0.1)
    
    save_path = os.path.join(os.path.dirname(__file__), "lstm_fault_model.keras")
    model.save(save_path)
    print(f"Model saved to {save_path}")

if __name__ == "__main__":
    train_model()