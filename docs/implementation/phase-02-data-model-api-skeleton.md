# Phase 02 - Data Model And API Skeleton

## Plan

### 1. 本阶段目标

完成 `Phase 2` 的后端数据层和 API 骨架，使系统具备最小“研究任务创建与状态查询”能力：

- 接入真实 `PostgreSQL`
- 建立 `SQLAlchemy 2.0` 与数据库会话管理
- 建立 `Alembic` 迁移基础
- 实现 `research_jobs` 与 `agent_trace_steps` 两个核心表的首版模型
- 建立对应的 `Pydantic` schema
- 实现研究任务状态机的最小版本
- 提供基础 API：
  - `POST /research/start`
  - `GET /research/{job_id}/status`
- 提供最小 trace mock 保存能力

本阶段完成后，owner 应该能创建一个 research job，拿到 `job_id`，并通过状态接口查到任务状态和 mock trace。

### 2. 设计思路

- 本阶段先做“后端闭环”，不扩展前端复杂交互。
- 直接使用 `PostgreSQL`，避免后续从轻量数据库迁移时重复改模型、迁移和测试。
- 数据模型先只覆盖 `Phase 2` 必需部分，不提前实现商品表、报告表、记忆表的完整业务逻辑。
- API 只做文档要求的最小闭环：创建 job、查询状态、保存 trace mock。
- 异步任务先用最小可运行方式实现任务状态流转，不提前引入复杂队列系统。
- 迁移、模型、schema、service、api 分层保持清楚，为 `Phase 3` 的 ReAct Runner 接入预留边界。

### 3. 预计新增/修改文件

- `backend/pyproject.toml`
  增加 `SQLAlchemy`、`Alembic`、`psycopg` 和测试相关依赖。

- `backend/.env.example`
  增加数据库连接相关配置。

- `backend/app/core/config.py`
  增加数据库 URL 和运行环境配置读取。

- `backend/app/db/base.py`
  聚合 SQLAlchemy 模型元数据，供 Alembic 和应用使用。

- `backend/app/db/session.py`
  定义数据库 engine、sessionmaker 和依赖注入接口。

- `backend/app/models/research_job.py`
  定义 `research_jobs` 表模型和状态字段。

- `backend/app/models/agent_trace_step.py`
  定义 `agent_trace_steps` 表模型。

- `backend/app/models/__init__.py`
  聚合模型导入，确保迁移与 metadata 注册完整。

- `backend/app/schemas/research.py`
  定义 research job 创建与状态返回 schema。

- `backend/app/schemas/agent.py`
  定义 trace step 返回 schema。

- `backend/app/schemas/__init__.py`
  聚合 schema 模块。

- `backend/app/services/research_service.py`
  实现创建 research job、保存 mock trace、查询状态的核心服务逻辑。

- `backend/app/services/__init__.py`
  聚合 service 模块。

- `backend/app/api/research.py`
  暴露研究任务创建和状态查询接口。

- `backend/app/main.py`
  注册 research 路由，并保留 health 路由。

- `backend/app/api/__init__.py`
  如有需要，补充 API 包结构说明。

- `backend/app/models/enums.py`
  定义 research job 状态枚举和 error type 枚举，避免散落字符串。

- `backend/alembic.ini`
  Alembic 基础配置文件。

- `backend/alembic/env.py`
  配置 Alembic 与 SQLAlchemy metadata 连接。

- `backend/alembic/versions/<revision>_create_research_job_and_trace_tables.py`
  初始化迁移文件，创建 `research_jobs` 和 `agent_trace_steps`。

- `backend/tests/test_health.py`
  如有必要，轻微调整以适配应用结构变化。

- `backend/tests/test_research_api.py`
  覆盖创建 job、查询状态、返回 trace 的接口测试。

- `backend/tests/conftest.py`
  提供测试数据库、session override 和公共 fixture。

- `docker-compose.yml`
  增加 `postgres` 服务，并把后端连接到数据库。

- `README.md`
  更新数据库启动、迁移、测试和 Phase 2 验收命令。

- `docs/implementation/phase-02-data-model-api-skeleton.md`
  记录本阶段计划与结果。

- `docs/learning/phase-02-learning.md`
  本阶段完成后补充的 owner 学习文档。

### 4. 执行步骤

#### Step 1. 增加 PostgreSQL 与后端数据库基础设施

