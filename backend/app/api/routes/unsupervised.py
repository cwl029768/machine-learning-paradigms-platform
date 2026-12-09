"""无监督学习路由。"""

from __future__ import annotations

from fastapi import APIRouter, Depends

from app.api.deps import get_unsupervised_service
from app.schemas.common import ApiResponse
from app.schemas.unsupervised import (
    ClusterRequest,
    ClusterResponse,
    UnsupervisedInfo,
)
from app.services.unsupervised import UnsupervisedService

router = APIRouter(prefix="/unsupervised", tags=["Unsupervised Learning"])


@router.get(
    "/info",
    response_model=ApiResponse[UnsupervisedInfo],
    summary="获取无监督学习信息",
    description="返回 Iris 特征信息、K 的允许范围，并明确说明聚类未使用真实标签。",
)
def get_info(
    service: UnsupervisedService = Depends(get_unsupervised_service),
) -> ApiResponse[UnsupervisedInfo]:
    return ApiResponse[UnsupervisedInfo](data=UnsupervisedInfo(**service.get_info()))


@router.post(
    "/cluster",
    response_model=ApiResponse[ClusterResponse],
    summary="执行 KMeans + PCA 聚类",
    description=(
        "只使用 Iris 四个特征，不使用真实类别标签。"
        "返回每个样本的聚类编号、PCA 二维坐标、聚类中心、轮廓系数等。"
    ),
)
def cluster(
    payload: ClusterRequest,
    service: UnsupervisedService = Depends(get_unsupervised_service),
) -> ApiResponse[ClusterResponse]:
    result = service.cluster(payload.k)
    return ApiResponse[ClusterResponse](data=ClusterResponse(**result))
