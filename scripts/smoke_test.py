r"""对运行中的后端做端到端冒烟测试。

先启动后端，再运行：
    backend\.venv\Scripts\python.exe scripts\smoke_test.py

使用 trust_env=False，避免 Windows 系统代理拦截 127.0.0.1 请求。
"""

from __future__ import annotations

import math
import os
import sys

import httpx

BASE = os.getenv("SMOKE_BASE_URL", "http://127.0.0.1:8000/api").rstrip("/")


def expect(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> int:
    try:
        with httpx.Client(trust_env=False, timeout=60.0) as client:
            health = client.get(f"{BASE}/health")
            expect(health.status_code == 200, "health 状态码不是 200")
            expect(health.json()["data"]["supervised_model_ready"] is True, "监督模型未就绪")

            metrics = client.get(f"{BASE}/supervised/metrics")
            expect(metrics.status_code == 200, "metrics 状态码不是 200")
            metrics_data = metrics.json()["data"]
            expect(metrics_data["metrics"]["accuracy"] >= 0.85, "监督模型准确率低于 0.85")
            expect(
                sum(sum(row) for row in metrics_data["metrics"]["confusion_matrix"]) == 30,
                "混淆矩阵总数不是 30",
            )

            sample = metrics_data["sample_presets"][0]["features"]
            prediction = client.post(f"{BASE}/supervised/predict", json=sample)
            expect(prediction.status_code == 200, "predict 状态码不是 200")
            prediction_data = prediction.json()["data"]
            expect(len(prediction_data["probabilities"]) == 3, "预测概率不是 3 个")
            expect(
                math.isclose(
                    sum(item["probability"] for item in prediction_data["probabilities"]),
                    1.0,
                    rel_tol=1e-7,
                    abs_tol=1e-7,
                ),
                "预测概率之和不为 1",
            )

            cluster = client.post(f"{BASE}/unsupervised/cluster", json={"k": 3})
            expect(cluster.status_code == 200, "cluster 状态码不是 200")
            cluster_data = cluster.json()["data"]
            expect(cluster_data["uses_true_labels"] is False, "聚类响应错误标记了标签使用")
            expect(len(cluster_data["points"]) == 150, "聚类点数不是 150")
            expect(len(cluster_data["centers"]) == 3, "聚类中心数不是 3")
            expect(sum(cluster_data["cluster_sizes"]) == 150, "聚类大小总和不等于 150")
            expect(math.isfinite(cluster_data["silhouette_score"]), "轮廓系数不是有限值")

            environment = client.get(f"{BASE}/rl/environment")
            expect(environment.status_code == 200, "environment 状态码不是 200")
            environment_data = environment.json()["data"]
            expect(environment_data["reachable"] is True, "GridWorld 不可达")
            expect(environment_data["shortest_path_length"] == 32, "最短路径不是 32")

            training = client.post(
                f"{BASE}/rl/train",
                json={"episodes": 1500, "alpha": 0.1, "gamma": 0.95, "epsilon": 0.2},
            )
            expect(training.status_code == 200, "train 状态码不是 200")
            training_data = training.json()["data"]
            expect(training_data["success"] is True, "Q-Learning 未找到路径")
            expect(len(training_data["reward_history"]) == 1500, "奖励曲线长度不是 1500")
            expect(training_data["path"][0] == [0, 0], "路径起点错误")
            expect(training_data["path"][-1] == [9, 9], "路径终点错误")
            expect(training_data["steps"] == 32, "路径步数不是 32")

            print("SMOKE TEST PASSED")
            print(f"  accuracy       = {metrics_data['metrics']['accuracy']}")
            print(f"  silhouette(K=3)= {cluster_data['silhouette_score']}")
            print(f"  RL success     = {training_data['success']}")
            print(f"  RL steps       = {training_data['steps']}")
            print(f"  RL train rate  = {training_data['training_success_rate']}")
            return 0
    except httpx.ConnectError:
        print("无法连接后端，请先运行 .\\scripts\\start-backend.ps1", file=sys.stderr)
        return 2
    except Exception as exc:
        print(f"SMOKE TEST FAILED: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
