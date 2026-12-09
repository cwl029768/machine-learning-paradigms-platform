"""健康检查路由。"""

from __future__ import annotations

from fastapi import APIRouter, Request

from app.core.config import APP_VERSION, SERVICE_NAME
from app.schemas.common import ApiResponse, HealthData

router = APIRouter(tags=["Health"])


@router.get(
    "/health",
    response_model=ApiResponse[HealthData],
    summary="服务健康检查",
    description="确认 FastAPI 已启动，并返回监督模型是否完成初始化。",
)
def health(request: Request) -> ApiResponse[HealthData]:
    ready = getattr(request.app.state, "supervised_service", None) is not None
    return ApiResponse[HealthData](
        data=HealthData(
            status="ok" if ready else "starting",
            service=SERVICE_NAME,
            version=APP_VERSION,
            supervised_model_ready=ready,
        )
    )
