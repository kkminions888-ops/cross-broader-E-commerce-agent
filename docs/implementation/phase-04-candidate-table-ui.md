# Phase 04 - Candidate Table UI

## Plan

### 1. 本阶段目标

完成 `Phase 4` 的候选商品表前后端闭环，使系统具备“Research Agent 产出候选商品后，前端可以真实查看、编辑和确认候选商品表”的能力。

本阶段完成后，系统应新增这些可运行能力：

- 后端有真实的候选商品数据承接结构
- `GET /research/{job_id}/candidates` 可返回候选商品表
- `PATCH /research/{job_id}/candidates` 可保存勾选、删除、编辑、备注、标签等修改
- 前端新增候选商品表页面
- 前端可轮询 job 状态，并在 `waiting_candidate_confirmation` 后展示候选商品表
- 前端支持基础操作：
  - 勾选/取消勾选
  - 删除/恢复候选项
  - 编辑备注
  - 编辑人工标签
- 增加一套可复用的 `demo mock dataset`
- 系统继续使用 mock 数据源，但前后端链路和数据库保存必须是真实的

本阶段的核心不是“接入真实互联网数据”，而是把候选商品确认这段业务流程做成真实系统能力。

### 2. 设计思路

- 保持“系统真实、数据源 mock”的原则。
- 后端新增最小候选商品表模型和 API，确保前端不是纯假页面。
- `Phase 3` 的 mock Research Agent 不再只写 trace 和状态，还要把演示级候选商品数据写入数据库。
- `demo mock dataset` 作为项目资产来维护，不是零散硬编码几条数据。
- 前端优先围绕“查看 + 编辑 + 保存”做最小闭环，不提前实现上传 CSV/XLSX 的完整处理逻辑。
- 手动加链接和上传入口可以先保留最小占位或轻量后端接口骨架，但本阶段重点是候选表主流程。
- 前端继续保持与现有后端 API 对接，不直接调用任何外部 Provider。

### 3. 预计新增/修改文件

- `backend/app/models/product_snapshot.py`
  定义候选商品快照表，对应候选商品表的真实数据库承接。

- `backend/app/models/__init__.py`
  注册新模型，确保 Alembic 和应用 metadata 完整。

- `backend/app/schemas/product.py`
  定义候选商品读取与更新 schema。

- `backend/app/schemas/research.py`
  如有必要，补充候选商品状态展示相关字段。

- `backend/app/services/research_service.py`
  增加获取候选商品、更新候选商品、确认候选数据保存的逻辑。

- `backend/app/api/research.py`
  增加：
  - `GET /research/{job_id}/candidates`
  - `PATCH /research/{job_id}/candidates`

- `backend/app/agent/research_agent.py`
  在 mock agent 运行结束时，将候选商品数据写入数据库。

- `backend/app/providers/mock_provider.py`
  继续保留 mock 决策，同时为 demo dataset 的场景选择提供固定入口。

- `backend/app/providers/demo_dataset.py`
  集中维护演示级 mock dataset，例如童装裤子、女童夏装等候选样本。

- `backend/alembic/versions/<revision>_create_product_snapshots_table.py`
  新增迁移，创建候选商品表。

- `backend/tests/test_research_api.py`
  扩展接口测试，覆盖候选商品查询和更新。

- `backend/tests/test_candidate_api.py`
  覆盖候选表主流程的 API 行为。

- `frontend/package.json`
  增加前端页面实现需要的依赖，例如路由、数据请求或表格相关依赖。

- `frontend/src/main.tsx`
  接入前端路由入口。

- `frontend/src/App.tsx`
  调整为应用壳层，而不只是单页 landing。

- `frontend/src/api/research.ts`
  封装 research job 状态和候选商品 API 请求。

- `frontend/src/types/research.ts`
  定义前端 research job 和 candidate 类型。

- `frontend/src/hooks/useResearchJob.ts`
  封装 job 状态轮询逻辑。

- `frontend/src/hooks/useCandidates.ts`
  封装候选商品表的加载与保存逻辑。

- `frontend/src/components/CandidateTable.tsx`
  实现候选商品表主组件。

- `frontend/src/components/CandidateEditor.tsx`
  实现备注、标签等编辑区域，必要时可合并到主表组件。

- `frontend/src/pages/CandidatesPage.tsx`
  承接候选商品表页面。

