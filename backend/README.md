# 机器学习三范式演示平台 — 后端

FastAPI + scikit-learn + NumPy + Pandas 实现的后端。三个模型均为真实计算，不使用模拟结果。

## 当前状态

- 监督学习、无监督学习、强化学习模块已完成。
- FastAPI 统一响应、Pydantic 校验、全局异常处理、CORS 已完成。
- 39 项 pytest 测试通过（含独立复算与路径无循环验收）。
- 已启动真实服务并用 HTTP 请求验证全部接口。
- 前端尚未开始，后续按项目计划实现。

## 目录结构

```text
backend/
├─ app/
│  ├─ main.py                  # FastAPI 入口、lifespan、CORS、异常处理
│  ├─ core/
│  │  ├─ config.py             # 常量与可复现随机种子
│  │  ├─ exceptions.py         # AppError
│  │  └─ error_handlers.py     # 统一错误 JSON
│  ├─ api/
│  │  ├─ router.py
│  │  ├─ deps.py
│  │  └─ routes/
│  │     ├─ health.py
│  │     ├─ supervised.py
│  │     ├─ unsupervised.py
│  │     └─ reinforcement.py
│  ├─ schemas/                 # Pydantic 请求/响应模型
│  └─ services/
│     ├─ iris_data.py          # Iris 加载（特征/标签分离）
│     ├─ supervised.py         # LogisticRegression Pipeline
│     ├─ unsupervised.py       # KMeans + PCA + Silhouette
│     ├─ gridworld.py          # 10x10 网格环境、BFS
│     └─ q_learning.py         # 表格型 Q-Learning
├─ tests/                      # pytest
├─ requirements.txt
├─ requirements-dev.txt
└─ pytest.ini
```

## 环境要求

- Windows
- Python 3.12（本机为 3.12.3）
- 不需要 GPU

## 安装

在项目根目录执行：

```powershell
py -3.12 -m venv backend\.venv
.\backend\.venv\Scripts\python.exe -m pip install --upgrade pip
.\backend\.venv\Scripts\python.exe -m pip install -r backend\requirements-dev.txt
```

如果访问 PyPI 超时，可使用可用镜像，例如：

```powershell
.\backend\.venv\Scripts\python.exe -m pip install -r backend\requirements-dev.txt `
  -i http://mirrors.aliyun.com/pypi/simple/ --trusted-host mirrors.aliyun.com
```

## 启动

```powershell
cd backend
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

或从项目根目录使用启动脚本：

```powershell
.\scripts\start-backend.cmd
```

- Swagger UI：<http://127.0.0.1:8000/docs>
- ReDoc：<http://127.0.0.1:8000/redoc>
- 健康检查：<http://127.0.0.1:8000/api/health>

启动时会训练监督模型、初始化无监督服务并校验 GridWorld 可达性。

## 测试

```powershell
cd backend
.\.venv\Scripts\python.exe -m pytest -q
```

本次实际运行结果：`39 passed`。

另外可使用端到端冒烟脚本（服务需已启动）：

```powershell
.\scripts\smoke-test.cmd
```

或直接：

```powershell
.\backend\.venv\Scripts\python.exe .\scripts\smoke_test.py
```

如果 PowerShell 提示脚本未签名，可使用 `.cmd` 包装脚本，或显式绕过执行策略：

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\smoke-test.ps1
```

本次实际输出：

```text
SMOKE TEST PASSED
  accuracy       = 0.9333333333333333
  silhouette(K=3)= 0.45994823920518646
  RL success     = True
  RL steps       = 32
  RL train rate  = 0.9773333333333334
```

## 接口

| 方法 | 路径 | 说明 |
|---|---|---|
| GET | `/api/health` | 健康检查、模型就绪状态 |
| GET | `/api/supervised/metrics` | 监督模型真实测试指标 |
| POST | `/api/supervised/predict` | 四特征预测 |
| GET | `/api/unsupervised/info` | 无监督数据与 K 范围 |
| POST | `/api/unsupervised/cluster` | KMeans + PCA + 轮廓系数 |
| GET | `/api/rl/environment` | GridWorld 环境 |
| POST | `/api/rl/train` | Q-Learning 训练与寻路 |

所有成功响应：

```json
{"code": 0, "message": "success", "data": {}}
```

参数错误返回 HTTP 422；未找到返回 404；未处理异常返回 500。错误响应同样使用 `code`、`message`、`data` 三个字段。

## 本次真实验证结果

| 项目 | 实际结果 |
|---|---|
| 监督模型 | Iris 120 训练 / 30 测试 |
| 测试集 Accuracy | 0.9333333333333333 |
| 混淆矩阵 | `[[10,0,0],[0,9,1],[0,1,9]]` |
| K=3 轮廓系数 | 0.45994823920518646 |
| K=3 聚类大小 | `[53, 50, 47]` |
| PCA 解释方差 | `[0.7296244541329989, 0.22850761786701754]` |
| RL 默认 1500 轮 | 成功，32 步，训练成功率 0.9773333333333334 |
| RL 1500 轮耗时 | 约 0.66 秒 |
| RL 3000 轮耗时 | 约 1.09 秒，仍成功，32 步 |
| 固定随机种子 | 42 |

完整真实响应保存在 `docs/examples/`，接口说明见 `docs/api.md`。

## 模型说明

### 监督学习

- `train_test_split(test_size=0.2, random_state=42, stratify=y)`；
- `StandardScaler` 只在训练集上拟合；
- `LogisticRegression(max_iter=1000, random_state=42)`；
- 指标来自 30 条真实留出测试集；
- 预测返回三个类别的 `predict_proba` 概率。

### 无监督学习

- `load_features()` 只返回 Iris 的四个特征，不读取真实标签；
- `StandardScaler` + `KMeans(n_init=10, random_state=42)`；
- `PCA(n_components=2)`；
- 轮廓系数在标准化特征上计算；
- 返回每个样本的 PCA 坐标和聚类编号、每个簇的中心、簇大小；
- 响应中明确包含 `uses_true_labels: false`。

### 强化学习

- 10×10 固定 GridWorld，起点 `(0,0)`，终点 `(9,9)`；
- 16 个障碍物；BFS 验证最短路径为 32 步；
- 动作：上、右、下、左；
- 奖励：普通移动 -1，撞墙 -5，到达终点 +100；
- 每个 episode 最多 200 步；
- 表格型 Q-Learning，固定随机种子 42；
- 返回奖励曲线、最终贪心路径、训练成功率、Q 表形状和真实训练耗时。

## 约束

- 项目定位为本地课程演示，没有登录鉴权。
- 服务端默认只监听 `127.0.0.1`。
- CORS 默认允许本地 Vite 开发地址 `localhost:5173`、`127.0.0.1:5173` 以及预览端口 4173。
- 训练接口为同步 CPU 计算，`episodes` 上限 3000；前端请求超时建议设置为 60 秒。
- `POST /api/rl/train` 即使 `success=false` 也返回 HTTP 200，因为“训练完成但未学会”是有效模型结果。
