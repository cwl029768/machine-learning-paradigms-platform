"""结课项目验收测试。

这组测试不只检查 HTTP 状态码，还会独立用 scikit-learn / NumPy
重新计算模型结果，再与 API 返回值对比，用来证明：
1. 指标和预测不是写死的；
2. 无监督模块没有使用真实标签；
3. Q-Learning 路径合法、无循环、奖励可重放。
"""

from __future__ import annotations

import inspect
import math
from pathlib import Path

import numpy as np
import pytest
from fastapi.testclient import TestClient
from sklearn.cluster import KMeans
from sklearn.datasets import load_iris
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    precision_recall_fscore_support,
    silhouette_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from app.services import unsupervised as unsupervised_module
from app.services.gridworld import ACTIONS, GridWorld


# ------------------------------------------------------------
# 统一错误结构
# ------------------------------------------------------------


def test_validation_errors_use_unified_envelope(client: TestClient) -> None:
    cases = [
        ("/api/supervised/predict", {"sepal_length": 1}),
        ("/api/unsupervised/cluster", {"k": 1}),
        ("/api/rl/train", {"episodes": 99}),
    ]

    for path, payload in cases:
        response = client.post(path, json=payload)
        assert response.status_code == 422
        body = response.json()
        assert body["code"] == 422
        assert body["message"] == "请求参数校验失败"
        assert isinstance(body["data"]["errors"], list)
        assert body["data"]["errors"]


def test_cors_preflight_is_allowed(client: TestClient) -> None:
    response = client.options(
        "/api/supervised/predict",
        headers={
            "Origin": "http://localhost:5173",
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "content-type",
        },
    )
    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "http://localhost:5173"


# ------------------------------------------------------------
# 监督学习：独立复算指标与预测
# ------------------------------------------------------------


def test_supervised_metrics_match_independent_sklearn_calculation(
    client: TestClient,
) -> None:
    bunch = load_iris()
    X_train, X_test, y_train, y_test = train_test_split(
        bunch.data,
        bunch.target,
        test_size=0.2,
        random_state=42,
        stratify=bunch.target,
    )

    pipeline = Pipeline(
        steps=[
            ("scaler", StandardScaler()),
            ("classifier", LogisticRegression(max_iter=1000, random_state=42)),
        ]
    )
    pipeline.fit(X_train, y_train)
    y_pred = pipeline.predict(X_test)

    expected_accuracy = float(accuracy_score(y_test, y_pred))
    expected_matrix = confusion_matrix(y_test, y_pred, labels=[0, 1, 2]).tolist()
    expected_macro = precision_recall_fscore_support(
        y_test, y_pred, average="macro", zero_division=0
    )

    response = client.get("/api/supervised/metrics")
    assert response.status_code == 200
    data = response.json()["data"]
    metrics = data["metrics"]

    assert metrics["accuracy"] == pytest.approx(expected_accuracy, abs=1e-12)
    assert metrics["confusion_matrix"] == expected_matrix
    assert metrics["macro_precision"] == pytest.approx(expected_macro[0], abs=1e-12)
    assert metrics["macro_recall"] == pytest.approx(expected_macro[1], abs=1e-12)
    assert metrics["macro_f1"] == pytest.approx(expected_macro[2], abs=1e-12)
    assert metrics["test_samples"] == 30

    # 前端依赖的字段必须存在
    for key in ("dataset", "split", "model", "metrics", "feature_ranges", "sample_presets"):
        assert key in data
    assert len(data["sample_presets"]) == 3
    assert len(data["feature_ranges"]) == 4


def test_supervised_prediction_matches_independent_sklearn_model(
    client: TestClient,
) -> None:
    bunch = load_iris()
    X_train, _, y_train, _ = train_test_split(
        bunch.data,
        bunch.target,
        test_size=0.2,
        random_state=42,
        stratify=bunch.target,
    )
    pipeline = Pipeline(
        steps=[
            ("scaler", StandardScaler()),
            ("classifier", LogisticRegression(max_iter=1000, random_state=42)),
        ]
    )
    pipeline.fit(X_train, y_train)

    sample = {"sepal_length": 4.4, "sepal_width": 2.9, "petal_length": 1.4, "petal_width": 0.2}
    matrix = np.array(
        [[sample["sepal_length"], sample["sepal_width"], sample["petal_length"], sample["petal_width"]]]
    )
    expected_class = int(pipeline.predict(matrix)[0])
    expected_proba = pipeline.predict_proba(matrix)[0]

    response = client.post("/api/supervised/predict", json=sample)
    assert response.status_code == 200
    data = response.json()["data"]

    assert data["predicted_class"] == expected_class
    assert len(data["probabilities"]) == 3
    assert sum(item["probability"] for item in data["probabilities"]) == pytest.approx(
        1.0, abs=1e-12
    )

    by_class = {item["class_id"]: item["probability"] for item in data["probabilities"]}
    for class_id, probability in enumerate(expected_proba):
        assert by_class[class_id] == pytest.approx(float(probability), abs=1e-12)

    best = max(data["probabilities"], key=lambda item: item["probability"])
    assert data["predicted_class"] == best["class_id"]
    assert data["predicted_label"] == ["setosa", "versicolor", "virginica"][expected_class]


