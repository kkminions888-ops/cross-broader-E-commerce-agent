# Phase 03 - Mock ReAct Runner

## Plan

### 1. 本阶段目标

完成 `Phase 3` 的最小 Agent Runtime 骨架，使系统具备“创建 research job 后，后台异步运行 mock Research Agent，并把 trace 和状态写回数据库”的能力。

本阶段完成后，系统应新增这些可运行能力：

- `POST /research/start` 仍然立即返回 `job_id`
- research job 创建后会后台异步触发 mock Research Agent
- 引入最小 `ReAct Runner`
- 引入 `MockLLM`，输出结构化 `Action JSON`
- 引入 `ToolRegistry`、`ToolExecutor`、`Harness`、`TraceLogger` 的首版骨架
- 将 Agent 执行步骤保存到 `agent_trace_steps`
- 将 job 状态从 `created/running` 推进到 `waiting_candidate_confirmation`

这一阶段的目标不是做“聪明的 Agent”，而是把 Agent 当作一个可运行、可观察、可约束的工程系统搭出来。

### 2. 设计思路

- 继续坚持 `Mock 优先`，不接真实 LLM、不接真实搜索。
- `POST /research/start` 保持立即返回，后台异步执行 mock agent，避免后续从同步模式返工。
- 本阶段只实现 `Research Agent`，不实现 `Report Agent`。
- 工具只做最小 mock 版本，目的是跑通 `Action -> Tool -> Observation -> Trace -> State Update`。
- `Harness` 只实现最小必要规则：工具白名单、最大步数、基本停止条件。
- `TraceLogger` 优先复用 `agent_trace_steps` 表，不另外发明新的存储机制。
- 候选商品表本身先不完整实现，但要能把 job 推进到 `waiting_candidate_confirmation`，为 `Phase 4` 对接。

### 3. 预计新增/修改文件

- `backend/app/models/research_job.py`
  可能补充与 agent 运行相关的状态更新字段使用方式，但不扩展到后续阶段完整数据模型。

- `backend/app/models/agent_trace_step.py`
  继续复用，必要时微调字段写入方式以适配 Agent Runtime。

- `backend/app/schemas/agent.py`
  增加 Action / Observation / Trace 展示相关 schema。

- `backend/app/schemas/research.py`
  扩展 status 返回结构，使其能反映后台运行后的状态变化。

- `backend/app/services/research_service.py`
  在创建 job 后触发后台异步 mock agent，并负责 job 状态流转。

- `backend/app/api/research.py`
  继续暴露创建 job 与状态查询接口，接口行为调整为“立即返回 + 后台执行”。

- `backend/app/agent/state.py`
  定义 `AgentState`，保存当前 job、step、observation、候选结果摘要等运行时状态。

- `backend/app/agent/actions.py`
  定义结构化 `Action JSON` 对应的 Pydantic 模型。

- `backend/app/agent/runner.py`
  实现最小 ReAct Runner 循环。

- `backend/app/agent/harness.py`
  实现最小 Harness：工具白名单、最大步数、停止条件。

- `backend/app/agent/trace.py`
  实现 TraceLogger，把 step 结果落到 `agent_trace_steps`。

- `backend/app/agent/research_agent.py`
  封装 mock Research Agent 的运行入口。

- `backend/app/agent/prompts.py`
  放置 mock agent 用到的结构化提示模板或常量，占位后续真实 LLM 接入点。

- `backend/app/agent/__init__.py`
  聚合 agent 模块。

- `backend/app/tools/query_builder.py`
  mock 工具：生成搜索 query。

- `backend/app/tools/search_provider.py`
  mock 工具：返回假搜索结果。

- `backend/app/tools/page_extractor.py`
  mock 工具：返回假商品页面提取结果。

- `backend/app/tools/__init__.py`
  聚合工具模块。

- `backend/app/providers/mock_provider.py`
  定义 `MockLLM` 与可能复用的 mock 数据提供逻辑。

- `backend/app/providers/__init__.py`
  聚合 provider 模块。

- `backend/tests/test_research_api.py`
  扩展测试，覆盖 job 创建后状态最终进入 `waiting_candidate_confirmation`。

- `backend/tests/test_react_runner.py`
  覆盖最小 ReAct Runner 和 trace 写入行为。

