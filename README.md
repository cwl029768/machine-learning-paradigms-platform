# 机器学习三范式交互式演示平台

Machine Learning Paradigms Interactive Platform

一个用于机器学习课程结课展示的全栈项目：把监督学习、无监督学习和强化学习三类基础模型部署到 Vue 3 前端与 FastAPI 后端，支持现场调参、真实训练和结果可视化。

> 仓库地址：<https://github.com/cwl029768/machine-learning-paradigms-platform>
>
> **注意：GitHub 页面只展示源码、文档和截图，不会自动运行项目。**  
> 要在浏览器里操作三个模型，必须按下面的“环境要求”和“快速启动”在本地启动前后端；当前项目没有配置在线 Demo。

## 三种范式

| 范式 | 模型 | 任务 | 交互 |
|---|---|---|---|
| 监督学习 | Logistic Regression | Iris 鸢尾花三分类 | 输入四个特征，查看类别、置信度、概率、Accuracy/F1、混淆矩阵 |
| 无监督学习 | K-Means + PCA | Iris 聚类 | 调整 K，查看 PCA 散点图、轮廓系数、聚类中心 |
| 强化学习 | Q-Learning | 10×10 GridWorld 寻路 | 调整训练轮数、学习率、折扣因子、探索率，查看奖励曲线和路径 |

每个模块都配有独立的“算法原理”教学区：公式、示意图、指标解释和参数含义，与下方真实实验区对应，方便课程展示时先讲原理、再做实验。

## 界面预览

| 首页 | 监督学习 |
|---|---|
| ![首页](docs/screenshots/home.png) | ![监督学习](docs/screenshots/supervised.png) |

| 无监督学习 | 强化学习 |
|---|---|
| ![无监督学习](docs/screenshots/unsupervised.png) | ![强化学习](docs/screenshots/reinforcement.png) |

## 技术栈

- 前端：Vue 3、Vite、Element Plus、ECharts、Axios
- 后端：Python 3.12、FastAPI、scikit-learn、NumPy、Pandas
- 运行环境：普通 CPU，无需 GPU

## 环境要求

| 要求 | 说明 |
|---|---|
| 操作系统 | Windows 10/11 x64 可直接使用 `.cmd` 脚本；macOS/Linux 需要手动命令 |
| Python | Python 3.12 x64，且 Windows 下能使用 `py -3.12` |
| Node.js | Node.js 18+，推荐 Node.js 20 LTS 和 npm |
| 浏览器 | Chrome、Edge、Firefox 等现代浏览器 |
| 网络 | 第一次安装 Python/npm 依赖需要联网；安装完成后运行模型不需要联网 |
| 端口 | 后端 `8000`、前端 `5173` 没有被占用 |

检查环境：

```powershell
py -3.12 --version
node --version
npm --version
```

## 项目结构

```text
├─ backend/                 # FastAPI 与三个真实模型
│  ├─ app/
│  │  ├─ api/               # 路由与依赖
│  │  ├─ schemas/           # Pydantic 请求/响应
│  │  ├─ services/          # 监督/无监督/GridWorld/Q-Learning
│  │  └─ main.py
│  ├─ tests/                # 39 项 pytest（含独立复算验收）
│  └─ requirements*.txt
├─ frontend/                # Vue 3 + Vite
│  ├─ src/
│  │  ├─ api/               # Axios 统一请求层
│  │  ├─ components/        # 图表、表单、网格、指标组件
│  │  ├─ views/             # 首页与三个模型页面
│  │  └─ assets/styles/     # 统一视觉变量
│  └─ package.json
├─ docs/
│  ├─ api.md                # 接口与真实响应示例
│  └─ examples/             # 实际运行保存的 JSON
├─ scripts/                 # 安装、启动、冒烟测试脚本
└─ README.md
```

## 快速启动

### 0. 获取代码

```powershell
git clone https://github.com/cwl029768/machine-learning-paradigms-platform.git
cd machine-learning-paradigms-platform
```

也可以在 GitHub 页面点击 **Code → Download ZIP**，解压后进入项目根目录。

### 1. 安装后端（Windows，第一次）

在项目根目录执行：

```powershell
.\scripts\setup-backend.cmd
```

如果 PyPI 直连超时，可使用镜像：

```powershell
.\scripts\setup-backend.cmd -IndexUrl http://mirrors.aliyun.com/pypi/simple/
```

### 2. 安装前端（Windows，第一次）

```powershell
.\scripts\setup-frontend.cmd
```

如果 npm 下载很慢，可以使用镜像：

```powershell
.\scripts\setup-frontend.cmd -Registry https://registry.npmmirror.com
```

### 3. 启动前后端（Windows）

最简单的方式：

```powershell
.\scripts\start-all.cmd
```

也可以分别在两个终端启动：

```powershell
.\scripts\start-backend.ps1
.\scripts\start-frontend.ps1
```

### 4. 访问

- 前端：<http://127.0.0.1:5173>
- Swagger：<http://127.0.0.1:8000/docs>
- 健康检查：<http://127.0.0.1:8000/api/health>

Vite 会把 `/api` 代理到 `http://127.0.0.1:8000`，开发环境不需要手动改 API 地址。

