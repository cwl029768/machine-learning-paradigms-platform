"""Iris 数据集加载。

数据集来自 scikit-learn 内置的 Iris，不依赖网络和外部文件。
监督学习使用 X 和 y；无监督学习只调用 load_features()，从接口上避免标签泄漏。
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache

import pandas as pd
from sklearn.datasets import load_iris

FEATURE_NAMES: tuple[str, ...] = (
    "sepal_length",
    "sepal_width",
    "petal_length",
    "petal_width",
)

FEATURE_LABELS: tuple[str, ...] = (
    "花萼长度 (cm)",
    "花萼宽度 (cm)",
    "花瓣长度 (cm)",
    "花瓣宽度 (cm)",
)

CLASS_NAMES: tuple[str, ...] = ("setosa", "versicolor", "virginica")


@dataclass(frozen=True)
class IrisData:
    X: pd.DataFrame
    y: pd.Series


@lru_cache(maxsize=1)
def _load_cached() -> IrisData:
    bunch = load_iris(as_frame=True)

    X = bunch.data.copy()
    X.columns = list(FEATURE_NAMES)
    X = X.astype(float)

    y = bunch.target.astype(int).copy()
    y.name = "target"

    if len(X) != 150 or X.shape[1] != 4:
        raise RuntimeError(f"Iris 数据集形状异常: {X.shape}")
    if sorted(y.unique().tolist()) != [0, 1, 2]:
        raise RuntimeError("Iris 数据集类别异常")

    return IrisData(X=X, y=y)


def load_iris_data() -> IrisData:
    """返回缓存的只读数据集对象。"""

    return _load_cached()


def load_features() -> pd.DataFrame:
    """只返回特征矩阵，不返回任何真实类别标签。"""

    return _load_cached().X.copy()


def load_labeled_data() -> tuple[pd.DataFrame, pd.Series]:
    """返回特征矩阵和真实标签，仅供监督学习使用。"""

    data = _load_cached()
    return data.X.copy(), data.y.copy()
