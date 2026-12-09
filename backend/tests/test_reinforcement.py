from __future__ import annotations

import math

import pytest
from fastapi.testclient import TestClient


def _validate_path(path: list[list[int]], start: list[int], goal: list[int], obstacles: list[list[int]]) -> None:
    assert path, "路径不能为空"
    assert path[0] == start
    assert path[-1] == goal

    obstacle_set = {tuple(item) for item in obstacles}
    for row, col in path:
        assert 0 <= row < 10
        assert 0 <= col < 10
        assert (row, col) not in obstacle_set

    for previous, current in zip(path, path[1:]):
        assert abs(previous[0] - current[0]) + abs(previous[1] - current[1]) == 1


def test_environment_is_valid_and_reachable(client: TestClient) -> None:
    response = client.get("/api/rl/environment")
    assert response.status_code == 200

    data = response.json()["data"]
    assert data["width"] == 10
    assert data["height"] == 10
    assert data["start"] == [0, 0]
    assert data["goal"] == [9, 9]
    assert data["reachable"] is True
    assert data["shortest_path_length"] > 0
    assert len(data["actions"]) == 4
    assert [action["name"] for action in data["actions"]] == ["up", "right", "down", "left"]
    assert data["obstacles"]
    assert data["start"] not in data["obstacles"]
    assert data["goal"] not in data["obstacles"]
    assert data["param_limits"]["episodes"] == [100, 3000]


def test_default_training_produces_valid_path(client: TestClient) -> None:
    env_response = client.get("/api/rl/environment")
    env = env_response.json()["data"]

    response = client.post(
        "/api/rl/train",
        json={
            "episodes": 1500,
            "alpha": 0.1,
            "gamma": 0.95,
            "epsilon": 0.2,
        },
    )
    assert response.status_code == 200

    payload = response.json()
    assert payload["code"] == 0
    data = payload["data"]

    assert len(data["reward_history"]) == 1500
    assert data["q_table_shape"] == [100, 4]
    assert data["success"] is True
    assert data["steps"] == len(data["path"]) - 1
    assert data["shortest_path_length"] == env["shortest_path_length"]
    assert math.isfinite(data["training_seconds"])
    assert data["training_seconds"] > 0.0
    assert 0.0 <= data["training_success_rate"] <= 1.0
    assert data["successful_episodes"] == round(
        data["training_success_rate"] * data["config"]["episodes"]
    )

    _validate_path(data["path"], env["start"], env["goal"], env["obstacles"])


def test_training_is_reproducible_with_fixed_seed(client: TestClient) -> None:
    payload = {
        "episodes": 200,
        "alpha": 0.1,
        "gamma": 0.95,
        "epsilon": 0.2,
    }
    first = client.post("/api/rl/train", json=payload).json()["data"]
    second = client.post("/api/rl/train", json=payload).json()["data"]

    assert first["reward_history"] == second["reward_history"]
    assert first["path"] == second["path"]
    assert first["config"]["seed"] == 42


@pytest.mark.parametrize(
    "payload",
    [
        {"episodes": 99, "alpha": 0.1, "gamma": 0.95, "epsilon": 0.2},
        {"episodes": 1500, "alpha": 0.001, "gamma": 0.95, "epsilon": 0.2},
        {"episodes": 1500, "alpha": 0.1, "gamma": 1.0, "epsilon": 0.2},
        {"episodes": 1500, "alpha": 0.1, "gamma": 0.95, "epsilon": 1.5},
    ],
)
def test_training_rejects_invalid_params(client: TestClient, payload: dict) -> None:
    response = client.post("/api/rl/train", json=payload)
    assert response.status_code == 422
    assert response.json()["code"] == 422