def test_supervised_does_not_leak_test_data(client: TestClient) -> None:
    """训练集/测试集数量必须由同一固定划分得到。"""
    data = client.get("/api/supervised/metrics").json()["data"]

    assert data["split"]["train_size"] == 120
    assert data["split"]["test_size"] == 30
    assert data["split"]["test_ratio"] == 0.2
    assert data["split"]["stratified"] is True
    assert sum(map(sum, data["metrics"]["confusion_matrix"])) == 30


# ------------------------------------------------------------
# 无监督学习：独立复算、无标签泄漏
# ------------------------------------------------------------


def test_unsupervised_result_matches_independent_kmeans_pca(
    client: TestClient,
) -> None:
    bunch = load_iris()
    X = bunch.data

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    kmeans = KMeans(n_clusters=3, n_init=10, random_state=42)
    labels = kmeans.fit_predict(X_scaled)

    pca = PCA(n_components=2, random_state=42)
    X_pca = pca.fit_transform(X_scaled)

    response = client.post("/api/unsupervised/cluster", json={"k": 3})
    assert response.status_code == 200
    data = response.json()["data"]

    assert data["k"] == 3
    assert data["n_samples"] == 150
    assert data["uses_true_labels"] is False
    assert data["silhouette_score"] == pytest.approx(
        float(silhouette_score(X_scaled, labels)), abs=1e-12
    )
    assert data["inertia"] == pytest.approx(float(kmeans.inertia_), abs=1e-12)
    assert data["n_iter"] == int(kmeans.n_iter_)
    assert data["cluster_sizes"] == np.bincount(labels, minlength=3).tolist()
    assert data["explained_variance_ratio"] == pytest.approx(
        pca.explained_variance_ratio_.tolist(), abs=1e-12
    )

    assert len(data["points"]) == 150
    assert len(data["centers"]) == 3

    for index, point in enumerate(data["points"]):
        assert point["sample_index"] == index
        assert point["cluster"] == int(labels[index])
        assert point["x"] == pytest.approx(float(X_pca[index, 0]), abs=1e-12)
        assert point["y"] == pytest.approx(float(X_pca[index, 1]), abs=1e-12)

    centers_original = scaler.inverse_transform(kmeans.cluster_centers_)
    centers_pca = pca.transform(kmeans.cluster_centers_)
    for center in data["centers"]:
        cluster_id = center["cluster"]
        assert center["x"] == pytest.approx(float(centers_pca[cluster_id, 0]), abs=1e-12)
        assert center["y"] == pytest.approx(float(centers_pca[cluster_id, 1]), abs=1e-12)
        for index, name in enumerate(
            ["sepal_length", "sepal_width", "petal_length", "petal_width"]
        ):
            assert center["original_features"][name] == pytest.approx(
                float(centers_original[cluster_id, index]), abs=1e-12
            )


def test_unsupervised_module_does_not_import_label_loader() -> None:
    """从代码路径上证明无监督服务没有读取标签。"""

    source = inspect.getsource(unsupervised_module)
    assert "load_features" in source
    assert "load_labeled_data" not in source
    assert "target" not in source.lower()

    service_source = Path(unsupervised_module.__file__).read_text(encoding="utf-8")
    assert "load_labeled_data" not in service_source


# ------------------------------------------------------------
# 强化学习：路径合法性、无循环、奖励重放
# ------------------------------------------------------------


def _replay_path(env: GridWorld, path: list[tuple[int, int]]) -> float:
    state = env.reset()
    total_reward = 0.0

    for target in path[1:]:
        current = env.state_to_pos(state)
        action = None
        for candidate in ACTIONS:
            candidate_position = (
                current[0] + candidate.delta[0],
                current[1] + candidate.delta[1],
            )
            if candidate_position == target:
                action = candidate.id
                break

        assert action is not None, f"路径中存在非相邻步: {current} -> {target}"
        result = env.step(state, action)
        assert result.hit_wall is False
        assert result.next_state == env.pos_to_state(target)
        total_reward += result.reward
        state = result.next_state

    return total_reward


