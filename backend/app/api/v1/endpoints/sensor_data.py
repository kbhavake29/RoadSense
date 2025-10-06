from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.security import get_current_active_user
from app.db.database import get_db
from app.models.user import User
from app.models.sensor_data import SensorData
from app.schemas.sensor_data import SensorData as SensorDataSchema, SensorDataCreate, SensorDataBatch
from app.services.auth_service import AuthService

router = APIRouter()
auth_service = AuthService()

@router.post("/data", response_model=List[SensorDataSchema])
def upload_sensor_data(
    sensor_data_batch: SensorDataBatch,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> Any:
    """Upload sensor data batch"""
    uploaded_data = []
    
    for sensor_data in sensor_data_batch.sensor_data:
        db_sensor_data = SensorData(
            user_id=current_user.id,
            device_id=sensor_data.device_id,
            accelerometer_x=sensor_data.accelerometer_x,
            accelerometer_y=sensor_data.accelerometer_y,
            accelerometer_z=sensor_data.accelerometer_z,
            gyroscope_x=sensor_data.gyroscope_x,
            gyroscope_y=sensor_data.gyroscope_y,
            gyroscope_z=sensor_data.gyroscope_z,
            latitude=sensor_data.latitude,
            longitude=sensor_data.longitude,
            altitude=sensor_data.altitude,
            speed=sensor_data.speed,
            extra_metadata=sensor_data.extra_metadata
        )
        db.add(db_sensor_data)
        uploaded_data.append(db_sensor_data)
    
    db.commit()
    
    # Refresh all uploaded data
    for data in uploaded_data:
        db.refresh(data)
    
    return uploaded_data

@router.get("/history", response_model=List[SensorDataSchema])
def get_sensor_history(
    limit: int = 100,
    offset: int = 0,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> Any:
    """Get sensor data history for current user"""
    sensor_data = db.query(SensorData).filter(
        SensorData.user_id == current_user.id
    ).order_by(
        SensorData.timestamp.desc()
    ).offset(offset).limit(limit).all()
    
    return sensor_data

@router.get("/analytics")
def get_sensor_analytics(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> Any:
    """Get sensor data analytics"""
    # Get total data points
    total_data = db.query(SensorData).filter(
        SensorData.user_id == current_user.id
    ).count()
    
    # Get recent data (last 24 hours)
    from datetime import datetime, timedelta
    yesterday = datetime.utcnow() - timedelta(days=1)
    recent_data = db.query(SensorData).filter(
        SensorData.user_id == current_user.id,
        SensorData.timestamp >= yesterday
    ).count()
    
    return {
        "total_data_points": total_data,
        "recent_data_points": recent_data,
        "user_id": current_user.id
    } 