- `README.md`
  更新 Phase 3 的运行与验收方式。

- `docs/implementation/phase-03-mock-react-runner.md`
  记录本阶段计划与结果。

- `docs/learning/phase-03-learning.md`
  本阶段完成后补充的 owner 学习文档，重点解释 Agent Runtime 调用路径。

### 4. 执行步骤

#### Step 1. 定义 Agent Action 协议与运行状态

改动：
- 增加 `AgentState`
- 增加 `Action JSON` 的 Pydantic 模型

验收：
- 能用测试验证 action 结构合法
- 能清楚表达单步 agent 决策输入输出

#### Step 2. 实现最小 MockLLM 与工具层

改动：
- 增加 `MockLLM`
- 增加 mock 工具：query builder、search、page extractor

验收：
- 在不依赖真实外部 API 的前提下，能得到稳定的 mock action 和 observation

#### Step 3. 实现 ReAct Runner、Harness、TraceLogger

改动：
- 实现 runner 循环
- 实现工具白名单和最大步数约束
- 实现 trace 落库

验收：
- runner 能按顺序执行多步 action
- 每步都会写 `agent_trace_steps`

#### Step 4. 接入 ResearchService 的后台异步执行

改动：
- 创建 job 后立即返回
- 后台异步启动 mock Research Agent
- 推进 job 状态：`created -> running -> waiting_candidate_confirmation`

验收：
- `POST /research/start` 立即返回 `201`
- 轮询 `GET /research/{job_id}/status` 最终看到 `waiting_candidate_confirmation`

#### Step 5. 增加自动化测试与 README

改动：
- 增加 runner 测试和异步状态测试
- 更新 README

验收：
- 后端测试通过
- owner 可以按 README 复现运行流程

#### Step 6. 完成本阶段文档与提交记录

改动：
- 更新本文件的 `Result`
- 新增 `docs/learning/phase-03-learning.md`
- 完成清晰 git commit

验收：
- owner 能从文档中看懂 agent runtime 的最短调用链
- commit message 能体现本阶段目标

### 5. 验收标准

计划使用如下命令进行验收：

- 启动数据库：
  `docker compose up -d postgres --wait`

- 执行迁移：
  `cd backend && C:\Users\a1882\AppData\Roaming\Python\Python311\Scripts\uv.exe run alembic upgrade head`

- 运行后端测试：
  `cd backend && d:\agent-ecommercial\backend\.venv\Scripts\python.exe -m pytest`

- 启动后端：
  `cd backend && C:\Users\a1882\AppData\Roaming\Python\Python311\Scripts\uv.exe run uvicorn app.main:app --reload`

- 创建 research job：
  `POST /research/start`

- 轮询 job 状态：
  `GET /research/{job_id}/status`

通过标准：

- job 创建接口立即返回
- 后台 mock agent 会自动运行
- job 状态最终进入 `waiting_candidate_confirmation`
- trace steps 数量增加，且内容能体现多步 action
- 后端测试通过

### 6. 本阶段边界

本阶段不做：

- 不接真实 LLM
- 不接真实搜索或页面抓取
- 不实现 Report Agent
- 不实现候选商品表前端页面
- 不实现复杂评分、聚类、校验逻辑
- 不接入真实 Provider API Key
- 不实现 LangGraph

### 7. Owner Learning Card

#### 本阶段最重要的概念

- 什么是 `AgentState`
- 什么是结构化 `Action JSON`
- 什么是 `ReAct Runner`
- `MockLLM` 在工程里的角色
- `Harness` 和 `TraceLogger` 为什么先于真实智能能力出现

#### 最重要的调用路径

- `POST /research/start` -> `ResearchService` -> 后台任务 -> `research_agent.py` -> `runner.py`
- `runner.py` -> `MockLLM` -> `Action`
- `Action` -> `ToolExecutor` / mock tools -> `Observation`
- `Observation` -> `TraceLogger` -> `agent_trace_steps`
- `Runner` 完成 -> job 状态更新为 `waiting_candidate_confirmation`

#### 作为 owner 必须能回答的几个问题

- 这一步为什么不接真实 LLM？
- `MockLLM` 和真实 LLM 在系统里的接口关系是什么？
- Agent 每一步是怎么被记录进 trace 的？
- `Harness` 在这个阶段已经起什么作用？
- 为什么异步执行比同步执行更适合后续阶段？

