"""API 总路由。"""

from __future__ import annotations

from fastapi import APIRouter

from app.api.routes import health, reinforcement, supervised, unsupervised

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(supervised.router)
api_router.include_router(unsupervised.router)
api_router.include_router(reinforcement.router)
