"""无监督学习接口的请求与响应结构。"""

from __future__ import annotations

from pydantic import BaseModel, Field

from app.core.config import (
    UNSUPERVISED_DEFAULT_K,
    UNSUPERVISED_K_MAX,
    UNSUPERVISED_K_MIN,
)


class ClusterRequest(BaseModel):
    k: int = Field(
        default=UNSUPERVISED_DEFAULT_K,
        ge=UNSUPERVISED_K_MIN,
        le=UNSUPERVISED_K_MAX,
        description="聚类数量 K",
    )


class UnsupervisedDatasetInfo(BaseModel):
    name: str = Field(description="数据集名称")
    n_samples: int = Field(description="样本总数")
    n_features: int = Field(description="特征数")
    feature_names: list[str] = Field(description="特征字段名列表")
    feature_labels: list[str] = Field(description="特征中文名列表")


class UnsupervisedInfo(BaseModel):
    dataset: UnsupervisedDatasetInfo = Field(description="数据集信息")
    algorithm: str = Field(description="聚类算法")
    scaler: str = Field(description="标准化方法")
    k_min: int = Field(description="允许的最小 K")
    k_max: int = Field(description="允许的最大 K")
    default_k: int = Field(description="默认 K")
    n_init: int = Field(description="KMeans 初始化次数")
    random_state: int = Field(description="随机种子")
    pca_components: int = Field(description="PCA 降维后的维度")
    uses_true_labels: bool = Field(description="聚类训练是否使用真实标签")


class ClusterPoint(BaseModel):
    sample_index: int = Field(ge=0, description="原始样本索引")
    x: float = Field(description="PCA 第一主成分坐标")
    y: float = Field(description="PCA 第二主成分坐标")
    cluster: int = Field(ge=0, description="聚类编号")


class ClusterCenter(BaseModel):
    cluster: int = Field(ge=0, description="聚类编号")
    x: float = Field(description="聚类中心在 PCA 空间的 x 坐标")
    y: float = Field(description="聚类中心在 PCA 空间的 y 坐标")
    original_features: dict[str, float] = Field(description="反标准化后的四个特征均值")
    size: int = Field(ge=0, description="该簇样本数")


class ClusterResponse(BaseModel):
    k: int = Field(description="实际聚类数")
    n_samples: int = Field(description="样本数")
    silhouette_score: float = Field(description="轮廓系数")
    inertia: float = Field(ge=0.0, description="KMeans 簇内平方和")
    n_iter: int = Field(ge=1, description="KMeans 实际迭代次数")
    explained_variance_ratio: list[float] = Field(description="PCA 两个主成分解释方差比例")
    cluster_sizes: list[int] = Field(description="每个簇的样本数")
    points: list[ClusterPoint] = Field(description="每个样本的二维坐标与聚类标签")
    centers: list[ClusterCenter] = Field(description="每个簇的中心")
    uses_true_labels: bool = Field(description="聚类训练是否使用真实标签")