改动：
- 补充数据库依赖
- 增加配置、engine、session、metadata 管理
- 在 `docker-compose.yml` 中加入 `postgres` 服务

验收：
- `postgres` 服务可启动
- 后端可以读取数据库连接配置

#### Step 2. 建立核心模型与 Alembic 迁移

改动：
- 新增 `research_jobs` 和 `agent_trace_steps` 模型
- 配置 Alembic
- 生成并执行首个迁移

验收：
- 迁移命令可成功执行
- 数据库中能看到目标表

#### Step 3. 建立 schema 与 research service

改动：
- 增加请求/响应 schema
- 建立最小状态机
- 实现创建 job、插入 mock trace、查询状态的 service 逻辑

验收：
- service 层可完成一次最小 job 生命周期写入和读取

#### Step 4. 暴露基础 research API

改动：
- 增加 `POST /research/start`
- 增加 `GET /research/{job_id}/status`
- 注册到 FastAPI 主应用

验收：
- 可创建 job 并返回 `job_id`
- 可通过状态接口查到 `status` 和 `trace_steps`

#### Step 5. 增加自动化测试与运行说明

改动：
- 增加 API 测试和测试 fixture
- 更新 README

验收：
- 后端测试通过
- owner 可以按 README 重现启动和验收流程

#### Step 6. 完成本阶段文档与提交记录

改动：
- 更新本文件的 `Result`
- 新增 `docs/learning/phase-02-learning.md`
- 完成清晰 git commit

验收：
- owner 能从文档中看懂模型、API 和调用路径
- commit message 能体现本阶段目标

### 5. 验收标准

计划使用如下命令进行验收：

- 启动数据库：
  `docker compose up -d postgres`

- 执行迁移：
  `cd backend && C:\Users\a1882\AppData\Roaming\Python\Python311\Scripts\uv.exe run alembic upgrade head`

- 运行后端测试：
  `cd backend && d:\agent-ecommercial\backend\.venv\Scripts\python.exe -m pytest`

- 启动后端：
  `cd backend && C:\Users\a1882\AppData\Roaming\Python\Python311\Scripts\uv.exe run uvicorn app.main:app --reload`

- 创建 research job：
  `POST /research/start`

- 查询 research job 状态：
  `GET /research/{job_id}/status`

通过标准：

- PostgreSQL 服务可启动并可连接
- Alembic 迁移成功执行
- `POST /research/start` 返回合法 `job_id`
- `GET /research/{job_id}/status` 返回合法状态与 mock trace
- 后端测试通过

### 6. 本阶段边界

本阶段不做：

- 不实现候选商品表
- 不实现商品快照、报告、反馈、收藏、记忆表的完整业务逻辑
- 不实现真实 Research Agent
- 不实现 ToolRegistry、ToolExecutor、Harness、TraceLogger 的正式版本
- 不实现前端候选商品表页面
- 不接入真实 Provider
- 不实现访问密码登录

### 7. Owner Learning Card

#### 本阶段最重要的概念

- PostgreSQL 在项目里的角色
- SQLAlchemy 模型与数据库表的关系
- Alembic 迁移的作用
- API -> Service -> DB Session 的调用分层
- research job 状态机

#### 最重要的调用路径

- `POST /research/start` -> `research.py` -> `ResearchService` -> `research_jobs` / `agent_trace_steps`
- `GET /research/{job_id}/status` -> `research.py` -> `ResearchService` -> 数据库查询 -> 返回 schema
- `alembic upgrade head` -> `alembic/env.py` -> `app.db.base` -> 模型 metadata -> 建表

#### 作为 owner 必须能回答的几个问题

- 为什么这阶段要直接接 PostgreSQL，而不是继续 mock 数据层？
- 哪些文件定义数据库表？
- 哪些文件定义 API 的输入输出结构？
- 创建 research job 时，数据是经过哪些文件写进数据库的？
- 迁移文件和模型文件分别负责什么？

#### 这一阶段和整个系统的关系

这一阶段把“应用骨架”升级成“有状态的后端系统”。后续 Research Agent、候选表、报告、反馈和 trace 可视化，都会建立在这里定义的表结构、状态机和 API 路径上。

## Result

### 1. 实际新增/修改文件

