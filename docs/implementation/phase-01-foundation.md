# Phase 01 - Foundation

## Plan

### 1. 本阶段目标

完成项目基础设施起盘，使系统具备最小可运行工程能力：

- `frontend/` 与 `backend/` 目录结构建立完成
- FastAPI 后端可启动并返回基础健康检查
- React 前端可启动并展示基础页面
- `docker-compose.yml`、环境变量样例、基础 README 建立完成
- 为后续 PostgreSQL、ChromaDB、鉴权、Alembic 和 Agent Runtime 预留清晰结构

本阶段完成后，项目 owner 应该能把前后端服务跑起来，并确认工程骨架已经搭好。

### 2. 设计思路

- 先搭骨架，不提前实现后续业务逻辑。
- 后端采用文档建议的分层目录，但只保留 `Phase 1` 需要的最小运行代码。
- 前端先建立 Vite + React + TypeScript 基础页面，不做候选商品表或复杂交互。
- Docker 先保障本地开发与后续扩展的结构清晰，不在本阶段追求完整部署细节。
- 所有外部能力都先留接口和占位，不接入真实 Provider。

### 3. 预计新增/修改文件

- `backend/pyproject.toml`
  定义后端依赖、Python 项目元数据和开发运行入口。

- `backend/app/main.py`
  FastAPI 应用入口，提供最基础的应用创建与健康检查路由。

- `backend/app/core/config.py`
  集中管理环境变量与配置读取，为后续数据库、鉴权、Provider 配置预留入口。

- `backend/app/api/health.py`
  定义最小健康检查接口，作为后端启动验收路径。

- `backend/app/api/__init__.py`
  使 API 目录具备清晰包结构。

- `backend/app/core/__init__.py`
  使 core 目录具备清晰包结构。

- `backend/app/__init__.py`
  使 `app` 成为 Python package。

- `backend/.env.example`
  提供本地开发所需环境变量样例。

- `frontend/package.json`
  定义前端依赖和运行脚本。

- `frontend/tsconfig.json`
  配置 TypeScript 编译行为。

- `frontend/vite.config.ts`
  定义 Vite 基础配置。

- `frontend/index.html`
  前端入口 HTML。

- `frontend/src/main.tsx`
  React 应用挂载入口。

- `frontend/src/App.tsx`
  最小首页组件，用于展示项目已成功启动。

- `frontend/src/styles.css`
  提供基础页面样式，保持可读性和后续扩展空间。

- `docker-compose.yml`
  定义基础本地编排结构，先以开发友好的前后端服务为主。

- `README.md`
  说明项目目标、目录结构、运行方式和 Phase 1 验收步骤。

- `docs/implementation/phase-01-foundation.md`
  记录本阶段计划与结果。

- `docs/learning/phase-01-learning.md`
  本阶段完成后补充的 owner 学习文档。

### 4. 执行步骤

#### Step 1. 建立后端基础目录和最小 FastAPI 应用

改动：
- 创建 `backend/` 项目结构
- 增加 FastAPI 入口、配置模块、健康检查接口

验收：
- 能执行后端启动命令
- 浏览器或命令行可访问健康检查接口并返回成功响应

#### Step 2. 建立前端基础目录和最小 React 页面

改动：
- 创建 `frontend/` 项目结构
- 建立最小 React + TypeScript + Vite 页面

验收：
- 能执行前端启动命令
- 浏览器能看到基础启动页面

#### Step 3. 增加环境变量样例和项目运行说明

改动：
- 添加 `.env.example`
- 补充 `README.md`

验收：
- owner 可以按 README 完成本地启动
- README 中的命令与实际工程一致

#### Step 4. 增加基础 Docker 编排文件

改动：
- 创建 `docker-compose.yml`
- 明确前后端基础服务结构

验收：
- 编排文件语法正确
- 至少能通过配置检查，后续可作为 Phase 2 扩展基础

#### Step 5. 完成本阶段文档与提交记录

改动：
- 更新本文件的 `Result`
- 新增 `docs/learning/phase-01-learning.md`
- 提交清晰 git commit

验收：
- owner 能从文档中看懂本阶段做了什么
- commit message 能体现本阶段目标

### 5. 验收标准

计划使用如下命令进行验收：

- 后端启动：`cd backend && uv run uvicorn app.main:app --reload`
- 后端健康检查：访问 `GET /health`，应返回成功状态
- 前端启动：`cd frontend && npm run dev`
- Docker 配置检查：`docker compose config`

通过标准：

- 后端能成功启动且健康检查可访问
- 前端能成功启动且页面可访问
- README 的运行步骤可复现
- Docker Compose 配置检查通过

### 6. 本阶段边界

本阶段不做：

