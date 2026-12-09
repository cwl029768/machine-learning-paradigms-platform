# 后端 API 文档

基础地址：`http://127.0.0.1:8000/api`

交互式文档：<http://127.0.0.1:8000/docs>

所有响应使用统一结构：

```json
{
  "code": 0,
  "message": "success",
  "data": {}
}
```

- `code=0` 表示成功；非 0 表示失败。
- HTTP 状态码同时保持语义正确（200、404、422、500）。
- `POST /api/rl/train` 中 `success=false` 仍返回 HTTP 200，因为“训练完成但未找到路径”是有效模型结果。

## 端点总览

| 方法 | 路径 | 说明 |
|---|---|---|
| GET | `/api/health` | 健康检查 |
| GET | `/api/supervised/metrics` | 监督模型真实测试指标 |
| POST | `/api/supervised/predict` | Iris 四特征预测 |
| GET | `/api/unsupervised/info` | 无监督数据与 K 范围 |
| POST | `/api/unsupervised/cluster` | KMeans + PCA + 轮廓系数 |
| GET | `/api/rl/environment` | GridWorld 环境与默认参数 |
| POST | `/api/rl/train` | Q-Learning 训练与路径 |

## 1. 健康检查

### 请求

```http
GET /api/health
```

### 实际响应

```json
{
  "code": 0,
  "message": "success",
  "data": {
    "status": "ok",
    "service": "ml-paradigms-api",
    "version": "1.0.0",
    "supervised_model_ready": true
  }
}
```

完整响应：[health.json](examples/health.json)

## 2. 监督学习指标

### 请求

```http
GET /api/supervised/metrics
```

### 实际响应（节选）

```json
{
  "code": 0,
  "message": "success",
  "data": {
    "dataset": {
      "name": "Iris",
      "n_samples": 150,
      "n_features": 4,
      "feature_names": [
        "sepal_length",
        "sepal_width",
        "petal_length",
        "petal_width"
      ],
      "feature_labels": [
        "花萼长度 (cm)",
        "花萼宽度 (cm)",
        "花瓣长度 (cm)",
        "花瓣宽度 (cm)"
      ],
      "class_names": ["setosa", "versicolor", "virginica"]
    },
    "split": {
      "train_size": 120,
      "test_size": 30,
      "test_ratio": 0.2,
      "random_state": 42,
      "stratified": true
    },
    "model": {
      "algorithm": "LogisticRegression",
      "scaler": "StandardScaler",
      "max_iter": 1000,
      "random_state": 42
    },
    "metrics": {
      "accuracy": 0.9333333333333333,
      "macro_precision": 0.9333333333333332,
      "macro_recall": 0.9333333333333332,
      "macro_f1": 0.9333333333333332,
      "confusion_matrix": [
        [10, 0, 0],
        [0, 9, 1],
        [0, 1, 9]
      ],
      "per_class": [
        {"class_id": 0, "label": "setosa", "precision": 1.0, "recall": 1.0, "f1": 1.0, "support": 10},
        {"class_id": 1, "label": "versicolor", "precision": 0.9, "recall": 0.9, "f1": 0.9, "support": 10},
        {"class_id": 2, "label": "virginica", "precision": 0.9, "recall": 0.9, "f1": 0.9, "support": 10}
      ],
      "test_samples": 30
    },
    "feature_ranges": [
      {"name": "sepal_length", "label": "花萼长度 (cm)", "min": 4.3, "max": 7.9, "mean": 5.841666666666667},
      {"name": "sepal_width", "label": "花萼宽度 (cm)", "min": 2.0, "max": 4.4, "mean": 3.048333333333333},
      {"name": "petal_length", "label": "花瓣长度 (cm)", "min": 1.1, "max": 6.9, "mean": 3.77},
      {"name": "petal_width", "label": "花瓣宽度 (cm)", "min": 0.1, "max": 2.5, "mean": 1.2049999999999998}
    ],
    "sample_presets": [
      {"class_id": 0, "label": "setosa", "features": {"sepal_length": 4.4, "sepal_width": 2.9, "petal_length": 1.4, "petal_width": 0.2}},
      {"class_id": 1, "label": "versicolor", "features": {"sepal_length": 6.8, "sepal_width": 2.8, "petal_length": 4.8, "petal_width": 1.4}},
      {"class_id": 2, "label": "virginica", "features": {"sepal_length": 6.3, "sepal_width": 2.5, "petal_length": 5.0, "petal_width": 1.9}}
    ]
  }
}
```

