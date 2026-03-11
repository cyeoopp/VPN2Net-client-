from fastapi import APIRouter

from app.api.v1 import configs, devices, health

api_router = APIRouter()
api_router.include_router(health.router, tags=["health"])
api_router.include_router(devices.router, tags=["devices"])
api_router.include_router(configs.router, tags=["configs"])
