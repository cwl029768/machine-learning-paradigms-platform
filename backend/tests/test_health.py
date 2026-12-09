from __future__ import annotations

from fastapi.testclient import TestClient


def test_health(client: TestClient) -> None:
    response = client.get("/api/health")
    assert response.status_code == 200

    payload = response.json()
    assert payload["code"] == 0
    assert payload["data"]["status"] == "ok"
    assert payload["data"]["supervised_model_ready"] is True


def test_swagger_docs_available(client: TestClient) -> None:
    response = client.get("/docs")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]


def test_unknown_route_returns_unified_error(client: TestClient) -> None:
    response = client.get("/api/does-not-exist")
    assert response.status_code == 404

    payload = response.json()
    assert payload["code"] == 404
    assert payload["data"] is None


def test_cors_preflight_allows_vite_origin(client: TestClient) -> None:
    response = client.options(
        "/api/supervised/predict",
        headers={
            "Origin": "http://localhost:5173",
            "Access-Control-Request-Method": "POST",
        },
    )
    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "http://localhost:5173"
