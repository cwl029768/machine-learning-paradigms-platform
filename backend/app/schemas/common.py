"""通用 Pydantic 结构。"""

from __future__ import annotations

from typing import Generic, TypeVar

from pydantic import BaseModel, Field

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    """统一响应包。

    code=0 表示成功；非 0 表示失败。HTTP 状态码同时保持语义正确。
    """

    code: int = Field(default=0, description="0 表示成功，非 0 表示失败")
    message: str = Field(default="success", description="人类可读的提示信息")
    data: T = Field(description="业务数据")


class HealthData(BaseModel):
    status: str = Field(description="服务状态")
    service: str = Field(description="服务标识")
    version: str = Field(description="后端版本")
    supervised_model_ready: bool = Field(description="监督模型是否已完成初始化")
