# 项目技术学习路线 - Phase 04

日期：2026-04-30

## 1. 这份文档的目的

这份文档只帮助你看懂 `Phase 4` 的候选商品确认闭环：

- mock agent 如何把候选商品写进数据库
- 前端如何通过真实 API 取回候选表
- 用户修改候选数据后，为什么刷新后还能看到结果

这阶段学完后，你应该能说明：  
“系统现在已经是真实的，只有数据来源还是 mock。”

## 2. 本阶段建议阅读顺序

按这个顺序看最容易串起来：

1. [backend/tests/test_candidate_api.py](/abs/path/d:/agent-ecommercial/backend/tests/test_candidate_api.py)
2. [backend/app/agent/research_agent.py](/abs/path/d:/agent-ecommercial/backend/app/agent/research_agent.py)
3. [backend/app/providers/demo_dataset.py](/abs/path/d:/agent-ecommercial/backend/app/providers/demo_dataset.py)
4. [backend/app/models/product_snapshot.py](/abs/path/d:/agent-ecommercial/backend/app/models/product_snapshot.py)
5. [backend/app/api/research.py](/abs/path/d:/agent-ecommercial/backend/app/api/research.py)
6. [backend/app/services/research_service.py](/abs/path/d:/agent-ecommercial/backend/app/services/research_service.py)
7. [frontend/src/pages/CandidatesPage.tsx](/abs/path/d:/agent-ecommercial/frontend/src/pages/CandidatesPage.tsx)
8. [frontend/src/components/CandidateTable.tsx](/abs/path/d:/agent-ecommercial/frontend/src/components/CandidateTable.tsx)
9. [frontend/src/api/research.ts](/abs/path/d:/agent-ecommercial/frontend/src/api/research.ts)

## 3. P0：现在必须看懂的点

### 3.1 什么叫“系统真实、数据源 mock”

你需要学到什么程度：

- 知道候选商品不是前端假数组
- 知道候选商品现在真的进数据库了
- 知道它们的来源仍然不是外部搜索，而是固定 demo dataset

学会后怎么看项目：

- 看 [backend/app/providers/demo_dataset.py](/abs/path/d:/agent-ecommercial/backend/app/providers/demo_dataset.py)
- 再看 [backend/app/agent/research_agent.py](/abs/path/d:/agent-ecommercial/backend/app/agent/research_agent.py)

看到什么程度算够用：

- 能说出：
  - 数据内容是 mock 的
  - 保存链路是真实的
  - API 读取也是真实的

### 3.2 候选商品是在哪里落库的

你需要学到什么程度：

- 知道 mock Research Agent 跑完以后不只改状态
- 知道它还会把候选商品写进 `product_snapshots`

学会后怎么看项目：

- 先看 [backend/app/agent/research_agent.py](/abs/path/d:/agent-ecommercial/backend/app/agent/research_agent.py)
- 再看 [backend/app/models/product_snapshot.py](/abs/path/d:/agent-ecommercial/backend/app/models/product_snapshot.py)

看到什么程度算够用：

- 能指出 `_save_demo_candidates()` 这一步就是候选表落库入口

### 3.3 前端为什么不是“拿到数据就完了”

你需要学到什么程度：

- 知道前端先轮询 job 状态
- 知道只有状态变成 `waiting_candidate_confirmation` 才去拿 candidates
- 知道候选表保存是走 `PATCH` API，不是本地状态自娱自乐

学会后怎么看项目：

- 先看 [frontend/src/pages/CandidatesPage.tsx](/abs/path/d:/agent-ecommercial/frontend/src/pages/CandidatesPage.tsx)
- 再看 [frontend/src/hooks/useResearchJob.ts](/abs/path/d:/agent-ecommercial/frontend/src/hooks/useResearchJob.ts)
- 再看 [frontend/src/hooks/useCandidates.ts](/abs/path/d:/agent-ecommercial/frontend/src/hooks/useCandidates.ts)

看到什么程度算够用：

- 能说出前端先等 job 完成，再显示候选表
- 能说出编辑后是调用后端保存

