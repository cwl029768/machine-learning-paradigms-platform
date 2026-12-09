"""项目级配置。

所有随机过程使用固定种子，保证课堂演示和测试可复现。
"""

from __future__ import annotations

import os

SERVICE_NAME = "ml-paradigms-api"
APP_NAME = "Machine Learning Paradigms Interactive Platform API"
APP_VERSION = "1.0.0"
API_PREFIX = "/api"

APP_DESCRIPTION = """
机器学习三范式交互式演示平台后端。

包含三个真实运行的 CPU 模型：

1. **监督学习**：Iris 鸢尾花 + StandardScaler + LogisticRegression
2. **无监督学习**：Iris 特征 + StandardScaler + KMeans + PCA
3. **强化学习**：10x10 GridWorld + 表格型 Q-Learning

所有结果均来自实际模型计算，不使用模拟数据。
""".strip()

# 监督学习
RANDOM_STATE = 42
SUPERVISED_TEST_SIZE = 0.2
SUPERVISED_MAX_ITER = 1000

# 无监督学习
UNSUPERVISED_K_MIN = 2
UNSUPERVISED_K_MAX = 8
UNSUPERVISED_DEFAULT_K = 3
UNSUPERVISED_N_INIT = 10
UNSUPERVISED_PCA_COMPONENTS = 2

# 强化学习
RL_SEED = 42
RL_MAX_STEPS = 200
RL_EPISODES_MIN = 100
RL_EPISODES_MAX = 3000
RL_DEFAULT_EPISODES = 1500

RL_ALPHA_MIN = 0.01
RL_ALPHA_MAX = 1.0
RL_DEFAULT_ALPHA = 0.1

RL_GAMMA_MIN = 0.5
RL_GAMMA_MAX = 0.999
RL_DEFAULT_GAMMA = 0.95

RL_EPSILON_MIN = 0.0
RL_EPSILON_MAX = 1.0
RL_DEFAULT_EPSILON = 0.2

_DEFAULT_CORS_ORIGINS = (
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:4173",
    "http://127.0.0.1:4173",
)


def _load_cors_origins() -> list[str]:
    raw = os.getenv("CORS_ORIGINS", "").strip()
    if not raw:
        return list(_DEFAULT_CORS_ORIGINS)

    origins = [item.strip() for item in raw.split(",") if item.strip()]
    return origins or list(_DEFAULT_CORS_ORIGINS)


CORS_ORIGINS = _load_cors_origins()
