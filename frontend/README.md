# 机器学习三范式演示平台 — 前端

Vue 3 + Vite + Element Plus + ECharts + Axios 实现的交互式前端。所有模型结果都来自 FastAPI 后端，前端不包含模型算法，也不使用模拟结果。

## 页面

| 路由 | 页面 | 后端接口 |
|---|---|---|
| `/` | 平台首页 | `GET /api/health` |
| `/supervised` | 监督学习 · Iris 分类 | `GET /api/supervised/metrics`、`POST /api/supervised/predict` |
| `/unsupervised` | 无监督学习 · KMeans + PCA | `GET /api/unsupervised/info`、`POST /api/unsupervised/cluster` |
| `/reinforcement` | 强化学习 · Q-Learning | `GET /api/rl/environment`、`POST /api/rl/train` |

## 技术结构

```text
frontend/src/
├─ api/                 # Axios 实例与按模型拆分的 API
├─ assets/styles/       # 设计变量与全局样式
├─ components/
│  ├─ charts/           # BaseChart：ECharts 生命周期管理
│  ├─ common/           # 导航、Hero、卡片、指标、空状态
│  ├─ supervised/       # 原理区、输入表单、概率图、指标、混淆矩阵
│  ├─ unsupervised/     # 原理区、K 控制、散点图、聚类摘要、中心表
│  └─ reinforcement/    # 原理区、参数表单、网格、奖励曲线、结果摘要
├─ composables/         # useAsyncTask：统一 loading/error
├─ router/
├─ utils/
└─ views/
```

## 启动

先确保后端运行在 `http://127.0.0.1:8000`，然后在项目根目录执行：

```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```

打开 <http://127.0.0.1:5173>。

也可以使用项目脚本：

```powershell
.\scripts\setup-frontend.cmd
.\scripts\start-frontend.cmd
```

Vite 已配置 `/api` 代理到 `http://127.0.0.1:8000`。如果前端需要直接请求后端，可复制 `.env.example` 为 `.env` 并设置：

```text
VITE_API_BASE_URL=http://127.0.0.1:8000/api
```

## 构建

```powershell
cd frontend
npm.cmd run build
```

本次实际构建成功，产物在 `frontend/dist`。

## 统一请求与错误处理

- `src/api/http.js` 创建唯一 Axios 实例，响应拦截器解包 `{ code, message, data }`。
- 后端业务错误、HTTP 错误、超时和连接失败都会转换成可读的 `ApiError`。
- 页面统一通过 `useAsyncTask` 管理 loading 和错误，错误在对应卡片中展示。
- 参数输入使用 Element Plus 表单与后端限制双重校验。

## 本次实际验证

- 首页与四个路由正常渲染，API 状态显示“API 在线”。
- 三个模型页均新增算法原理区：监督学习含 Softmax / Sigmoid 曲线与四个指标公式；无监督学习含欧氏距离、中心更新、K 值影响和轮廓系数；强化学习含五要素、Agent–Environment 循环和 Q-Learning 更新公式。
- 1024px 和 768px 宽度下原理区自动切换为单栏/双栏布局，无横向溢出。
- 监督学习：
  - 指标成功加载：Accuracy `93.3%`，混淆矩阵 `[[10,0,0],[0,9,1],[0,1,9]]`。
  - 点击预测调用后端，返回 `setosa`，置信度 `96.9%`，三类概率图正常渲染。
- 无监督学习：
  - 默认 K=3 自动聚类；手动改为 K=5 后按钮状态变为“参数已变化”，重新运行后轮廓系数从 `0.4599` 变为 `0.3459`，散点图与中心表同步更新。
- 强化学习：
  - 默认参数训练成功，32 步，训练成功率 `97.7%`，奖励曲线与最终路径正常显示。
  - 路径回放按钮可推进智能体位置，支持暂停和回到起点。
- 异常与恢复：
  - 停止 FastAPI 后刷新页面，显示明确的“后端服务不可用”提示和“重新加载”按钮，不白屏。
  - 重启后端并点击重试后指标恢复，顶部“API 在线”立即同步。
- 后端验收测试：`39 passed`，包含独立 scikit-learn 复算、无标签泄漏检查、Q-Learning 路径无循环与奖励重放。
- 生产构建：`vite build` 成功；Element Plus 与 ECharts 已拆分为独立 vendor chunk。

## 说明

- 前端不计算 Logistic Regression、KMeans、PCA 或 Q-Learning 的结果。
- 所有数值、图表、路径与指标都来自后端 JSON 响应。
- ECharts 实例由 `BaseChart.vue` 统一创建、监听尺寸变化并在卸载时销毁。
- 页面在 1200px 内容宽度下布局；较小屏幕下两栏和侧栏会自动堆叠。
