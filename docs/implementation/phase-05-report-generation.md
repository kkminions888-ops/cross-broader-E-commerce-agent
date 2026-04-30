# Phase 05 - Report Generation

## Plan

### 1. 本阶段目标
完成 `Phase 5` 的报告生成最小闭环，使系统在候选商品确认之后，新增“生成并查看研究报告草稿”的可运行能力。

本阶段完成后，系统应新增这些能力：

- 后端有真实的报告数据承接结构
- 用户确认候选商品后，可触发最小 `Report Agent`
- `Report Agent` 基于已确认 candidates 和 demo mock dataset 生成报告草稿
- 报告草稿真实保存到数据库
- 提供报告读取 API
- 前端新增最小只读报告页
- owner 可以从“创建任务 -> 候选确认 -> 生成报告 -> 查看报告”完整走通 demo

本阶段重点是先把“报告生成闭环”做成真实系统能力，而不是追求复杂 Agent 推理质量。

### 2. 设计思路

- 保持“系统真实、数据源 mock”的原则，报告内容先由 mock/demo 数据驱动。
- 继续沿用现有 `research_jobs` 状态机，在候选确认后推进到报告生成相关状态。
- 报告生成先做成最小后端闭环：确认候选、触发生成、保存结果、读取结果。
- `Report Agent` 先做结构化输出，不追求复杂评分算法或真实 LLM 写作能力。
- 前端只做最小只读展示页，避免本阶段被 UI 复杂度拖大。
- 报告结构优先服务 demo 验收和后续扩展，字段保持清晰、稳定、可序列化。

### 3. 预计新增/修改文件

- `backend/app/models/research_report.py`
  定义研究报告持久化模型，承接报告草稿内容和元数据。
- `backend/app/models/enums.py`
  如有必要，补充报告生成相关的 job 状态枚举。
- `backend/app/models/__init__.py`
  注册新的报告模型。
- `backend/app/schemas/report.py`
  定义报告读取、生成触发、展示用 schema。
- `backend/app/schemas/research.py`
  如有必要，补充 job 状态返回字段。
- `backend/app/services/research_service.py`
  增加确认候选、触发报告生成、读取报告的服务逻辑。
- `backend/app/agent/report_agent.py`
  新增最小 `Report Agent`，负责从已确认 candidates 组装报告草稿。
- `backend/app/providers/demo_dataset.py`
  补充报告阶段需要的 mock 文案、分析片段或评分素材。
- `backend/app/api/research.py`
  增加候选确认完成后的报告生成与读取接口。
- `backend/alembic/versions/<revision>_create_research_reports_table.py`
  新增报告表迁移。
- `backend/tests/test_report_api.py`
  覆盖报告生成与读取的主流程 API 行为。
- `backend/tests/test_research_api.py`
  如有必要，补充状态流转相关测试。
- `frontend/src/types/research.ts`
  增加报告类型定义和状态字段。
- `frontend/src/api/research.ts`
  封装报告生成、读取相关 API。
- `frontend/src/hooks/useReport.ts`
  封装报告加载和生成触发逻辑。
- `frontend/src/pages/ReportPage.tsx`
  新增最小只读报告展示页。
- `frontend/src/App.tsx`
  接入报告页路由。
- `frontend/src/pages/CandidatesPage.tsx`
  在候选确认后增加跳转/进入报告生成的最小入口。
- `frontend/src/styles.css`
  补充报告页的最小样式。
- `README.md`
  更新 Phase 5 的运行与验收方式。
- `docs/implementation/phase-05-report-generation.md`
  记录本阶段 Plan 和后续 Result。
- `docs/learning/phase-05-learning.md`
  本阶段完成后补充 owner 学习文档，重点解释“确认候选 -> 生成报告”的真实调用链。

### 4. 执行步骤

#### Step 1. 增加报告模型与迁移
改动：
- 新增 `research_reports` 模型
- 增加 Alembic 迁移

验收：
- 迁移成功执行
- 数据库中出现报告表

#### Step 2. 建立最小 Report Agent 与报告生成数据结构
改动：
- 新增 `report_agent.py`
- 在 `demo_dataset.py` 中补充报告生成所需 mock 数据
- 定义报告草稿的结构化输出格式

验收：
- 给定已确认 candidates，后端可以生成稳定的报告草稿对象
- 不同 demo 场景有稳定输出

#### Step 3. 打通候选确认到报告生成的后端闭环
改动：
- 在 `research_service.py` 中增加确认候选、触发报告生成、保存报告逻辑
- 扩展 job 状态流转
- 在 `research.py` 中增加报告生成与读取 API

验收：
- 可确认 candidates
- 可触发报告生成
- 报告内容真实保存到数据库
- 可通过 API 读取报告

#### Step 4. 实现最小前端报告展示页
改动：
- 新增报告类型、API 封装、hook、页面和路由
- 从候选页进入报告页
- 页面展示报告核心字段

验收：
- 前端能真实读取报告 API
- 页面能展示报告草稿
- owner 可从候选页进入报告页

#### Step 5. 完善测试与 README
改动：
- 增加报告 API 测试
- 如有必要补充状态流转测试
- 更新 README 的完整演示流程

验收：
- 后端测试通过
- 前端 build 通过
- owner 可按 README 复现完整流程

#### Step 6. 完成本阶段文档与提交记录
改动：
- 补充本文件 `Result`
- 新增 `docs/learning/phase-05-learning.md`
- 完成清晰 git commit

验收：
- owner 能看懂“确认候选 -> 报告生成 -> 前端展示”的调用路径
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

