# 项目技术学习路线 - Phase 03

日期：2026-04-30

## 1. 这份文档的目的

这份文档只帮助你看懂 `Phase 3` 的最小 Agent Runtime，不讲完整 Agent 理论。

这阶段学完后，你应该能解释：

- 为什么一个 `research job` 现在会在后台自己跑起来
- `MockLLM` 在系统里到底扮演什么角色
- 一次 agent step 是怎么从 action 变成 trace 的
- 为什么这一步先做 runtime 骨架，而不是先接真实 LLM

## 2. 本阶段建议阅读顺序

按这个顺序看，最容易串起来：

1. [backend/tests/test_research_api.py](/abs/path/d:/agent-ecommercial/backend/tests/test_research_api.py)
2. [backend/app/services/research_service.py](/abs/path/d:/agent-ecommercial/backend/app/services/research_service.py)
3. [backend/app/agent/research_agent.py](/abs/path/d:/agent-ecommercial/backend/app/agent/research_agent.py)
4. [backend/app/agent/runner.py](/abs/path/d:/agent-ecommercial/backend/app/agent/runner.py)
5. [backend/app/providers/mock_provider.py](/abs/path/d:/agent-ecommercial/backend/app/providers/mock_provider.py)
6. [backend/app/tools/registry.py](/abs/path/d:/agent-ecommercial/backend/app/tools/registry.py)
7. [backend/app/agent/trace.py](/abs/path/d:/agent-ecommercial/backend/app/agent/trace.py)
8. [backend/tests/test_react_runner.py](/abs/path/d:/agent-ecommercial/backend/tests/test_react_runner.py)

先看“调用链”，再看各个小模块，不然容易只记住一堆文件名。

## 3. P0：现在必须看懂的点

### 3.1 一个 job 为什么会自己跑起来

你需要学到什么程度：

- 知道 `POST /research/start` 不再只是写一条数据库记录
- 知道它现在还会触发后台执行
- 知道“后台执行”不是别的系统，而是当前后端进程里的线程

学会后怎么看项目：

- 先看 [backend/app/services/research_service.py](/abs/path/d:/agent-ecommercial/backend/app/services/research_service.py)
- 重点看 `create_research_job()`
- 再看 `_dispatch_research_job()` 和 `_run_job_in_background()`

看到什么程度算够用：

- 能说出“接口先返回，再开后台线程”
- 能说出后台线程会重新拿一个数据库 session

### 3.2 `MockLLM` 实际做了什么

你需要学到什么程度：

- 知道它不是“假聊天机器人”
- 知道它的职责是决定下一步 action
- 知道它输出的是结构化 `Action JSON`，不是随便一段文本

学会后怎么看项目：

- 看 [backend/app/providers/mock_provider.py](/abs/path/d:/agent-ecommercial/backend/app/providers/mock_provider.py)
- 再看 [backend/app/agent/actions.py](/abs/path/d:/agent-ecommercial/backend/app/agent/actions.py)

看到什么程度算够用：

- 能说出当前 mock flow 的 4 步：
  `build_search_queries -> search_public_web -> generate_candidate_table -> finish`

### 3.3 ReAct Runner 到底在“跑”什么

你需要学到什么程度：

- 知道 runner 不是业务工具本身
- 知道 runner 的职责是循环组织：
  `decide -> validate -> execute -> trace -> update state`

学会后怎么看项目：

- 看 [backend/app/agent/runner.py](/abs/path/d:/agent-ecommercial/backend/app/agent/runner.py)
- 一边看，一边对照 [backend/app/agent/state.py](/abs/path/d:/agent-ecommercial/backend/app/agent/state.py)

看到什么程度算够用：

- 能指出哪里拿 action
- 能指出哪里执行工具
- 能指出哪里写 trace
- 能指出哪里把 job 推到 `waiting_candidate_confirmation`

## 4. P1：很重要，但不用这阶段全学透

### 4.1 AgentState 是什么

你需要学到什么程度：

