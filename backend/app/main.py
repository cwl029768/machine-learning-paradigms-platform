"""FastAPI 应用入口。

模型服务在 lifespan 启动阶段初始化：
- 监督模型训练一次并缓存；
- 无监督服务预计算标准化与 PCA；
- GridWorld 构造时校验地图可达性。

CPU 密集型路由使用同步 def，由 FastAPI 放入线程池执行。
"""

from __future__ import annotations

import logging
from contextlib import asynccontextmanager
from time import perf_counter

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.router import api_router
from app.core.config import (
    APP_DESCRIPTION,
    APP_NAME,
    APP_VERSION,
    API_PREFIX,
    CORS_ORIGINS,
    SERVICE_NAME,
)
from app.core.error_handlers import register_exception_handlers
from app.services.gridworld import GridWorld
from app.services.iris_data import load_iris_data
from app.services.supervised import SupervisedService
from app.services.unsupervised import UnsupervisedService

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    started_at = perf_counter()
    logger.info("Starting %s v%s", SERVICE_NAME, APP_VERSION)

    iris = load_iris_data()
    logger.info("Iris loaded: X=%s, classes=%s", iris.X.shape, sorted(iris.y.unique()))

    supervised = SupervisedService()
    app.state.supervised_service = supervised
    logger.info("Supervised model trained, test accuracy=%.4f", supervised.accuracy)

    unsupervised = UnsupervisedService()
    app.state.unsupervised_service = unsupervised
    logger.info("Unsupervised service ready (features only, no labels)")

    gridworld = GridWorld()
    app.state.gridworld = gridworld
    logger.info(
        "GridWorld ready: %dx%d, obstacles=%d, shortest_path=%d",
        gridworld.width,
        gridworld.height,
        len(gridworld.obstacles),
        gridworld.shortest_path_length,
    )

    logger.info("Startup complete in %.3fs", perf_counter() - started_at)
    yield
    logger.info("Shutting down %s", SERVICE_NAME)


app = FastAPI(
    title=APP_NAME,
    description=APP_DESCRIPTION,
    version=APP_VERSION,
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
    max_age=600,
)

register_exception_handlers(app)
app.include_router(api_router, prefix=API_PREFIX)


@app.get("/", include_in_schema=False)
def root() -> dict:
    return {
        "code": 0,
        "message": "success",
        "data": {
            "service": SERVICE_NAME,
            "version": APP_VERSION,
            "docs": "/docs",
            "health": f"{API_PREFIX}/health",
        },
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=False)
