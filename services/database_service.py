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