- 知道它不是数据库表
- 知道它是“agent 当前跑到哪一步”的内存状态
- 知道它保存 query、搜索结果、候选表是否就绪这些运行中信息

学会后怎么看项目：

- 看 [backend/app/agent/state.py](/abs/path/d:/agent-ecommercial/backend/app/agent/state.py)

看到什么程度算够用：

- 能分清：
  - `ResearchJob` 是数据库里的长期记录
  - `AgentState` 是运行时的短期状态

### 4.2 Harness 为什么现在就要有

你需要学到什么程度：

- 知道 Harness 不是“以后再加的高级安全层”
- 知道它现在最基本的作用就是限制 agent 乱跑

学会后怎么看项目：

- 看 [backend/app/agent/harness.py](/abs/path/d:/agent-ecommercial/backend/app/agent/harness.py)

看到什么程度算够用：

- 能说出当前已经有的两个约束：
  - 工具白名单
  - 最大步数 / 停止条件

### 4.3 ToolRegistry 为什么要单独存在

你需要学到什么程度：

- 知道它不是多余包装
- 知道它是把“允许哪些工具”和“怎么执行工具”集中起来

学会后怎么看项目：

- 看 [backend/app/tools/registry.py](/abs/path/d:/agent-ecommercial/backend/app/tools/registry.py)
- 再看 [backend/app/tools/query_builder.py](/abs/path/d:/agent-ecommercial/backend/app/tools/query_builder.py)
- 再看 [backend/app/tools/search_provider.py](/abs/path/d:/agent-ecommercial/backend/app/tools/search_provider.py)
- 再看 [backend/app/tools/page_extractor.py](/abs/path/d:/agent-ecommercial/backend/app/tools/page_extractor.py)

看到什么程度算够用：

- 能说出“MockLLM 只决定做什么，ToolRegistry 决定能不能做、怎么做”

## 5. 当前阶段最关键的调用路径

### 创建 job 到后台 agent 运行

`POST /research/start`
-> `research_service.create_research_job()`
-> job 入库，写入 `job_created` trace
-> 后台线程启动
-> `run_mock_research_agent_for_job()`

### 一次 agent step 的最短路径

`MockLLMActionDecider.decide()`
-> 返回 `AgentAction`
-> `AgentHarness.validate_action()`
-> `ToolRegistry.execute()`
-> 返回 `ToolObservation`
-> `AgentState` 更新
-> `TraceLogger.save()`

### job 状态推进

`created`
-> 后台 agent 启动后变 `running`
-> 候选表生成后变 `waiting_candidate_confirmation`

## 6. 你现在必须能回答的问题

- 为什么创建 job 的接口现在还能立刻返回？
- 后台 agent 用的是哪个文件启动的？
- `MockLLM` 返回的是文字还是结构化 action？
- trace 是在哪个文件写进数据库的？
- `AgentState` 和 `ResearchJob` 的区别是什么？
- 为什么这一步还不接真实 LLM？

## 7. 这一阶段和整个系统的关系

Phase 2 是“有状态后端”。Phase 3 则是“后端里第一次真的跑起 Agent”。

从现在开始，这个项目已经不只是 CRUD API 了，而是有一个最小 agent runtime 在后台自动工作。后面接真实 LLM、真实搜索、候选表前端、报告生成，都会挂在这套 runtime 骨架上。

## 8. 下一步最值得补的阅读

如果你只看 10-15 分钟，我建议按这个顺序：

1. [backend/app/services/research_service.py](/abs/path/d:/agent-ecommercial/backend/app/services/research_service.py)
2. [backend/app/agent/research_agent.py](/abs/path/d:/agent-ecommercial/backend/app/agent/research_agent.py)
3. [backend/app/agent/runner.py](/abs/path/d:/agent-ecommercial/backend/app/agent/runner.py)
4. [backend/app/providers/mock_provider.py](/abs/path/d:/agent-ecommercial/backend/app/providers/mock_provider.py)
