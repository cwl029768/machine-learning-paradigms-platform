"""无监督学习服务：Iris 特征 + StandardScaler + KMeans + PCA。

本模块只调用 load_features()，不导入真实标签 y；
KMeans 的 fit_predict 只接收标准化后的特征矩阵。
"""

from __future__ import annotations

from typing import Any

import numpy as np
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

from app.core.config import (
    RANDOM_STATE,
    UNSUPERVISED_DEFAULT_K,
    UNSUPERVISED_K_MAX,
    UNSUPERVISED_K_MIN,
    UNSUPERVISED_N_INIT,
    UNSUPERVISED_PCA_COMPONENTS,
)
from app.services.iris_data import FEATURE_LABELS, FEATURE_NAMES, load_features


class UnsupervisedService:
    """标准化与 PCA 只依赖特征，可以在启动时预计算；KMeans 每次按 K 重新训练。"""

    def __init__(self) -> None:
        self._X = load_features()
        self._feature_names = list(FEATURE_NAMES)
        self._feature_labels = list(FEATURE_LABELS)

        self._scaler = StandardScaler()
        self._X_scaled = self._scaler.fit_transform(self._X)

        self._pca = PCA(
            n_components=UNSUPERVISED_PCA_COMPONENTS,
            random_state=RANDOM_STATE,
        )
        self._X_pca = self._pca.fit_transform(self._X_scaled)

    def get_info(self) -> dict[str, Any]:
        """返回数据与参数信息，刻意不返回真实类别名称。"""

        return {
            "dataset": {
                "name": "Iris",
                "n_samples": int(len(self._X)),
                "n_features": len(self._feature_names),
                "feature_names": self._feature_names,
                "feature_labels": self._feature_labels,
            },
            "algorithm": "KMeans",
            "scaler": "StandardScaler",
            "k_min": UNSUPERVISED_K_MIN,
            "k_max": UNSUPERVISED_K_MAX,
            "default_k": UNSUPERVISED_DEFAULT_K,
            "n_init": UNSUPERVISED_N_INIT,
            "random_state": RANDOM_STATE,
            "pca_components": UNSUPERVISED_PCA_COMPONENTS,
            "uses_true_labels": False,
        }

    def cluster(self, k: int) -> dict[str, Any]:
        """在标准化特征上执行 KMeans，再统计聚类结果。"""

        if not UNSUPERVISED_K_MIN <= k <= UNSUPERVISED_K_MAX:
            raise ValueError(
                f"K 必须在 {UNSUPERVISED_K_MIN} 到 {UNSUPERVISED_K_MAX} 之间"
            )
        if k >= len(self._X):
            raise ValueError("K 必须小于样本数量")

        model = KMeans(
            n_clusters=k,
            n_init=UNSUPERVISED_N_INIT,
            random_state=RANDOM_STATE,
        )
        labels = model.fit_predict(self._X_scaled)

        silhouette = float(silhouette_score(self._X_scaled, labels))
        centers_scaled = model.cluster_centers_
        centers_original = self._scaler.inverse_transform(centers_scaled)
        centers_pca = self._pca.transform(centers_scaled)
        cluster_sizes = np.bincount(labels, minlength=k).astype(int)

        points = [
            {
                "sample_index": int(index),
                "x": float(coordinate[0]),
                "y": float(coordinate[1]),
                "cluster": int(label),
            }
            for index, (coordinate, label) in enumerate(zip(self._X_pca, labels))
        ]

        centers = []
        for cluster_id in range(k):
            original = {
                name: float(value)
                for name, value in zip(self._feature_names, centers_original[cluster_id])
            }
            centers.append(
                {
                    "cluster": int(cluster_id),
                    "x": float(centers_pca[cluster_id][0]),
                    "y": float(centers_pca[cluster_id][1]),
                    "original_features": original,
                    "size": int(cluster_sizes[cluster_id]),
                }
            )

        return {
            "k": int(k),
            "n_samples": int(len(self._X)),
            "silhouette_score": silhouette,
            "inertia": float(model.inertia_),
            "n_iter": int(model.n_iter_),
            "explained_variance_ratio": [
                float(value) for value in self._pca.explained_variance_ratio_
            ],
            "cluster_sizes": [int(value) for value in cluster_sizes.tolist()],
            "points": points,
            "centers": centers,
            "uses_true_labels": False,
        }
