from fastapi import APIRouter
from app.api.v1.endpoints import auth, users, sensor_data, road_conditions, ml

api_router = APIRouter()

# Include all endpoint routers
api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(sensor_data.router, prefix="/sensor", tags=["sensor-data"])
api_router.include_router(road_conditions.router, prefix="/road-conditions", tags=["road-conditions"])
api_router.include_router(ml.router, prefix="/ml", tags=["machine-learning"]) 