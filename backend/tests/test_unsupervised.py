from __future__ import annotations

import math

import pytest
from fastapi.testclient import TestClient


def test_unsupervised_info_does_not_expose_labels(client: TestClient) -> None:
    response = client.get("/api/unsupervised/info")
    assert response.status_code == 200

    data = response.json()["data"]
    assert data["uses_true_labels"] is False
    assert data["algorithm"] == "KMeans"
    assert data["pca_components"] == 2
    assert data["k_min"] == 2
    assert data["k_max"] == 8
    assert "class_names" not in data["dataset"]


@pytest.mark.parametrize("k", [2, 3, 8])
def test_cluster_returns_consistent_result(client: TestClient, k: int) -> None:
    response = client.post("/api/unsupervised/cluster", json={"k": k})
    assert response.status_code == 200

    payload = response.json()
    assert payload["code"] == 0
    data = payload["data"]

    assert data["k"] == k
    assert data["n_samples"] == 150
    assert data["uses_true_labels"] is False
    assert len(data["points"]) == 150
    assert len(data["centers"]) == k
    assert len(data["cluster_sizes"]) == k
    assert sum(data["cluster_sizes"]) == 150
    assert len(data["explained_variance_ratio"]) == 2
    assert math.isfinite(data["silhouette_score"])
    assert -1.0 <= data["silhouette_score"] <= 1.0
    assert data["inertia"] >= 0.0
    assert data["n_iter"] >= 1

    assert [point["sample_index"] for point in data["points"]] == list(range(150))
    assert {point["cluster"] for point in data["points"]} == set(range(k))
    assert sum(center["size"] for center in data["centers"]) == 150

    for center in data["centers"]:
        assert set(center["original_features"]) == {
            "sepal_length",
            "sepal_width",
            "petal_length",
            "petal_width",
        }


def test_cluster_rejects_invalid_k(client: TestClient) -> None:
    for k in (1, 9):
        response = client.post("/api/unsupervised/cluster", json={"k": k})
        assert response.status_code == 422
        assert response.json()["code"] == 422
