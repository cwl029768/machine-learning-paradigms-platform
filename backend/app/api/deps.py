"""路由依赖：从 app.state 获取启动时初始化的服务。"""

from __future__ import annotations

from fastapi import Request

from app.core.exceptions import AppError
from app.services.gridworld import GridWorld
from app.services.supervised import SupervisedService
from app.services.unsupervised import UnsupervisedService


def get_supervised_service(request: Request) -> SupervisedService:
    service = getattr(request.app.state, "supervised_service", None)
    if service is None:
        raise AppError("监督模型尚未初始化", status_code=503)
    return service


def get_unsupervised_service(request: Request) -> UnsupervisedService:
    service = getattr(request.app.state, "unsupervised_service", None)
    if service is None:
        raise AppError("无监督模型尚未初始化", status_code=503)
    return service


def get_gridworld(request: Request) -> GridWorld:
    env = getattr(request.app.state, "gridworld", None)
    if env is None:
        raise AppError("强化学习环境尚未初始化", status_code=503)
    return env
