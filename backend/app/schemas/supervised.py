"""监督学习接口的请求与响应结构。"""

from __future__ import annotations

from pydantic import BaseModel, Field


class IrisFeatures(BaseModel):
    """Iris 的四个数值特征，单位为厘米。"""

    sepal_length: float = Field(..., ge=0.0, le=30.0, description="花萼长度 (cm)")
    sepal_width: float = Field(..., ge=0.0, le=30.0, description="花萼宽度 (cm)")
    petal_length: float = Field(..., ge=0.0, le=30.0, description="花瓣长度 (cm)")
    petal_width: float = Field(..., ge=0.0, le=30.0, description="花瓣宽度 (cm)")


class PredictRequest(IrisFeatures):
    """预测请求。"""


class ClassProbability(BaseModel):
    class_id: int = Field(description="类别编号")
    label: str = Field(description="类别名称")
    probability: float = Field(ge=0.0, le=1.0, description="预测概率")


class PredictResponse(BaseModel):
    predicted_class: int = Field(description="预测类别编号")
    predicted_label: str = Field(description="预测类别名称")
    confidence: float = Field(ge=0.0, le=1.0, description="最高类别概率")
    probabilities: list[ClassProbability] = Field(description="三个类别的预测概率")
    input: IrisFeatures = Field(description="原样回显的输入特征")


class FeatureRange(BaseModel):
    name: str = Field(description="特征字段名")
    label: str = Field(description="特征中文名")
    min: float = Field(description="训练集最小值")
    max: float = Field(description="训练集最大值")
    mean: float = Field(description="训练集均值")


class DatasetInfo(BaseModel):
    name: str = Field(description="数据集名称")
    n_samples: int = Field(description="样本总数")
    n_features: int = Field(description="特征数")
    feature_names: list[str] = Field(description="特征字段名列表")
    feature_labels: list[str] = Field(description="特征中文名列表")
    class_names: list[str] = Field(description="类别名称列表")


class ModelInfo(BaseModel):
    algorithm: str = Field(description="模型算法")
    scaler: str = Field(description="标准化方法")
    max_iter: int = Field(description="逻辑回归最大迭代次数")
    random_state: int = Field(description="随机种子")


class SplitInfo(BaseModel):
    train_size: int = Field(description="训练集样本数")
    test_size: int = Field(description="测试集样本数")
    test_ratio: float = Field(ge=0.0, le=1.0, description="测试集比例")
    random_state: int = Field(description="划分随机种子")
    stratified: bool = Field(description="是否分层抽样")


class ClassMetric(BaseModel):
    class_id: int = Field(description="类别编号")
    label: str = Field(description="类别名称")
    precision: float = Field(ge=0.0, le=1.0, description="该类别的精确率")
    recall: float = Field(ge=0.0, le=1.0, description="该类别的召回率")
    f1: float = Field(ge=0.0, le=1.0, description="该类别的 F1")
    support: int = Field(ge=0, description="测试集中该类别的样本数")


class ClassificationMetrics(BaseModel):
    accuracy: float = Field(ge=0.0, le=1.0, description="测试集准确率")
    macro_precision: float = Field(ge=0.0, le=1.0, description="宏平均精确率")
    macro_recall: float = Field(ge=0.0, le=1.0, description="宏平均召回率")
    macro_f1: float = Field(ge=0.0, le=1.0, description="宏平均 F1")
    confusion_matrix: list[list[int]] = Field(description="3x3 混淆矩阵，行真实、列预测")
    per_class: list[ClassMetric] = Field(description="每个类别的详细指标")
    test_samples: int = Field(ge=0, description="测试集样本数")


class SamplePreset(BaseModel):
    class_id: int = Field(description="该示例的真实类别编号")
    label: str = Field(description="该示例的真实类别名称")
    features: IrisFeatures = Field(description="来自训练集的真实样本")


class SupervisedMetricsResponse(BaseModel):
    dataset: DatasetInfo = Field(description="数据集信息")
    split: SplitInfo = Field(description="训练/测试集划分信息")
    model: ModelInfo = Field(description="模型配置")
    metrics: ClassificationMetrics = Field(description="真实测试集指标")
    feature_ranges: list[FeatureRange] = Field(description="训练集特征范围")
    sample_presets: list[SamplePreset] = Field(description="每个类别的一条真实训练样本")
