from __future__ import annotations

import pytest
from fastapi.testclient import TestClient


def test_supervised_metrics_are_real_and_consistent(client: TestClient) -> None:
    response = client.get("/api/supervised/metrics")
    assert response.status_code == 200

    payload = response.json()
    assert payload["code"] == 0
    data = payload["data"]
    metrics = data["metrics"]

    assert 0.0 <= metrics["accuracy"] <= 1.0
    assert metrics["accuracy"] >= 0.85
    assert 0.0 <= metrics["macro_precision"] <= 1.0
    assert 0.0 <= metrics["macro_recall"] <= 1.0
    assert 0.0 <= metrics["macro_f1"] <= 1.0

    assert len(metrics["confusion_matrix"]) == 3
    assert all(len(row) == 3 for row in metrics["confusion_matrix"])
    assert sum(sum(row) for row in metrics["confusion_matrix"]) == metrics["test_samples"]
    assert metrics["test_samples"] == 30

    assert len(metrics["per_class"]) == 3
    assert sum(item["support"] for item in metrics["per_class"]) == 30
    assert len(data["feature_ranges"]) == 4
    assert len(data["sample_presets"]) == 3


def test_supervised_predict_returns_probabilities(client: TestClient) -> None:
    metrics = client.get("/api/supervised/metrics").json()["data"]
    sample = metrics["sample_presets"][0]["features"]

    response = client.post("/api/supervised/predict", json=sample)
    assert response.status_code == 200

    payload = response.json()
    assert payload["code"] == 0
    data = payload["data"]

    assert data["predicted_label"] in ["setosa", "versicolor", "virginica"]
    assert len(data["probabilities"]) == 3
    assert pytest.approx(sum(item["probability"] for item in data["probabilities"])) == 1.0
    assert data["input"] == sample

    best = max(data["probabilities"], key=lambda item: item["probability"])
    assert data["predicted_class"] == best["class_id"]
    assert data["confidence"] == pytest.approx(best["probability"])


def test_supervised_predict_rejects_missing_field(client: TestClient) -> None:
    response = client.post(
        "/api/supervised/predict",
        json={"sepal_length": 5.1, "sepal_width": 3.5, "petal_length": 1.4},
    )
    assert response.status_code == 422

    payload = response.json()
    assert payload["code"] == 422
    assert payload["message"] == "请求参数校验失败"
    assert payload["data"]["errors"]


def test_supervised_predict_rejects_out_of_range(client: TestClient) -> None:
    response = client.post(
        "/api/supervised/predict",
        json={
            "sepal_length": 100,
            "sepal_width": 3.5,
            "petal_length": 1.4,
            "petal_width": 0.2,
        },
    )
    assert response.status_code == 422
    assert response.json()["code"] == 422