- `backend/pyproject.toml`
- `backend/.env.example`
- `backend/app/core/config.py`
- `backend/app/main.py`
- `backend/app/api/research.py`
- `backend/app/db/base.py`
- `backend/app/db/session.py`
- `backend/app/models/__init__.py`
- `backend/app/models/enums.py`
- `backend/app/models/research_job.py`
- `backend/app/models/agent_trace_step.py`
- `backend/app/schemas/__init__.py`
- `backend/app/schemas/agent.py`
- `backend/app/schemas/research.py`
- `backend/app/services/__init__.py`
- `backend/app/services/research_service.py`
- `backend/alembic.ini`
- `backend/alembic/env.py`
- `backend/alembic/versions/20260430_01_create_research_job_and_trace_tables.py`
- `backend/tests/conftest.py`
- `backend/tests/test_research_api.py`
- `docker-compose.yml`
- `README.md`
- `docs/learning/phase-02-learning.md`

### 2. 每个文件职责

- `backend/pyproject.toml`
  新增数据库和迁移依赖。

- `backend/.env.example`
  提供本地 PostgreSQL 连接样例，当前项目端口为 `55432`。

- `backend/app/core/config.py`
  统一读取数据库连接字符串和应用配置。

- `backend/app/main.py`
  注册 `research` 路由到 FastAPI。

- `backend/app/api/research.py`
  暴露创建 research job 和查询状态的 HTTP 接口。

- `backend/app/db/base.py`
  定义 SQLAlchemy declarative base。

- `backend/app/db/session.py`
  创建 engine、sessionmaker，并提供 FastAPI 依赖注入入口。

- `backend/app/models/enums.py`
  集中维护 research job 状态和错误类型枚举。

- `backend/app/models/research_job.py`
  定义 `research_jobs` 表模型。

- `backend/app/models/agent_trace_step.py`
  定义 `agent_trace_steps` 表模型。

- `backend/app/schemas/research.py`
  定义 research job 的输入输出 schema。

- `backend/app/schemas/agent.py`
  定义 trace step 返回结构。

- `backend/app/services/research_service.py`
  写入 job、写入 mock trace、查询状态。

- `backend/alembic.ini`
  Alembic 命令入口配置。

- `backend/alembic/env.py`
  连接 Alembic 与项目 metadata。

- `backend/alembic/versions/20260430_01_create_research_job_and_trace_tables.py`
  首个迁移，创建 `research_jobs` 和 `agent_trace_steps`。

- `backend/tests/conftest.py`
  提供测试数据库和依赖覆盖。

- `backend/tests/test_research_api.py`
  覆盖创建 job、查询状态两个核心接口。

- `docker-compose.yml`
  增加 `postgres` 服务，并把宿主机开发端口固定为 `55432`。

- `README.md`
  更新数据库启动、迁移、API 验证命令。

- `docs/learning/phase-02-learning.md`
  记录本阶段最应该掌握的项目阅读路径。

### 3. 实际运行命令

- 安装后端依赖：
  `C:\Users\a1882\AppData\Roaming\Python\Python311\Scripts\uv.exe sync --extra dev`

- 启动 PostgreSQL：
  `docker compose up -d postgres --wait`

- 执行迁移：
  `C:\Users\a1882\AppData\Roaming\Python\Python311\Scripts\uv.exe run alembic upgrade head`

- 运行后端测试：
  `d:\agent-ecommercial\backend\.venv\Scripts\python.exe -m pytest`

- 验证数据库连接：
  连接 `postgresql://postgres:postgres@127.0.0.1:55432/agent_ecommercial`

- 验证真实 API：
  `POST /research/start`
  `GET /research/{job_id}/status`

### 4. 测试结果

- 后端测试：通过
  `3 passed`

- PostgreSQL 连接：通过
  可连接 `127.0.0.1:55432`

- Alembic 迁移：通过
  当前版本为 `20260430_01`

- 真实 API 验证：通过
  `POST /research/start` 返回 `201`
  `GET /research/{job_id}/status` 返回 `200`

### 5. commit hash 和 commit message

- `1fe59c9`
- `feat: add phase 2 research job data skeleton`

### 6. 遗留问题

- 本机 `5432` 和 `5433` 已被其他 PostgreSQL 实例占用，因此项目数据库固定改为 `55432`。
- 根目录资料文件 `architecture_dev_doc.pdf` 和 `prepared/` 仍保留在工作区，但不会混入本阶段工程提交。
