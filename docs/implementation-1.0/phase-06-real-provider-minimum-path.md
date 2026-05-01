# Phase 06 - Real Provider Minimum Path

## Plan

### 1. 本阶段目标
完成 `Phase 6` 的最小真实 Provider 接入，使系统在保留现有 MVP 骨架的前提下，首次具备“部分使用真实外部能力”的可运行能力。

本阶段完成后，系统应新增这些能力：

- 后端具备真实 Provider 的配置骨架
- 项目提供安全的 `.env.example` 模板，owner 只需本地填入 key
- 接入 `Qwen` 作为最小真实 LLM Provider
- 接入 `SerpAPI` 作为最小真实搜索 Provider
- `Research Agent` 可在受控范围内切换 mock / real provider
- 真实 Provider 调用可进入现有 trace 和 job 状态机
- 失败时仍保留最小错误处理，不让整个系统失控

本阶段重点不是把 Agent 智能做强，而是把“真实外部能力接进现有骨架”这件事先跑通。

### 2. 设计思路

- 保持“小步迭代”，本阶段只接 `1 个真实 LLM + 1 个真实搜索 Provider`。
- 保持现有 `Research Agent`、`Report Agent`、前后端主结构不推倒重来，只替换相关 provider。
- 先做配置骨架与 provider 抽象，再让 owner 本地填 key。
- `Qwen` 只负责最小 action 决策，不追求复杂 prompt 优化。
- `SerpAPI` 只负责最小搜索结果接入，不在本阶段追求复杂抓取与深度抽取。
- 继续保留 mock fallback 或受控开关，确保没有 key 时系统仍可按原路径运行。
- 本阶段仍然以“系统真实、智能暂不做强”为原则。

### 3. 预计新增/修改文件

- `backend/.env.example`
  提供本地环境变量模板，包括数据库、Qwen、SerpAPI 和 provider 开关。
- `.gitignore`
  忽略 `backend/.env`，防止真实 key 被提交。
- `backend/app/core/config.py`
  增加真实 Provider 所需配置项和最小开关。
- `backend/app/providers/qwen_provider.py`
  新增真实 Qwen action decider Provider。
- `backend/app/providers/serpapi_provider.py`
  新增真实 SerpAPI 搜索 Provider。
- `backend/app/providers/mock_provider.py`
  如有必要，调整抽象接口，和真实 provider 对齐。
- `backend/app/tools/search_provider.py`
  从固定 mock 搜索切换为可注入 provider 的搜索调用层。
- `backend/app/tools/registry.py`
  根据 provider 配置组装 research tools。
- `backend/app/agent/research_agent.py`
  改为按配置选择 mock / real research provider 组合。
- `backend/app/agent/runner.py`
  如有必要，补充真实 provider 输出的最小兼容处理。
- `backend/app/services/research_service.py`
  如有必要，补充真实 provider 失败时的最小错误处理和状态落库。
- `backend/app/schemas/agent.py`
  如有必要，补充真实 provider trace 展示字段。
- `backend/tests/test_real_provider_config.py`
  覆盖配置加载和 provider 选择逻辑。
- `backend/tests/test_research_api.py`
  如有必要，补充真实 provider 开关下的基础行为测试。
- `README.md`
  增加 Phase 6 的本地配置、运行和验收说明。
- `docs/implementation/phase-06-real-provider-minimum-path.md`
  记录本阶段 Plan 和后续 Result。
- `docs/learning/phase-06-learning.md`
  本阶段完成后补充 owner 学习文档，重点解释真实 Provider 如何进入现有后端和 Agent 骨架。

### 4. 执行步骤

#### Step 1. 建立安全配置骨架
改动：

- 新增 `backend/.env.example`
- 更新 `.gitignore`
- 扩展 `config.py`

验收：

- 项目能识别 `DASHSCOPE_API_KEY`、`SERPAPI_API_KEY`
- `backend/.env` 不会被 git 跟踪

#### Step 2. 实现最小真实 Provider 抽象
改动：

- 新增 `qwen_provider.py`
- 新增 `serpapi_provider.py`
- 调整现有 provider / tool 抽象

验收：

- provider 接口能和现有 runner / tools 对接
- 无 key 时可继续走 mock 路径

#### Step 3. 将真实 Provider 接入 Research Agent
改动：

- `research_agent.py` 根据配置选择 real / mock provider
- 搜索工具改为可走真实 `SerpAPI`
- action decider 改为可走真实 `Qwen`

验收：

- 在开启真实 provider 配置时，research job 能进入真实 provider 调用链
- trace 能体现真实 provider 路径

#### Step 4. 增加最小错误处理与测试
改动：

- provider 配置测试
- 如有必要补充 research API 相关测试
- 最小失败保护和报错信息

验收：

- 缺少 key 时系统不崩溃
- 配置正确时测试通过
- 真实 provider 异常时能给出可理解错误

#### Step 5. 更新 README 与阶段文档
改动：

- README 增加 `.env` 配置说明
- 完成本文件 `Result`
- 新增 `docs/learning/phase-06-learning.md`

验收：

- owner 能按 README 完成本地 key 配置
- owner 能理解“mock 路径”和“real provider 路径”的区别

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

- owner 本地填入 `backend/.env`

