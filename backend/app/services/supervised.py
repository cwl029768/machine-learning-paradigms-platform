"""监督学习服务：Iris + StandardScaler + LogisticRegression。"""

from __future__ import annotations

import copy
from typing import Any

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, precision_recall_fscore_support
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from app.core.config import (
    RANDOM_STATE,
    SUPERVISED_MAX_ITER,
    SUPERVISED_TEST_SIZE,
)
from app.services.iris_data import (
    CLASS_NAMES,
    FEATURE_LABELS,
    FEATURE_NAMES,
    load_labeled_data,
)


class SupervisedService:
    """训练一次并缓存模型；测试集只用于评价。

    这样 /metrics 返回的准确率和混淆矩阵与 /predict 使用的模型一致，
    不会出现“指标来自留出集、部署模型却用全量数据重训”的不一致。
    """

    def __init__(self) -> None:
        X, y = load_labeled_data()

        self._feature_names = list(FEATURE_NAMES)
        self._feature_labels = list(FEATURE_LABELS)
        self._class_names = list(CLASS_NAMES)

        self._X_train, self._X_test, self._y_train, self._y_test = train_test_split(
            X,
            y,
            test_size=SUPERVISED_TEST_SIZE,
            random_state=RANDOM_STATE,
            stratify=y,
        )

        self._pipeline = Pipeline(
            steps=[
                ("scaler", StandardScaler()),
                (
                    "classifier",
                    LogisticRegression(
                        max_iter=SUPERVISED_MAX_ITER,
                        random_state=RANDOM_STATE,
                    ),
                ),
            ]
        )
        self._pipeline.fit(self._X_train, self._y_train)

        y_pred = self._pipeline.predict(self._X_test)
        self._metrics = self._build_metrics(y_pred)
        self._feature_ranges = self._build_feature_ranges()
        self._sample_presets = self._build_sample_presets()

    @property
    def accuracy(self) -> float:
        return float(self._metrics["accuracy"])

    def _build_metrics(self, y_pred: Any) -> dict[str, Any]:
        accuracy = float(accuracy_score(self._y_test, y_pred))
        macro_precision, macro_recall, macro_f1, _ = precision_recall_fscore_support(
            self._y_test,
            y_pred,
            average="macro",
            zero_division=0,
        )
        precision, recall, f1, support = precision_recall_fscore_support(
            self._y_test,
            y_pred,
            labels=list(range(len(self._class_names))),
            average=None,
            zero_division=0,
        )
        matrix = confusion_matrix(
            self._y_test,
            y_pred,
            labels=list(range(len(self._class_names))),
        )

        per_class = []
        for class_id, label in enumerate(self._class_names):
            per_class.append(
                {
                    "class_id": class_id,
                    "label": label,
                    "precision": float(precision[class_id]),
                    "recall": float(recall[class_id]),
                    "f1": float(f1[class_id]),
                    "support": int(support[class_id]),
                }
            )

        return {
            "accuracy": accuracy,
            "macro_precision": float(macro_precision),
            "macro_recall": float(macro_recall),
            "macro_f1": float(macro_f1),
            "confusion_matrix": matrix.astype(int).tolist(),
            "per_class": per_class,
            "test_samples": int(len(self._y_test)),
        }

    def _build_feature_ranges(self) -> list[dict[str, Any]]:
        ranges: list[dict[str, Any]] = []
        for name, label in zip(self._feature_names, self._feature_labels):
            series = self._X_train[name]
            ranges.append(
                {
                    "name": name,
                    "label": label,
                    "min": float(series.min()),
                    "max": float(series.max()),
                    "mean": float(series.mean()),
                }
            )
        return ranges

    def _build_sample_presets(self) -> list[dict[str, Any]]:
        """每个类别取一条真实训练样本，优先选择模型预测正确的样本。

        这不会改变指标，只是让前端的快捷填充示例更适合课堂演示；
        测试集指标仍然按真实留出集计算。
        """

        presets: list[dict[str, Any]] = []
        for class_id, label in enumerate(self._class_names):
            subset = self._X_train[self._y_train == class_id]
            if subset.empty:
                raise RuntimeError(f"训练集中缺少类别 {label} 的样本")

            train_predictions = self._pipeline.predict(subset)
            correctly_predicted = subset[train_predictions == class_id]
            row = (
                correctly_predicted.iloc[0]
                if not correctly_predicted.empty
                else subset.iloc[0]
            )
            presets.append(
                {
                    "class_id": class_id,
                    "label": label,
                    "features": {name: float(row[name]) for name in self._feature_names},
                }
            )
        return presets

    def get_metrics(self) -> dict[str, Any]:
        """返回模型信息与真实测试集指标。"""

        return copy.deepcopy(
            {
                "dataset": {
                    "name": "Iris",
                    "n_samples": int(len(self._X_train) + len(self._X_test)),
                    "n_features": len(self._feature_names),
                    "feature_names": self._feature_names,
                    "feature_labels": self._feature_labels,
                    "class_names": self._class_names,
                },
                "split": {
                    "train_size": int(len(self._X_train)),
                    "test_size": int(len(self._X_test)),
                    "test_ratio": float(SUPERVISED_TEST_SIZE),
                    "random_state": RANDOM_STATE,
                    "stratified": True,
                },
                "model": {
                    "algorithm": "LogisticRegression",
                    "scaler": "StandardScaler",
                    "max_iter": SUPERVISED_MAX_ITER,
                    "random_state": RANDOM_STATE,
                },
                "metrics": self._metrics,
                "feature_ranges": self._feature_ranges,
                "sample_presets": self._sample_presets,
            }
        )

    def predict(self, features: dict[str, float]) -> dict[str, Any]:
        """对一条四特征样本进行预测。"""

        row = pd.DataFrame(
            [[float(features[name]) for name in self._feature_names]],
            columns=self._feature_names,
        )
        predicted_class = int(self._pipeline.predict(row)[0])
        raw_probabilities = self._pipeline.predict_proba(row)[0]
        classes = [int(item) for item in self._pipeline.classes_]

        probabilities = [
            {
                "class_id": class_id,
                "label": self._class_names[class_id],
                "probability": float(probability),
            }
            for class_id, probability in zip(classes, raw_probabilities)
        ]
        probabilities.sort(key=lambda item: item["class_id"])

        return {
            "predicted_class": predicted_class,
            "predicted_label": self._class_names[predicted_class],
            "confidence": float(max(raw_probabilities)),
            "probabilities": probabilities,
            "input": {name: float(features[name]) for name in self._feature_names},
        }