## 4. P1：重要，但跟着项目慢慢补就行

### 4.1 `product_snapshots` 表是干什么的

你需要学到什么程度：

- 知道它不是最终报告表
- 知道它是“候选商品确认阶段”的承接表
- 知道这里会存 included、note、tags 这种人机协作信息

学会后怎么看项目：

- 看 [backend/app/models/product_snapshot.py](/abs/path/d:/agent-ecommercial/backend/app/models/product_snapshot.py)
- 再对照 [backend/alembic/versions/20260430_02_create_product_snapshots_table.py](/abs/path/d:/agent-ecommercial/backend/alembic/versions/20260430_02_create_product_snapshots_table.py)

看到什么程度算够用：

- 能指出“哪几个字段是用户在候选表里会改到的”

### 4.2 Candidates API 为什么要单独做

你需要学到什么程度：

- 知道不能把候选商品塞进 `/status` 里凑合用
- 知道候选商品已经是一个独立业务对象

学会后怎么看项目：

- 看 [backend/app/api/research.py](/abs/path/d:/agent-ecommercial/backend/app/api/research.py)
- 重点看：
  - `GET /research/{job_id}/candidates`
  - `PATCH /research/{job_id}/candidates`

看到什么程度算够用：

- 能解释为什么“状态接口”和“候选表接口”要分开

### 4.3 前端编辑为什么能刷新后还在

你需要学到什么程度：

- 知道不是浏览器缓存
- 知道是后端真的保存了 included / note / tags

学会后怎么看项目：

- 看 [frontend/src/components/CandidateTable.tsx](/abs/path/d:/agent-ecommercial/frontend/src/components/CandidateTable.tsx)
- 再看 [frontend/src/api/research.ts](/abs/path/d:/agent-ecommercial/frontend/src/api/research.ts)
- 再回到 [backend/app/services/research_service.py](/abs/path/d:/agent-ecommercial/backend/app/services/research_service.py) 的 `update_candidates()`

看到什么程度算够用：

- 能把“前端 blur/save -> PATCH API -> 数据库更新 -> 再 GET 读回来”讲清楚

## 5. 当前阶段最关键的调用路径

### 候选商品生成路径

`POST /research/start`
-> `mock Research Agent`
-> `demo_dataset.py`
-> `product_snapshots`
-> job 进入 `waiting_candidate_confirmation`

### 候选商品展示路径

前端轮询 job 状态
-> 看到 `waiting_candidate_confirmation`
-> `GET /research/{job_id}/candidates`
-> 页面渲染候选表

### 候选商品编辑路径

前端修改 included / note / tags
-> `PATCH /research/{job_id}/candidates`
-> `ResearchService.update_candidates()`
-> PostgreSQL 更新
-> 前端拿到最新 candidates

## 6. 你现在必须能回答的问题

- 为什么 Phase 4 的候选表不是“纯前端假数据页面”？
- mock dataset 现在放在哪个文件里？
- 候选商品是哪个表在存？
- `included`、`user_note`、`manual_tags` 改动后，经过哪些文件落库？
- 为什么这一阶段还不用真实搜索结果，也依然值得做？

## 7. 这一阶段和整个系统的关系

Phase 3 解决的是“Agent 能跑”。Phase 4 解决的是“人能真实接住 Agent 的产出并修改它”。

从这一步开始，项目第一次具备了真正的业务操作面：  
不是只看 trace，而是能真的查看候选商品、修改候选商品、把确认结果存下来。

## 8. 下一步最值得补的阅读

如果你只看 10 分钟，我建议你看：

1. [backend/tests/test_candidate_api.py](/abs/path/d:/agent-ecommercial/backend/tests/test_candidate_api.py)
2. [backend/app/agent/research_agent.py](/abs/path/d:/agent-ecommercial/backend/app/agent/research_agent.py)
3. [backend/app/services/research_service.py](/abs/path/d:/agent-ecommercial/backend/app/services/research_service.py)
4. [frontend/src/pages/CandidatesPage.tsx](/abs/path/d:/agent-ecommercial/frontend/src/pages/CandidatesPage.tsx)
