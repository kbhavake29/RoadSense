from typing import List, Optional
from pydantic_settings import BaseSettings
from pydantic import validator
import os

class Settings(BaseSettings):
    # API Settings
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "RoadSense AI"
    
    # Security
    SECRET_KEY: str = "your-secret-key-here-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Database
    DATABASE_URL: str = "postgresql://user:password@localhost/roadsense"
    
    # Redis
    REDIS_URL: str = "redis://localhost:6379"
    
    # AWS Settings
    AWS_ACCESS_KEY_ID: Optional[str] = None
    AWS_SECRET_ACCESS_KEY: Optional[str] = None
    AWS_REGION: str = "us-east-1"
    AWS_S3_BUCKET: str = "roadsense-data"
    AWS_DYNAMODB_TABLE: str = "roadsense-data"
    
    # ML Settings
    ML_MODEL_PATH: str = "models/road_condition_model.pkl"
    ML_MODEL_VERSION: str = "1.0.0"
    
    # CORS
    ALLOWED_HOSTS: List[str] = ["*"]
    
    # Environment
    DEBUG: bool = True
    ENVIRONMENT: str = "development"
    
    # Logging
    LOG_LEVEL: str = "INFO"
    
    # Sensor Data
    SENSOR_DATA_BATCH_SIZE: int = 100
    SENSOR_DATA_RETENTION_DAYS: int = 90
    
    # ML Processing
    ML_BATCH_SIZE: int = 50
    ML_CONFIDENCE_THRESHOLD: float = 0.7
    
    @validator("ALLOWED_HOSTS", pre=True)
    def assemble_cors_origins(cls, v):
        if isinstance(v, str) and not v.startswith("["):
            return [i.strip() for i in v.split(",")]
        elif isinstance(v, (list, str)):
            return v
        raise ValueError(v)
    
    class Config:
        env_file = ".env"
        case_sensitive = True

# Create settings instance
settings = Settings()

# Environment-specific overrides
if settings.ENVIRONMENT == "production":
    settings.DEBUG = False
    settings.LOG_LEVEL = "WARNING"
    settings.ALLOWED_HOSTS = [
        "https://roadsense.ai",
        "https://api.roadsense.ai",
        "https://mobile.roadsense.ai"
    ] 