from typing import Optional, Dict, Any, List
from pydantic import BaseModel, Field
from datetime import datetime

# Sensor Data Schemas
class SensorDataBase(BaseModel):
    device_id: Optional[str] = None
    accelerometer_x: Optional[float] = None
    accelerometer_y: Optional[float] = None
    accelerometer_z: Optional[float] = None
    gyroscope_x: Optional[float] = None
    gyroscope_y: Optional[float] = None
    gyroscope_z: Optional[float] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    altitude: Optional[float] = None
    speed: Optional[float] = None
    extra_metadata: Optional[Dict[str, Any]] = None

class SensorDataCreate(SensorDataBase):
    pass

class SensorDataUpdate(SensorDataBase):
    pass

class SensorData(SensorDataBase):
    id: int
    user_id: Optional[int] = None
    timestamp: datetime
    
    class Config:
        from_attributes = True

class SensorDataBatch(BaseModel):
    sensor_data: List[SensorDataCreate]

# Road Condition Schemas
class RoadConditionBase(BaseModel):
    condition_type: str = Field(..., description="Type of road condition")
    confidence: float = Field(..., ge=0.0, le=1.0, description="Confidence score")
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    description: Optional[str] = None
    extra_metadata: Optional[Dict[str, Any]] = None

class RoadConditionCreate(RoadConditionBase):
    sensor_data_id: Optional[int] = None

class RoadConditionUpdate(RoadConditionBase):
    pass

class RoadCondition(RoadConditionBase):
    id: int
    user_id: Optional[int] = None
    sensor_data_id: Optional[int] = None
    timestamp: datetime
    
    class Config:
        from_attributes = True

# ML Analysis Schemas
class RoadConditionAnalysis(BaseModel):
    sensor_data: List[SensorDataCreate]
    analysis_result: Dict[str, Any] 