完整响应：[supervised_metrics.json](examples/supervised_metrics.json)

`sample_presets` 是训练集中每个类别的一条真实样本，优先选择模型在训练集中预测正确的样本，便于前端快捷填充；这不影响测试集指标。

## 3. 监督学习预测

### 请求

```json
POST /api/supervised/predict
Content-Type: application/json

{
  "sepal_length": 4.4,
  "sepal_width": 2.9,
  "petal_length": 1.4,
  "petal_width": 0.2
}
```

四个字段均为必填 float，范围 0–30。

### 实际响应

```json
{
  "code": 0,
  "message": "success",
  "data": {
    "predicted_class": 0,
    "predicted_label": "setosa",
    "confidence": 0.9687082190616995,
    "probabilities": [
      {"class_id": 0, "label": "setosa", "probability": 0.9687082190616995},
      {"class_id": 1, "label": "versicolor", "probability": 0.03129112891294058},
      {"class_id": 2, "label": "virginica", "probability": 6.520253599600249e-07}
    ],
    "input": {
      "sepal_length": 4.4,
      "sepal_width": 2.9,
      "petal_length": 1.4,
      "petal_width": 0.2
    }
  }
}
```

完整响应：[supervised_predict.json](examples/supervised_predict.json)

## 4. 无监督学习信息

### 请求

```http
GET /api/unsupervised/info
```

### 实际响应（节选）

```json
{
  "code": 0,
  "message": "success",
  "data": {
    "dataset": {
      "name": "Iris",
      "n_samples": 150,
      "n_features": 4,
      "feature_names": ["sepal_length", "sepal_width", "petal_length", "petal_width"],
      "feature_labels": ["花萼长度 (cm)", "花萼宽度 (cm)", "花瓣长度 (cm)", "花瓣宽度 (cm)"]
    },
    "algorithm": "KMeans",
    "scaler": "StandardScaler",
    "k_min": 2,
    "k_max": 8,
    "default_k": 3,
    "n_init": 10,
    "random_state": 42,
    "pca_components": 2,
    "uses_true_labels": false
  }
}
```

完整响应：[unsupervised_info.json](examples/unsupervised_info.json)

## 5. 无监督聚类

### 请求

```json
POST /api/unsupervised/cluster
Content-Type: application/json

{"k": 3}
```

`k` 范围 2–8。

### 实际响应（节选）

```json
{
  "code": 0,
  "message": "success",
  "data": {
    "k": 3,
    "n_samples": 150,
    "silhouette_score": 0.45994823920518646,
    "inertia": 139.8204963597497,
    "n_iter": 4,
    "explained_variance_ratio": [0.7296244541329989, 0.22850761786701754],
    "cluster_sizes": [53, 50, 47],
    "uses_true_labels": false,
    "points": [
      {"sample_index": 0, "x": -2.264702808807587, "y": 0.4800265965209889, "cluster": 1},
      {"sample_index": 1, "x": -2.0809611519657665, "y": -0.6741335566053523, "cluster": 1},
      {"sample_index": 2, "x": -2.3642290538902992, "y": -0.3419080238846761, "cluster": 1}
    ],
    "centers": [
      {
        "cluster": 0,
        "x": 0.5726214350030153,
        "y": -0.8072088776157749,
        "original_features": {
          "sepal_length": 5.80188679245283,
          "sepal_width": 2.6735849056603773,
          "petal_length": 4.369811320754717,
          "petal_width": 1.4132075471698113
        },
        "size": 53
      }
    ]
  }
}
```

完整 150 个样本点与 3 个中心：[unsupervised_cluster.json](examples/unsupervised_cluster.json)

聚类模块只导入 `load_features()`，没有读取真实类别标签，因此不存在标签泄漏。

## 6. GridWorld 环境

### 请求

```http
GET /api/rl/environment
```

### 实际响应（节选）