def test_rl_path_is_valid_loop_free_and_reward_is_replayable(
    client: TestClient,
) -> None:
    env_data = client.get("/api/rl/environment").json()["data"]
    env = GridWorld()

    response = client.post(
        "/api/rl/train",
        json={"episodes": 1500, "alpha": 0.1, "gamma": 0.95, "epsilon": 0.2},
    )
    assert response.status_code == 200
    data = response.json()["data"]

    path = [tuple(point) for point in data["path"]]
    assert path[0] == env.start
    assert path[-1] == env.goal
    assert env.is_valid_path(path)
    assert env.path_reaches_goal(path)
    assert len(path) == len(set(path)), "最终路径不能有重复状态（循环）"
    assert data["steps"] == len(path) - 1
    assert data["steps"] == env_data["shortest_path_length"]
    assert data["shortest_path_length"] == env.shortest_path_length
    assert data["success"] is True
    assert len(data["reward_history"]) == 1500
    assert all(math.isfinite(value) for value in data["reward_history"])
    assert data["q_table_shape"] == [100, 4]
    assert data["training_success_rate"] == pytest.approx(
        data["successful_episodes"] / data["config"]["episodes"], abs=1e-12
    )

    replay_reward = _replay_path(env, path)
    assert replay_reward == pytest.approx(data["total_reward"], abs=1e-12)
    assert data["total_reward"] == pytest.approx(69.0, abs=1e-12)


def test_rl_failed_run_still_returns_a_valid_loop_free_path(
    client: TestClient,
) -> None:
    """探索率为 1 时允许训练失败，但返回给前端的仍应是合法简单路径。"""
    env = GridWorld()
    response = client.post(
        "/api/rl/train",
        json={"episodes": 100, "alpha": 0.1, "gamma": 0.95, "epsilon": 1.0},
    )
    assert response.status_code == 200
    data = response.json()["data"]

    path = [tuple(point) for point in data["path"]]
    assert data["success"] is False
    assert env.is_valid_path(path)
    assert len(path) == len(set(path)), "失败路径也不能出现循环"
    assert path[0] == env.start
    assert path[-1] != env.goal
    assert data["steps"] == len(path) - 1
    assert data["training_success_rate"] == pytest.approx(0.0, abs=1e-12)


def test_rl_training_is_reproducible(client: TestClient) -> None:
    payload = {"episodes": 300, "alpha": 0.1, "gamma": 0.95, "epsilon": 0.2}
    first = client.post("/api/rl/train", json=payload).json()["data"]
    second = client.post("/api/rl/train", json=payload).json()["data"]

    assert first["reward_history"] == second["reward_history"]
    assert first["path"] == second["path"]
    assert first["config"]["seed"] == 42


@pytest.mark.parametrize(
    "payload",
    [
        {"episodes": 99},
        {"episodes": 3001},
        {"episodes": 1500, "alpha": 0.0},
        {"episodes": 1500, "alpha": 1.1},
        {"episodes": 1500, "gamma": 0.4},
        {"episodes": 1500, "gamma": 1.0},
        {"episodes": 1500, "epsilon": -0.1},
        {"episodes": 1500, "epsilon": 1.1},
    ],
)
def test_rl_rejects_out_of_range_parameters(
    client: TestClient,
    payload: dict,
) -> None:
    response = client.post("/api/rl/train", json=payload)
    assert response.status_code == 422
    assert response.json()["code"] == 422


# ------------------------------------------------------------
# 前端依赖的关键字段
# ------------------------------------------------------------


def test_response_fields_match_frontend_contract(client: TestClient) -> None:
    metrics = client.get("/api/supervised/metrics").json()["data"]
    assert set(metrics["metrics"]) >= {
        "accuracy",
        "macro_precision",
        "macro_recall",
        "macro_f1",
        "confusion_matrix",
        "per_class",
    }
    assert set(metrics["sample_presets"][0]) >= {"label", "features"}

    prediction = client.post(
        "/api/supervised/predict",
        json={"sepal_length": 5.1, "sepal_width": 3.5, "petal_length": 1.4, "petal_width": 0.2},
    ).json()["data"]
    assert set(prediction) >= {"predicted_label", "confidence", "probabilities"}
    assert set(prediction["probabilities"][0]) >= {"class_id", "label", "probability"}

    cluster = client.post("/api/unsupervised/cluster", json={"k": 3}).json()["data"]
    assert set(cluster) >= {
        "k",
        "silhouette_score",
        "inertia",
        "explained_variance_ratio",
        "cluster_sizes",
        "points",
        "centers",
    }
    assert set(cluster["points"][0]) >= {"sample_index", "x", "y", "cluster"}
    assert set(cluster["centers"][0]) >= {"cluster", "x", "y", "original_features", "size"}

    rl = client.post(
        "/api/rl/train",
        json={"episodes": 200, "alpha": 0.1, "gamma": 0.95, "epsilon": 0.2},
    ).json()["data"]
    assert set(rl) >= {
        "config",
        "reward_history",
        "success",
        "path",
        "steps",
        "total_reward",
        "shortest_path_length",
        "training_seconds",
        "q_table_shape",
        "successful_episodes",
        "training_success_rate",
    }
