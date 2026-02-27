import pandas as pd
import re
import os
import sys
from sqlalchemy import create_engine

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(current_dir)

if root_dir not in sys.path:
    sys.path.append(root_dir)

try:
    from ml_models.log_parser import SimpleLogParser
    print("Successfully imported SimpleLogParser")
except ImportError as e:
    print(f"Import failed: {e}")
    sys.exit(1)

DB_USER = "postgres"
DB_PASSWORD = "postgres"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "swiftops"

DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
TABLE_NAME = "historical_logs"

LOG_FILE_PATH = os.path.join(os.path.dirname(__file__), "../training-log-data/HDFS_2k.log")

def process_hdfs_logs():
    print(f"Reading raw logs from {LOG_FILE_PATH}...")
    
    if not os.path.exists(LOG_FILE_PATH):
        print("Error: HDFS_2k.log not found. Please place it in the ml_models directory.")
        return

    parser = SimpleLogParser()
    processed_data = []

    with open(LOG_FILE_PATH, 'r') as file:
        for line in file:
            
            parts = line.strip().split()
            
            if len(parts) < 6:
                continue
                
            raw_timestamp = f"{parts[0]} {parts[1]}"
            
            raw_message = " ".join(parts[5:])
        
            log_key = parser.parse_log(raw_message)
            
            processed_data.append({
                "timestamp": raw_timestamp,
                "raw_message": raw_message,
                "log_key": log_key
            })

    df = pd.DataFrame(processed_data)
    
    df['timestamp'] = pd.to_datetime(df['timestamp'], format='%y%m%d %H%M%S', errors='coerce')
    
    print(f"Successfully parsed {len(df)} logs. Found {parser.next_id} unique log keys.")
    
    print(f"Connecting to database '{DB_NAME}' and inserting records...")
    engine = create_engine(DATABASE_URL)
    
    try:
        df.to_sql(TABLE_NAME, engine, if_exists='replace', index=False)
        print(f"Database seeded successfully! {len(df)} rows added to table '{TABLE_NAME}'.")
    except Exception as e:
        print(f"Failed to insert data into PostgreSQL: {e}")

if __name__ == "__main__":
    process_hdfs_logs()