from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

def fetch_logs_dynamically(creds: dict, table_name: str, limit: int = 10):
    db_url = f"postgresql://{creds['db_user']}:{creds['db_password']}@{creds['db_host']}:{creds['db_port']}/{creds['db_name']}"
    engine = create_engine(db_url)
    SessionLocal = sessionmaker(bind=engine)
    db = SessionLocal()
    
    try:
        query = text(f"SELECT log_key FROM {table_name} ORDER BY timestamp DESC LIMIT :limit")
        result = db.execute(query, {"limit": limit}).fetchall()
        
        return [row[0] for row in result][::-1]
    finally:
        db.close()
        engine.dispose()

def fetch_log_text_by_keys(creds: dict, table_name: str, log_keys: list) -> list:
    """
    Fetches one example of the raw log message for each log key in the anomalous sequence.
    """
    if not log_keys:
        return []
        
    db_url = f"postgresql://{creds['db_user']}:{creds['db_password']}@{creds['db_host']}:{creds['db_port']}/{creds['db_name']}"
    engine = create_engine(db_url)
    SessionLocal = sessionmaker(bind=engine)
    db = SessionLocal()
    
    try:
        # Get unique keys to minimize database load
        unique_keys = list(set(log_keys))
        
        # We use a raw SQL query to fetch one raw_message per log_key
        # Note: In production, always parameterize queries or use SQLAlchemy ORM strictly
        keys_str = ",".join(map(str, unique_keys))
        query = text(f"""
            SELECT log_key, MAX(raw_message) 
            FROM {table_name} 
            WHERE log_key IN ({keys_str}) 
            GROUP BY log_key
        """)
        
        results = db.execute(query).fetchall()
        
        # Create a dictionary mapping the integer key to its text template
        key_to_text = {row[0]: row[1] for row in results}
        
        # Reconstruct the sequence in text form
        text_sequence = [
            key_to_text.get(key, f"[UNKNOWN EVENT: Custom Log Key {key}]") 
            for key in log_keys
        ]
        
        return text_sequence
    finally:
        db.close()
        engine.dispose()