- 创建 research job，观察：
  - job 能正常启动
  - trace 能进入真实 provider 路径
  - job 不因 provider 接入直接崩溃

通过标准：

- 真实 Provider 配置骨架可用
- `.env.example` 和 `.gitignore` 完整
- `Qwen + SerpAPI` 能进入现有 research 链路
- 后端测试通过
- README 可支撑 owner 独立完成本地配置

### 6. 本阶段边界
本阶段不做：

- 不接入 Firecrawl
- 不接入 embedding / ChromaDB
- 不做 memory / RAG
- 不做复杂热度判断和机会度评分
- 不做复杂 planner / reflection / self-consistency
- 不把 Report Agent 改成真实 LLM 写作
- 不追求真实 provider 下的高质量智能表现

### 7. Owner Learning Card

#### 本阶段最重要的概念

- 什么叫“真实 Provider 接入”，它和“Agent 智能增强”不是一回事
- 为什么要先做 `.env.example` 和配置骨架
- 为什么 `Qwen + SerpAPI` 只是最小真实链路，不代表智能已经做强
- mock provider 和 real provider 在后端里如何切换

#### 最重要的调用路径

- 前端创建 research job
  -> `ResearchService`
  -> `Research Agent`
  -> `Qwen` 决策下一步 action
  -> `SerpAPI` 返回真实搜索结果
  -> trace 落库

#### 作为 owner 必须能回答的几个问题

- 为什么 `Phase 6` 先接最小真实链路，而不是一次接完所有 Provider？
- 为什么 key 不应该直接发在对话里？
- `.env.example` 和 `backend/.env` 各自负责什么？
- 真实 provider 进入后，为什么系统仍然可能还“不够聪明”？
- 这一步和后续 Agent 智能设计是什么关系？

#### 这一阶段和整个系统的关系

这一阶段是从“系统用 mock 数据演示”过渡到“系统开始接入真实外部世界”的阶段。完成后，`Version 1` 的工程闭环会更完整，但 Agent 智能本身仍将在后续专门讨论和增强。

## Result

### 1. 实际新增/修改文件

- `.gitignore`
- `backend/.env.example`
- `backend/app/core/config.py`
- `backend/app/providers/mock_provider.py`
- `backend/app/providers/qwen_provider.py`
- `backend/app/providers/serpapi_provider.py`
- `backend/app/tools/search_provider.py`
- `backend/app/tools/registry.py`
- `backend/app/agent/runner.py`
- `backend/app/agent/research_agent.py`
- `backend/tests/test_real_provider_config.py`
- `README.md`
- `docs/implementation/phase-06-real-provider-minimum-path.md`
- `docs/learning/phase-06-learning.md`

### 2. 每个文件职责

- `.gitignore`
  忽略 `backend/.env`，避免真实 key 入库。
- `backend/.env.example`
  提供 owner 本地配置真实 provider 的模板。
- `backend/app/core/config.py`
  增加 LLM 和搜索 provider 相关配置。
- `backend/app/providers/mock_provider.py`
  增加 mock 搜索 provider，作为 fallback。
- `backend/app/providers/qwen_provider.py`
  封装最小 Qwen action decider。
- `backend/app/providers/serpapi_provider.py`
  封装最小 SerpAPI 搜索 provider。
- `backend/app/tools/search_provider.py`
  把搜索工具改成可注入 provider 的形式。
- `backend/app/tools/registry.py`
  根据传入的 provider 组装 research tools。
- `backend/app/agent/research_agent.py`
  增加 runtime 选择逻辑，决定 mock / real provider 路径。
- `backend/tests/test_real_provider_config.py`
  验证配置加载和 provider fallback / real 选择逻辑。
- `docs/learning/phase-06-learning.md`
  解释真实 provider 如何进入现有 Agent 骨架。

### 3. 实际运行命令

- Provider 配置测试：
  `d:\agent-ecommercial\backend\.venv\Scripts\python.exe -m pytest backend\tests\test_real_provider_config.py -q`

- ReAct runner 回归测试：
  `d:\agent-ecommercial\backend\.venv\Scripts\python.exe -m pytest backend\tests\test_react_runner.py -q`

- 后端全量测试：
  `d:\agent-ecommercial\backend\.venv\Scripts\python.exe -m pytest`

- 前端构建验证：
  `C:\Program Files\nodejs\npm.cmd run build`

- Alembic 迁移验证：
  `C:\Users\a1882\AppData\Roaming\Python\Python311\Scripts\uv.exe run alembic upgrade head`

### 4. 测试结果

- Provider 配置测试：通过
  `3 passed`

- ReAct runner 回归测试：通过
  `1 passed`

- 后端全量测试：通过
  `11 passed`

- 前端构建：通过
  `vite build` 成功

- Alembic 迁移：通过
  `alembic upgrade head` 成功执行，无新增错误

### 5. commit hash 和 commit message

- `e5939ac`
- `feat: add phase 6 real provider skeleton`
- `bc8fc1e`
- `docs: record phase 6 implementation result`

### 6. 遗留问题

- 当前还没有使用真实 key 做端到端调用验证，需 owner 在本地填写 `backend/.env` 后执行。
- 当前只接入最小 `Qwen + SerpAPI` 骨架，不包含 Firecrawl、embedding、memory/RAG。
- 真实 Provider 接入完成，不等于 Agent 智能策略已经完成。