- 不接入 PostgreSQL
- 不接入 ChromaDB
- 不实现访问密码登录
- 不实现 Alembic 迁移
- 不实现任何 Agent Runtime、Tool Registry、Harness、Trace
- 不实现研究任务 API
- 不实现前端复杂页面和业务交互

### 7. Owner Learning Card

#### 本阶段最重要的概念

- 前后端项目骨架
- 应用入口文件
- 本地运行脚本
- 环境变量与配置入口

#### 最重要的调用路径

- 前端启动命令 -> Vite -> `frontend/src/main.tsx` -> `frontend/src/App.tsx`
- 后端启动命令 -> `backend/app/main.py` -> FastAPI app -> `GET /health`

#### 作为 owner 必须能回答的几个问题

- 前端和后端代码分别放在哪里？
- 哪个文件是后端启动入口？
- 哪个文件是前端页面入口？
- 当前阶段如何验证项目已经跑起来？

#### 这一阶段和整个系统的关系

这一阶段不实现业务功能，只建立整个系统的可运行骨架。后续所有数据库、鉴权、Agent、报告流程，都会长在这一层基础设施之上。

## Result

### 1. 实际新增/修改文件

- `backend/pyproject.toml`
- `backend/.env.example`
- `backend/app/__init__.py`
- `backend/app/api/__init__.py`
- `backend/app/core/__init__.py`
- `backend/app/core/config.py`
- `backend/app/api/health.py`
- `backend/app/main.py`
- `backend/tests/test_health.py`
- `frontend/package.json`
- `frontend/package-lock.json`
- `frontend/tsconfig.json`
- `frontend/vite.config.ts`
- `frontend/index.html`
- `frontend/src/main.tsx`
- `frontend/src/App.tsx`
- `frontend/src/styles.css`
- `docker-compose.yml`
- `README.md`
- `docs/learning/phase-01-learning.md`
- `.gitignore`

### 2. 每个文件职责

- `backend/pyproject.toml`
  定义后端依赖、开发依赖和 Python 包构建配置。

- `backend/.env.example`
  提供后端基础环境变量样例。

- `backend/app/main.py`
  创建 FastAPI 应用并注册健康检查路由。

- `backend/app/api/health.py`
  提供 `/health` 验收接口。

- `backend/app/core/config.py`
  统一读取应用配置。

- `backend/tests/test_health.py`
  验证健康检查接口返回结构。

- `frontend/package.json`
  定义前端依赖和 `dev/build/preview` 脚本。

- `frontend/package-lock.json`
  锁定前端依赖版本。

- `frontend/vite.config.ts`
  定义前端开发服务器配置。

- `frontend/index.html`
  前端页面宿主 HTML。

- `frontend/src/main.tsx`
  React 挂载入口。

- `frontend/src/App.tsx`
  Phase 1 基础首页。

- `frontend/src/styles.css`
  Phase 1 页面样式。

- `docker-compose.yml`
  提供前后端本地编排骨架。

- `README.md`
  说明项目结构、运行方式和验证方式。

- `docs/learning/phase-01-learning.md`
  帮助 owner 理解本阶段技术结构和调用路径。

- `.gitignore`
  避免提交依赖目录、构建产物和 Python 缓存。

### 3. 实际运行命令

- 后端依赖安装：
  `C:\Users\a1882\AppData\Roaming\Python\Python311\Scripts\uv.exe sync --extra dev`

- 后端测试：
  `d:\agent-ecommercial\backend\.venv\Scripts\python.exe -m pytest`

- 后端健康检查验证：
  `d:\agent-ecommercial\backend\.venv\Scripts\python.exe -c "from fastapi.testclient import TestClient; from app.main import app; response = TestClient(app).get('/health'); print(response.status_code); print(response.json())"`

- 前端依赖安装：
  `C:\Program Files\nodejs\npm.cmd install`

- 前端构建验证：
  `C:\Program Files\nodejs\npm.cmd run build`

- Docker Compose 配置检查：
  `docker compose config`

### 4. 测试结果

- 后端测试：通过
  `1 passed`

- 后端健康检查：通过
  返回 `200`，响应内容包含 `status=ok`

- 前端构建：通过
  `vite build` 成功生成 `dist/`

- Docker Compose 配置检查：通过
  `docker compose config` 成功输出编排结果

### 5. commit hash 和 commit message

- `f9c82a8`
- `feat: scaffold phase 1 project foundation`

### 6. 遗留问题

- 当前机器的 `git` 存在 `safe.directory` 限制，提交前需要处理。
- 当前 PowerShell 会话没有自动刷新 `Node.js` PATH，因此运行前端命令时使用了显式路径。
- 根目录下的 `architecture_dev_doc.pdf` 和 `prepared/` 文档资料目前保留在工作区，但未纳入本次工程提交。
