from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture(scope="session")
def client() -> TestClient:
    # with 语句会触发 lifespan：训练监督模型、初始化无监督服务和 GridWorld。
    with TestClient(app) as test_client:
        yield test_client
