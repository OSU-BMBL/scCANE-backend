"""
API v1 Router
"""
from fastapi import APIRouter
from app.api.v1.endpoints import items, users, chat, job

api_router = APIRouter()

# Include endpoint routers
api_router.include_router(items.router, prefix="/items", tags=["items"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(chat.router, prefix="/chat", tags=["chat"])
api_router.include_router(job.router, prefix="/job", tags=["job"])