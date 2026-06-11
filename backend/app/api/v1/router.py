from fastapi import APIRouter

from app.api.v1.endpoints import categories, feedback, stats

api_router = APIRouter()

api_router.include_router(categories.router, prefix="/categories", tags=["categories"])
api_router.include_router(feedback.router, prefix="/feedback", tags=["feedback"])
api_router.include_router(stats.router, prefix="/stats", tags=["stats"])