```json
{
  "code": 0,
  "message": "success",
  "data": {
    "width": 10,
    "height": 10,
    "start": [0, 0],
    "goal": [9, 9],
    "obstacles": [[2, 0], [2, 1], [2, 2], [2, 3]],
    "actions": [
      {"id": 0, "name": "up", "delta": [-1, 0]},
      {"id": 1, "name": "right", "delta": [0, 1]},
      {"id": 2, "name": "down", "delta": [1, 0]},
      {"id": 3, "name": "left", "delta": [0, -1]}
    ],
    "rewards": {"step": -1.0, "wall": -5.0, "goal": 100.0},
    "max_steps_per_episode": 200,
    "shortest_path_length": 32,
    "reachable": true,
    "default_params": {
      "episodes": 1500,
      "alpha": 0.1,
      "gamma": 0.95,
      "epsilon": 0.2
    },
    "param_limits": {
      "episodes": [100, 3000],
      "alpha": [0.01, 1.0],
      "gamma": [0.5, 0.999],
      "epsilon": [0.0, 1.0]
    }
  }
}
```

`obstacles` 此处只展示前 4 个，实际共 16 个；完整响应见 [rl_environment.json](examples/rl_environment.json)。

## 7. Q-Learning 训练

### 请求

```json
POST /api/rl/train
Content-Type: application/json

{
  "episodes": 1500,
  "alpha": 0.1,
  "gamma": 0.95,
  "epsilon": 0.2
}
```

所有字段都有默认值；也可以只传部分字段。范围见 `/api/rl/environment`。

### 实际响应（奖励曲线与路径已节选）

```json
{
  "code": 0,
  "message": "success",
  "data": {
    "config": {
      "episodes": 1500,
      "alpha": 0.1,
      "gamma": 0.95,
      "epsilon": 0.2,
      "seed": 42,
      "max_steps_per_episode": 200
    },
    "success": true,
    "steps": 32,
    "total_reward": 69.0,
    "shortest_path_length": 32,
    "training_seconds": 0.6609909999824595,
    "q_table_shape": [100, 4],
    "successful_episodes": 1466,
    "training_success_rate": 0.9773333333333334,
    "reward_history": [-324.0, -280.0, -304.0, -280.0, -248.0, -312.0, -268.0, -240.0, -73.0, -268.0],
    "path": [
      [0, 0], [0, 1], [0, 2], [0, 3], [0, 4],
      [1, 4], [1, 5], [1, 6], [1, 7], [1, 8],
      [2, 8], [3, 8], [3, 7], [3, 6], [3, 5],
      [3, 4], [3, 3], [4, 3], [4, 2], [4, 1],
      [5, 1], [6, 1], [7, 1], [7, 2], [7, 3],
      [7, 4], [8, 4], [8, 5], [8, 6], [9, 6],
      [9, 7], [9, 8], [9, 9]
    ]
  }
}
```

`reward_history` 此处只展示前 10 个，实际长度为 1500；完整奖励曲线与路径见 [rl_train.json](examples/rl_train.json)。

## 8. 统一错误响应

### 参数校验错误

```json
{
  "code": 422,
  "message": "请求参数校验失败",
  "data": {
    "errors": [
      {
        "field": "body.sepal_length",
        "message": "Input should be less than or equal to 30",
        "type": "less_than_equal"
      }
    ]
  }
}
```

完整响应：[validation_error.json](examples/validation_error.json)

### 未知路由

```json
{
  "code": 404,
  "message": "Not Found",
  "data": null
}
```

## CORS

默认允许以下本地前端源：

- `http://localhost:5173`
- `http://127.0.0.1:5173`
- `http://localhost:4173`
- `http://127.0.0.1:4173`

可通过环境变量覆盖：

```powershell
$env:CORS_ORIGINS = "http://localhost:5173,http://127.0.0.1:5173"
```

使用 `OPTIONS` 预检已实际验证，响应包含：

```text
Access-Control-Allow-Origin: http://localhost:5173
```

## 测试状态

- `pytest`：39 项全部通过（含独立复算验收）。
- 真实 HTTP 验证：7 个端点全部正常；Swagger `/docs` 与 `/openapi.json` 返回 200。
- 参数校验：越界输入返回 422。
- 未知路由：返回 404 统一错误结构。
- 最大训练参数 3000：成功，32 步，约 1.09 秒。
