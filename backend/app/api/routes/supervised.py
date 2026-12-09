"""监督学习路由。"""

from __future__ import annotations

from fastapi import APIRouter, Depends

from app.api.deps import get_supervised_service
from app.schemas.common import ApiResponse
from app.schemas.supervised import (
    PredictRequest,
    PredictResponse,
    SupervisedMetricsResponse,
)
from app.services.supervised import SupervisedService

router = APIRouter(prefix="/supervised", tags=["Supervised Learning"])


@router.get(
    "/metrics",
    response_model=ApiResponse[SupervisedMetricsResponse],
    summary="获取监督模型指标",
    description=(
        "返回真实测试集上的 Accuracy、宏平均 Precision/Recall/F1、"
        "3x3 混淆矩阵、每类指标以及一条真实训练样本示例。"
    ),
)
def get_metrics(
    service: SupervisedService = Depends(get_supervised_service),
) -> ApiResponse[SupervisedMetricsResponse]:
    return ApiResponse[SupervisedMetricsResponse](
        data=SupervisedMetricsResponse(**service.get_metrics())
    )


@router.post(
    "/predict",
    response_model=ApiResponse[PredictResponse],
    summary="Iris 四特征预测",
    description="输入花萼长度、花萼宽度、花瓣长度、花瓣宽度，返回类别和三类概率。",
)
def predict(
    payload: PredictRequest,
    service: SupervisedService = Depends(get_supervised_service),
) -> ApiResponse[PredictResponse]:
    result = service.predict(payload.model_dump())
    return ApiResponse[PredictResponse](data=PredictResponse(**result))
