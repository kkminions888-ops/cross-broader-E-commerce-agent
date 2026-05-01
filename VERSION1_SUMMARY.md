# Version 1 Summary

## 1. 版本目标

`Version 1` 的目标不是完成最终智能 Agent，而是先把整个系统骨架、前后端闭环和可演示流程搭起来。

当前版本已经完成：

- 可运行的前端 + 后端 + 数据库工程骨架
- `Research Job` 状态机
- mock `Research Agent` 运行链路
- 候选商品确认闭环
- mock `Report Agent` 报告生成闭环
- real provider 配置骨架

## 2. 当前已经具备的能力

### 后端

- `FastAPI` 服务可运行
- `PostgreSQL + SQLAlchemy + Alembic` 可运行
- `research_jobs`、`agent_trace_steps`、`product_snapshots`、`research_reports` 已建模
- 支持以下核心接口：
  - `POST /research/start`
  - `GET /research/{job_id}/status`
  - `GET /research/{job_id}/candidates`
  - `PATCH /research/{job_id}/candidates`
  - `POST /research/{job_id}/report`
  - `GET /research/{job_id}/report`

### Agent Runtime

- 已有最小 `ReAct Runner`
- 已有 `Harness`
- 已有 `ToolRegistry`
- 已有 `Trace` 落库
- 已有 mock `Research Agent`
- 已有 mock `Report Agent`

### 前端

- 可启动 research job
- 可轮询 job 状态
- 可查看 trace
- 可查看候选商品表
- 可编辑候选商品
- 可生成报告草稿
- 可查看只读报告页

## 3. 当前可完整演示的流程

当前 `Version 1` 可以完整演示这条链路：

`输入研究方向`
-> `启动 mock research job`
-> `Research Agent 运行`
-> `生成候选商品`
-> `人工确认候选商品`
-> `生成报告草稿`
-> `查看报告`

## 4. 当前使用的数据与 Provider 状态

### 当前默认仍然使用

- mock 候选商品数据
- mock 报告生成数据
- mock `Research Agent` 决策路径

### 已完成但默认不强依赖

- `Qwen + SerpAPI` 的最小真实 provider 骨架
- `.env` 配置读取
- mock / real provider 切换能力

## 5. 当前还没有完成的部分

`Version 1` 还没有完成真正的 Agent 智能能力，主要包括：

- 高热度 / 高机会 / 高风险判断
- 动态搜索规划
- 是否继续搜 / 停止搜 / 换 query 的智能决策
- 更复杂的 tool calling strategy
- memory / RAG
- embedding / vector retrieval
- Firecrawl 接入
- 真实 LLM 驱动下的稳定 reasoning
- 复杂评分器
- evidence-constrained 推理增强

## 6. 当前版本的定位

这个版本的定位是：

- 先把系统跑起来
- 先把前后端闭环跑通
- 先把 demo 跑通
- 先把工程结构和阶段文档建立好

它更像是：

`Agent 系统骨架版 Version 1`

而不是：

`最终智能版 Agent`

## 7. 当前项目最重要的目录

- `backend/`
  后端、Agent Runtime、数据库、API
- `frontend/`
  前端页面和交互
- `docs/implementation/`
  每个 phase 的 Plan / Result
- `docs/learning/`
  每个 phase 的 owner 学习文档
- `docs/manual-testing-bugs.md`
  人工测试发现的 bug 记录
- `how_to_conduct`
  项目启动方式

## 8. 当前版本建议的 GitHub 描述

可以把当前版本描述为：

> A phased MVP for a cross-border fashion product research agent, with a working frontend/backend/database stack, mock research workflow, candidate confirmation loop, report generation loop, and real-provider integration skeleton.

## 9. 推送前建议确认

推 GitHub 前建议确认：

- 项目能正常启动
- `backend/.env` 没有被提交
- `frontend/node_modules` 没有被提交
- `.venv` 没有被提交
- 当前文档都已在仓库中

## 10. 下一阶段方向

后续可以从两个方向继续：

1. 继续接真实 Provider
2. 进入 `Agent 智能设计 / MVP 2`

如果以产品价值优先，建议下一步先进入：

`Agent 智能设计`