#### 这一阶段和整个系统的关系

这一阶段是从“普通后端 API”过渡到“Agent 系统”的关键分水岭。完成后，项目不再只是数据库 + 接口，而是第一次具备了可执行的 Agent Runtime。后续真实 Provider、候选商品表、报告生成，都会挂在这套运行骨架之上。

## Result

### 1. 实际新增/修改文件

- `backend/app/api/research.py`
- `backend/app/services/research_service.py`
- `backend/app/agent/__init__.py`
- `backend/app/agent/actions.py`
- `backend/app/agent/state.py`
- `backend/app/agent/harness.py`
- `backend/app/agent/prompts.py`
- `backend/app/agent/trace.py`
- `backend/app/agent/runner.py`
- `backend/app/agent/research_agent.py`
- `backend/app/providers/__init__.py`
- `backend/app/providers/mock_provider.py`
- `backend/app/tools/__init__.py`
- `backend/app/tools/query_builder.py`
- `backend/app/tools/search_provider.py`
- `backend/app/tools/page_extractor.py`
- `backend/app/tools/registry.py`
- `backend/tests/conftest.py`
- `backend/tests/test_research_api.py`
- `backend/tests/test_react_runner.py`
- `README.md`
- `docs/implementation/phase-03-mock-react-runner.md`
- `docs/learning/phase-03-learning.md`

### 2. 每个文件职责

- `backend/app/api/research.py`
  增加 `ResearchService` 依赖注入入口，方便真实运行和测试覆盖不同执行方式。

- `backend/app/services/research_service.py`
  在创建 job 后启动后台线程，并负责触发 mock Research Agent。

- `backend/app/agent/actions.py`
  定义结构化 action 和 tool observation。

- `backend/app/agent/state.py`
  保存 agent 运行过程中的内存状态。

- `backend/app/agent/harness.py`
  负责工具白名单和最小停止条件。

- `backend/app/agent/trace.py`
  把每一步 agent 执行结果写入 `agent_trace_steps`。

- `backend/app/agent/runner.py`
  实现最小 ReAct 执行循环。

- `backend/app/agent/research_agent.py`
  封装单个 research job 的 mock agent 运行入口。

- `backend/app/providers/mock_provider.py`
  用固定逻辑模拟 LLM 决策顺序。

- `backend/app/tools/*.py`
  用 mock 工具模拟 query 生成、搜索结果和候选表生成。

- `backend/app/tools/registry.py`
  集中管理 research agent 可用工具和执行入口。

- `backend/tests/conftest.py`
  在测试中把后台异步替换成同步执行，保证测试稳定。

- `backend/tests/test_research_api.py`
  验证 job 创建后最终进入 `waiting_candidate_confirmation`，并产生多步 trace。

- `backend/tests/test_react_runner.py`
  验证最小 runner 调用顺序和 trace 写入顺序。

- `README.md`
  补充 Phase 3 背景运行说明。

- `docs/learning/phase-03-learning.md`
  说明 Phase 3 最该理解的 agent runtime 调用链。

### 3. 实际运行命令

- 后端测试：
  `d:\agent-ecommercial\backend\.venv\Scripts\python.exe -m pytest`

- 启动数据库：
  `docker compose up -d postgres --wait`

- 迁移数据库：
  `C:\Users\a1882\AppData\Roaming\Python\Python311\Scripts\uv.exe run alembic upgrade head`

- 真实 API 验证：
  `POST /research/start`
  `GET /research/{job_id}/status`

### 4. 测试结果

- 后端测试：通过
  `4 passed`

- 迁移检查：通过
  `alembic upgrade head` 正常执行

- 真实 API 验证：通过
  `POST /research/start` 先返回 `created`
  随后轮询状态进入 `waiting_candidate_confirmation`
  trace 共记录 4 步

### 5. commit hash 和 commit message

- `d373b79`
- `feat: add phase 3 mock react runner`

### 6. 遗留问题

- 当前仍然只使用 `MockLLM` 和 mock tools，未接入真实 Provider。
- 候选商品表的数据结构还没有扩展到前端可编辑阶段，下一阶段需要继续补。
