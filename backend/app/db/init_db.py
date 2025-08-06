from sqlalchemy.orm import Session
from app.db.database import engine, Base
from app.models import user, sensor_data

def init_db():
    """Initialize database tables"""
    # Create all tables
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")

if __name__ == "__main__":
    init_db() 