- 启动前后端后：
  - 创建 research job
  - 等待 job 进入 `waiting_candidate_confirmation`
  - 读取 candidates
  - 提交候选确认
  - 触发报告生成
  - 打开报告页查看内容

通过标准：

- 报告真实保存到后端数据库
- 前端能真实读取报告 API
- “候选确认 -> 报告生成 -> 报告展示”链路可稳定复现
- 后端测试通过
- 前端构建通过

### 6. 本阶段边界
本阶段不做：

- 不接入真实外部搜索数据
- 不接入真实 LLM
- 不实现复杂评分器或高级分析算法
- 不做富文本编辑器式报告编辑页
- 不做最终导出 PDF/Word
- 不做完整报告版本管理
- 不做 LangGraph 重构

### 7. Owner Learning Card

#### 本阶段最重要的概念
- 什么叫“报告闭环”，为什么它必须先真实落库
- `Report Agent` 和 `Research Agent` 的职责区别
- 为什么报告内容现在可以是 mock，但生成链路必须是真的
- 候选确认结果为什么是报告生成的输入前提

#### 最重要的调用路径
- `POST /research/start`
  -> mock `Research Agent`
  -> 写入 candidates
  -> 前端候选确认
  -> 触发 `Report Agent`
  -> 写入 `research_reports`
  -> `GET /research/{job_id}/report`
  -> 前端报告页展示

#### 作为 owner 必须能回答的几个问题

- 为什么 `Phase 5` 先做最小只读报告页，而不是复杂报告编辑器？
- 报告内容现在是保存在前端、内存里，还是数据库里？
- 确认 candidates 之后，哪些文件负责触发报告生成？
- `Report Agent` 现在做的是真实智能分析，还是受控 mock 生成？
- 为什么这一步对 `Phase 6` 接真实 Provider 有帮助？

#### 这一阶段和整个系统的关系

这一阶段是从“用户确认候选商品”过渡到“系统输出第一版研究结论”的关键阶段。完成后，项目第一次具备从输入选品方向到输出报告草稿的完整 demo 能力，为后续接真实 Provider、真实 LLM 和更复杂评分逻辑打下稳定结构。

## Result

### 1. 实际新增/修改文件

- `backend/app/models/research_report.py`
- `backend/app/models/__init__.py`
- `backend/app/schemas/report.py`
- `backend/app/schemas/__init__.py`
- `backend/app/agent/report_agent.py`
- `backend/app/providers/demo_dataset.py`
- `backend/app/services/research_service.py`
- `backend/app/api/research.py`
- `backend/alembic/versions/20260430_03_create_research_reports_table.py`
- `backend/tests/test_report_api.py`
- `frontend/src/types/research.ts`
- `frontend/src/api/research.ts`
- `frontend/src/hooks/useReport.ts`
- `frontend/src/pages/CandidatesPage.tsx`
- `frontend/src/pages/ReportPage.tsx`
- `frontend/src/App.tsx`
- `frontend/src/styles.css`
- `README.md`
- `docs/implementation/phase-05-report-generation.md`
- `docs/learning/phase-05-learning.md`

### 2. 每个文件职责

- `backend/app/models/research_report.py`
  定义报告草稿的真实存储表。
- `backend/app/schemas/report.py`
  定义报告 API 的结构化返回格式。
- `backend/app/agent/report_agent.py`
  根据已确认 candidates 组装最小报告草稿。
- `backend/app/providers/demo_dataset.py`
  补充报告阶段可复用的 demo blueprint。
- `backend/app/services/research_service.py`
  增加报告生成、保存、读取和状态流转逻辑。
- `backend/app/api/research.py`
  暴露 `POST/GET /research/{job_id}/report`。
- `backend/alembic/versions/20260430_03_create_research_reports_table.py`
  创建 `research_reports` 表。
- `backend/tests/test_report_api.py`
  验证报告生成和报告读取主流程。
- `frontend/src/api/research.ts`
  封装报告生成和读取 API。
- `frontend/src/hooks/useReport.ts`
  加载报告页数据。
- `frontend/src/pages/CandidatesPage.tsx`
  增加“生成报告草稿”入口。
- `frontend/src/pages/ReportPage.tsx`
  展示只读报告草稿。
- `frontend/src/App.tsx`
  接入报告页路由。
- `frontend/src/styles.css`
  增加报告页样式和候选页入口样式。
- `docs/learning/phase-05-learning.md`
  解释“候选确认 -> 报告生成 -> 报告展示”的真实调用链。

### 3. 实际运行命令

- 后端测试：
  `d:\agent-ecommercial\backend\.venv\Scripts\python.exe -m pytest`

- 报告 API 单测：
  `d:\agent-ecommercial\backend\.venv\Scripts\python.exe -m pytest backend\tests\test_report_api.py -q`

- 执行迁移：
  `C:\Users\a1882\AppData\Roaming\Python\Python311\Scripts\uv.exe run alembic upgrade head`

- 前端构建验证：
  `C:\Program Files\nodejs\npm.cmd run build`

### 4. 测试结果

- 后端测试：通过
  `8 passed`

- 报告 API 测试：通过
  `2 passed`

- Alembic 迁移：通过
  `20260430_03` 成功执行

- 前端构建：通过
  `vite build` 成功

### 5. commit hash 和 commit message

- `9ff009a`
- `feat: add phase 5 report generation workflow`
- `8046fb3`
- `docs: record phase 5 implementation result`

### 6. 遗留问题

- 当前 `Report Agent` 仍然是受控 mock 生成，不是真实 LLM 写作。
- 当前报告页是最小只读页，不支持复杂编辑和导出。
- 当前报告内容依赖 demo dataset 和候选确认结果，不依赖真实外部搜索数据。
