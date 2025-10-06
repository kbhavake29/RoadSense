from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.security import get_current_active_user
from app.db.database import get_db
from app.models.user import User
from app.models.sensor_data import RoadCondition
from app.schemas.sensor_data import RoadCondition as RoadConditionSchema, RoadConditionCreate
from app.services.auth_service import AuthService

router = APIRouter()
auth_service = AuthService()

@router.post("/", response_model=RoadConditionSchema)
def create_road_condition(
    road_condition: RoadConditionCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> Any:
    """Create a new road condition record"""
    db_road_condition = RoadCondition(
        user_id=current_user.id,
        sensor_data_id=road_condition.sensor_data_id,
        condition_type=road_condition.condition_type,
        confidence=road_condition.confidence,
        latitude=road_condition.latitude,
        longitude=road_condition.longitude,
        description=road_condition.description,
        extra_metadata=road_condition.extra_metadata
    )
    db.add(db_road_condition)
    db.commit()
    db.refresh(db_road_condition)
    return db_road_condition

@router.get("/", response_model=List[RoadConditionSchema])
def get_road_conditions(
    limit: int = 100,
    offset: int = 0,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> Any:
    """Get road conditions for current user"""
    road_conditions = db.query(RoadCondition).filter(
        RoadCondition.user_id == current_user.id
    ).order_by(
        RoadCondition.timestamp.desc()
    ).offset(offset).limit(limit).all()
    
    return road_conditions

@router.get("/{condition_id}", response_model=RoadConditionSchema)
def get_road_condition(
    condition_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> Any:
    """Get a specific road condition"""
    road_condition = db.query(RoadCondition).filter(
        RoadCondition.id == condition_id,
        RoadCondition.user_id == current_user.id
    ).first()
    
    if not road_condition:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Road condition not found"
        )
    
    return road_condition

@router.get("/analytics/summary")
def get_road_condition_analytics(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> Any:
    """Get road condition analytics summary"""
    from sqlalchemy import func
    
    # Get condition type counts
    condition_counts = db.query(
        RoadCondition.condition_type,
        func.count(RoadCondition.id).label('count')
    ).filter(
        RoadCondition.user_id == current_user.id
    ).group_by(RoadCondition.condition_type).all()
    
    # Get average confidence
    avg_confidence = db.query(
        func.avg(RoadCondition.confidence)
    ).filter(
        RoadCondition.user_id == current_user.id
    ).scalar()
    
    # Get total conditions
    total_conditions = db.query(RoadCondition).filter(
        RoadCondition.user_id == current_user.id
    ).count()
    
    return {
        "total_conditions": total_conditions,
        "average_confidence": float(avg_confidence) if avg_confidence else 0.0,
        "condition_breakdown": {
            condition_type: count for condition_type, count in condition_counts
        }
    } 