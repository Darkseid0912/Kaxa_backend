from fastapi import APIRouter

from app.api.v1.endpoints import health, plans

api_router = APIRouter()
api_router.include_router(health.router, prefix="/health", tags=["health"])
api_router.include_router(plans.router, prefix="/plans", tags=["plans"])