> 不要直接双击 `frontend/index.html`。页面需要通过 Vite 启动，并且需要后端提供 API。

## macOS / Linux 手动启动

`.cmd` / `.ps1` 脚本是 Windows 专用的。macOS/Linux 请在两个终端手动执行：

```bash
# 终端 1：后端
cd backend
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

```bash
# 终端 2：前端
cd frontend
npm install
npm run dev
```

如果系统里的 Python 3.12 命令不是 `python3.12`，请改成实际可用的 `python3` 或虚拟环境路径。

> 以上是**本地演示部署**。仓库没有配置公网服务器、Docker 或 GitHub Pages 在线 Demo。  
> 如果需要让别人通过公网 URL 访问，需要另行部署 FastAPI 和前端构建产物，并配置后端 CORS 与前端 `VITE_API_BASE_URL`。

## 后端接口

| 方法 | 路径 | 说明 |
|---|---|---|
| GET | `/api/health` | 健康检查与模型就绪状态 |
| GET | `/api/supervised/metrics` | 监督模型真实测试指标 |
| POST | `/api/supervised/predict` | 四特征预测 |
| GET | `/api/unsupervised/info` | 无监督数据与 K 范围 |
| POST | `/api/unsupervised/cluster` | KMeans + PCA + 轮廓系数 |
| GET | `/api/rl/environment` | GridWorld 环境 |
| POST | `/api/rl/train` | Q-Learning 训练与路径 |

统一响应结构：

```json
{"code": 0, "message": "success", "data": {}}
```

参数错误返回 HTTP 422，未知路由返回 404，未处理异常返回 500。完整字段、请求和真实响应示例见 [docs/api.md](docs/api.md)。

## 实际验证结果

### 后端

- pytest：`39 passed`
- `pip check`：无依赖冲突
- Swagger `/docs` 与 `/openapi.json`：HTTP 200
- CORS 预检：允许 `http://localhost:5173`
- 端到端冒烟脚本：`SMOKE TEST PASSED`

实际模型结果：

| 项目 | 结果 |
|---|---|
| 监督测试集 Accuracy | `0.9333333333333333` |
| 混淆矩阵 | `[[10,0,0],[0,9,1],[0,1,9]]` |
| K=3 轮廓系数 | `0.45994823920518646` |
| K=3 聚类大小 | `[53, 50, 47]` |
| PCA 解释方差 | `[0.7296, 0.2285]` |
| Q-Learning 1500 轮 | 成功，32 步，训练成功率 `97.7%` |
| Q-Learning 3000 轮 | 成功，32 步，约 1.09 秒 |

### 前端

浏览器实际验证：

- 首页和四个路由正常渲染，API 状态显示“API 在线”。
- 监督学习页加载真实指标；点击预测调用后端，返回 `setosa`，置信度约 `96.9%`，概率图正常渲染。
- 无监督学习页默认 K=3 自动聚类；手动改为 K=5 后重新运行，轮廓系数从 `0.4599` 变为 `0.3459`，散点图和中心表同步更新。
- 强化学习页使用默认参数训练成功，32 步，路径回放、奖励曲线、成功率指标正常。
- 前端生产构建成功：`vite build`。

## 常见问题

### 页面显示“API 离线”

确认后端已启动，并访问：

```text
http://127.0.0.1:8000/api/health
```

如果后端未启动，先运行：

```powershell
.\scripts\start-backend.cmd
```

### `py -3.12` 找不到

说明系统没有安装 Python 3.12 或没有安装 Python Launcher。请安装 Python 3.12 x64，并确认命令行可执行 `py -3.12 --version`。也可以按“macOS / Linux 手动启动”的方式改用实际 Python 路径。

### 8000 或 5173 端口被占用

先关闭占用端口的进程，再启动项目。前端配置了 `strictPort: true`，不会自动换端口。

### 依赖安装失败

第一次安装需要访问 PyPI 和 npm registry。可以按“快速启动”中的镜像参数重试。

## 测试

后端单元/接口测试：

```powershell
cd backend
.\.venv\Scripts\python.exe -m pytest -q
```

后端端到端冒烟测试（需先启动后端）：

```powershell
.\scripts\smoke-test.cmd
```

前端构建检查：

```powershell
cd frontend
npm.cmd run build
```

## 设计说明

- 三个模型都由后端真实训练；前端不包含模型算法，也不使用模拟数据。
- 监督模型在 FastAPI 启动时训练一次并缓存；测试集只用于评价。
- 无监督模块只读取 Iris 特征，不读取真实标签；响应中包含 `uses_true_labels: false`。
- Q-Learning 每个 episode 最多 200 步，固定随机种子 42，最终路径由 Q 表贪心策略生成。
- 前端使用统一设计变量、卡片、指标和 ECharts 组件，内容宽度 1200px，较小屏幕自动堆叠。
- 项目不引入数据库、登录鉴权、Docker、任务队列或 GPU 依赖。

## 文档

- [后端说明](backend/README.md)
- [前端说明](frontend/README.md)
- [API 文档](docs/api.md)
- [运行演示说明](docs/demo.md)
- [完整测试报告](docs/test-report.md)
- [真实响应示例](docs/examples)