- `frontend/src/styles.css`
  扩展样式以支持候选表页面。

- `README.md`
  更新 Phase 4 运行和验收方式。

- `docs/implementation/phase-04-candidate-table-ui.md`
  记录本阶段计划与结果。

- `docs/learning/phase-04-learning.md`
  本阶段完成后补充的 owner 学习文档，重点解释前后端如何通过真实 candidates API 协作。

### 4. 执行步骤

#### Step 1. 增加候选商品表模型与迁移

改动：
- 新增 `product_snapshots` 模型
- 增加 Alembic 迁移

验收：
- 迁移成功执行
- 数据库中出现候选商品表

#### Step 2. 建立 demo mock dataset 并接入 mock Research Agent

改动：
- 增加集中式 demo dataset
- mock Research Agent 在结束时写入候选商品数据

验收：
- 新建 research job 后，数据库中能看到候选商品记录
- 不同演示场景有稳定输出

#### Step 3. 暴露 candidates API

改动：
- 增加 `GET /research/{job_id}/candidates`
- 增加 `PATCH /research/{job_id}/candidates`

验收：
- 可读取候选商品表
- 可保存勾选、删除、备注、标签更新

#### Step 4. 实现前端候选商品表页面

改动：
- 增加页面、组件、类型、请求封装和轮询逻辑
- 页面根据 job 状态展示候选商品表

验收：
- 页面能看到候选数据
- 可执行最小编辑操作并保存

#### Step 5. 完善测试与 README

改动：
- 增加后端 candidates API 测试
- 增加前端构建验证
- 更新 README

验收：
- 后端测试通过
- 前端 build 通过
- owner 可按 README 复现完整流程

#### Step 6. 完成本阶段文档与提交记录

改动：
- 更新本文件 `Result`
- 新增 `docs/learning/phase-04-learning.md`
- 完成清晰 git commit

验收：
- owner 能看懂“候选商品从 mock agent 到前端表格”的调用路径
- commit message 能体现本阶段目标

### 5. 验收标准

计划使用如下命令进行验收：

- 启动数据库：
  `docker compose up -d postgres --wait`

- 执行迁移：
  `cd backend && C:\Users\a1882\AppData\Roaming\Python\Python311\Scripts\uv.exe run alembic upgrade head`

- 运行后端测试：
  `cd backend && d:\agent-ecommercial\backend\.venv\Scripts\python.exe -m pytest`

- 构建前端：
  `cd frontend && C:\Program Files\nodejs\npm.cmd run build`

- 启动后端与前端后：
  - 创建 research job
  - 等待 job 进入 `waiting_candidate_confirmation`
  - 打开候选商品表页面
  - 编辑至少 1 条候选数据并保存
  - 刷新后确认修改仍存在

通过标准：

- 候选商品表数据真实保存在后端数据库
- 前端能真实读取和更新 candidates API
- demo mock dataset 稳定可复现
- 后端测试通过
- 前端构建通过

### 6. 本阶段边界

本阶段不做：

- 不接入真实外部搜索数据
- 不接入真实 LLM
- 不生成最终报告
- 不实现 Report Agent
- 不完整实现 CSV/XLSX 上传解析逻辑
- 不完整实现手动加链接后的真实页面抽取
- 不做复杂筛选、排序、批量操作增强

### 7. Owner Learning Card

#### 本阶段最重要的概念

- 什么叫“系统真实、数据源 mock”
- 候选商品表为什么必须有真实后端 API
- 前端页面如何通过 API 和数据库协作
- demo mock dataset 为什么要作为项目资产维护

#### 最重要的调用路径

- `POST /research/start`
  -> mock Research Agent
  -> 写入 `product_snapshots`
  -> `GET /research/{job_id}/candidates`
  -> 前端候选商品表展示

- 前端编辑候选项
  -> `PATCH /research/{job_id}/candidates`
  -> 后端保存到数据库
  -> 前端刷新后仍能看到修改

#### 作为 owner 必须能回答的几个问题

- 为什么 Phase 4 还不接真实数据源？
- `demo mock dataset` 和“纯前端假数据”有什么区别？
- 候选商品现在是保存在前端内存里，还是保存在数据库里？
- 用户编辑候选备注和标签时，经过了哪些文件？
- 为什么候选商品表 API 必须在这一阶段做出来？

