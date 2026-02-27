from sqlalchemy import create_engine, Column, String, Integer, Boolean, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import datetime
import os

# Internal SwiftOps Database
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost/swiftops")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class UserModelRecord(Base):
    
    __tablename__ = "user_model_records"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, unique=True, index=True)
    db_host = Column(String)
    table_name = Column(String)
    model_path = Column(String)
    is_trained = Column(Boolean, default=False)
    last_trained = Column(DateTime, default=datetime.datetime.utcnow)

def init_db():
    Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()