#### 这一阶段和整个系统的关系

这一阶段是从“Agent 能跑”过渡到“用户能真实操作 Agent 产出结果”的关键阶段。完成后，项目第一次具备了真正的人机协作闭环：Agent 生成候选，用户确认候选，系统把确认结果保存下来，为下一阶段报告生成做准备。

## Result

### 1. 实际新增/修改文件

- `backend/app/models/product_snapshot.py`
- `backend/app/models/__init__.py`
- `backend/app/schemas/product.py`
- `backend/app/schemas/__init__.py`
- `backend/app/providers/demo_dataset.py`
- `backend/app/agent/research_agent.py`
- `backend/app/services/research_service.py`
- `backend/app/api/research.py`
- `backend/alembic/versions/20260430_02_create_product_snapshots_table.py`
- `backend/tests/test_candidate_api.py`
- `frontend/package.json`
- `frontend/package-lock.json`
- `frontend/src/types/research.ts`
- `frontend/src/api/research.ts`
- `frontend/src/hooks/useResearchJob.ts`
- `frontend/src/hooks/useCandidates.ts`
- `frontend/src/components/CandidateTable.tsx`
- `frontend/src/pages/CandidatesPage.tsx`
- `frontend/src/App.tsx`
- `frontend/src/main.tsx`
- `frontend/src/styles.css`
- `README.md`
- `docs/implementation/phase-04-candidate-table-ui.md`
- `docs/learning/phase-04-learning.md`

### 2. 每个文件职责

- `backend/app/models/product_snapshot.py`
  定义候选商品真实存储表。

- `backend/app/schemas/product.py`
  定义候选商品列表与更新请求结构。

- `backend/app/providers/demo_dataset.py`
  集中维护演示级 mock 候选数据。

- `backend/app/agent/research_agent.py`
  在 mock agent 结束后，把 demo 候选数据写入数据库。

- `backend/app/services/research_service.py`
  增加候选商品查询和更新逻辑。

- `backend/app/api/research.py`
  暴露 candidates GET/PATCH API。

- `backend/alembic/versions/20260430_02_create_product_snapshots_table.py`
  创建 `product_snapshots` 表。

- `backend/tests/test_candidate_api.py`
  验证候选商品读取和编辑保存。

- `frontend/src/api/research.ts`
  封装前端需要的 research 和 candidates API。

- `frontend/src/hooks/useResearchJob.ts`
  轮询 research job 状态。

- `frontend/src/hooks/useCandidates.ts`
  加载候选商品并保存编辑结果。

- `frontend/src/components/CandidateTable.tsx`
  渲染候选商品卡片和编辑交互。

- `frontend/src/pages/CandidatesPage.tsx`
  串起“启动任务 -> 等待状态 -> 查看候选表 -> 编辑保存”整条页面流。

- `frontend/src/styles.css`
  扩展 Phase 4 页面样式。

- `docs/learning/phase-04-learning.md`
  说明候选数据从 mock agent 到前端表格的真实调用链。

### 3. 实际运行命令

- 后端测试：
  `d:\agent-ecommercial\backend\.venv\Scripts\python.exe -m pytest`

- 启动数据库：
  `docker compose up -d postgres --wait`

- 执行迁移：
  `C:\Users\a1882\AppData\Roaming\Python\Python311\Scripts\uv.exe run alembic upgrade head`

- 安装前端依赖：
  `C:\Program Files\nodejs\npm.cmd install`

- 前端构建验证：
  `C:\Program Files\nodejs\npm.cmd run build`

- 真实 API 验证：
  `POST /research/start`
  `GET /research/{job_id}/candidates`
  `PATCH /research/{job_id}/candidates`

### 4. 测试结果

- 后端测试：通过
  `6 passed`

- Alembic 迁移：通过
  `20260430_02` 成功执行

- 前端构建：通过
  `vite build` 成功

- 真实 candidates API 验证：通过
  候选商品可读取、编辑并持久保存

### 5. commit hash 和 commit message

- `b342606`
- `feat: add phase 4 candidate review workflow`

### 6. 遗留问题

- 当前候选商品表仍然使用 demo mock dataset，不是外部搜索真实结果。
- CSV/XLSX 上传和手动加链接还没有进入完整可用状态。
