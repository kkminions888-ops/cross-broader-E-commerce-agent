# 项目技术学习路线 - Phase 05

日期：2026-04-30

## 1. 这份文档的目的

这份文档只帮助你看懂 `Phase 5` 的核心变化：

- 候选商品确认后，系统怎么生成报告草稿
- 报告为什么现在已经是“真实后端能力”
- 前端报告页是怎么把数据库里的报告读出来的

学完这一阶段后，你至少应该能说清楚：
`候选确认是输入，Report Agent 负责组装报告，报告最后真实保存在数据库里。`

## 2. 本阶段建议阅读顺序

按这个顺序最容易串起来：

1. [backend/tests/test_report_api.py](/abs/path/d:/agent-ecommercial/backend/tests/test_report_api.py)
2. [backend/app/api/research.py](/abs/path/d:/agent-ecommercial/backend/app/api/research.py)
3. [backend/app/services/research_service.py](/abs/path/d:/agent-ecommercial/backend/app/services/research_service.py)
4. [backend/app/agent/report_agent.py](/abs/path/d:/agent-ecommercial/backend/app/agent/report_agent.py)
5. [backend/app/models/research_report.py](/abs/path/d:/agent-ecommercial/backend/app/models/research_report.py)
6. [frontend/src/pages/CandidatesPage.tsx](/abs/path/d:/agent-ecommercial/frontend/src/pages/CandidatesPage.tsx)
7. [frontend/src/pages/ReportPage.tsx](/abs/path/d:/agent-ecommercial/frontend/src/pages/ReportPage.tsx)
8. [frontend/src/api/research.ts](/abs/path/d:/agent-ecommercial/frontend/src/api/research.ts)

## 3. P0：现在必须看懂的点

### 3.1 报告为什么已经是“系统真实”

你需要学到什么程度：

- 知道报告不是前端临时拼出来的
- 知道报告会写进 `research_reports`
- 知道前端报告页是从真实 API 读回来的

学会后怎么看项目：

- 先看 [backend/app/models/research_report.py](/abs/path/d:/agent-ecommercial/backend/app/models/research_report.py)
- 再看 [backend/app/services/research_service.py](/abs/path/d:/agent-ecommercial/backend/app/services/research_service.py) 里的 `generate_report()` 和 `get_report()`

够用标准：

- 你能说出“报告现在存在哪里”
- 你能指出“生成报告的核心后端入口”在哪

### 3.2 `Report Agent` 现在到底做了什么

你需要学到什么程度：

- 知道它现在不是接真实 LLM 写报告
- 知道它是用已确认 candidates 和 demo blueprint 组装稳定报告草稿
- 知道它和 `Research Agent` 的职责不同

学会后怎么看项目：

- 看 [backend/app/agent/report_agent.py](/abs/path/d:/agent-ecommercial/backend/app/agent/report_agent.py)
- 再对照 [backend/app/providers/demo_dataset.py](/abs/path/d:/agent-ecommercial/backend/app/providers/demo_dataset.py)

够用标准：

- 你能说出 `Report Agent` 的输入是什么
- 你能说出 `Report Agent` 的输出是什么

### 3.3 候选确认为什么是报告生成的前提

你需要学到什么程度：

- 知道报告不是对全部 candidates 生效，而是对 `included=True` 的候选生效
- 知道 owner note 会进入报告里的 `owner_signals`

学会后怎么看项目：

- 看 [backend/tests/test_report_api.py](/abs/path/d:/agent-ecommercial/backend/tests/test_report_api.py)
- 再看 [backend/app/services/research_service.py](/abs/path/d:/agent-ecommercial/backend/app/services/research_service.py)

够用标准：

- 你能说出“为什么报告生成前要先做候选确认”
- 你能说出 `included` 和 `user_note` 对报告有什么影响

## 4. P1：重要，但可以跟着项目慢慢补

### 4.1 为什么报告内容要拆成结构化字段

你需要学到什么程度：

- 知道我们没有把报告存成一大段自由文本
- 知道 `summary_points`、`risk_flags`、`owner_signals`、`hero_products` 是为了前端更稳定展示

学会后怎么看项目：

- 看 [backend/app/schemas/report.py](/abs/path/d:/agent-ecommercial/backend/app/schemas/report.py)
- 再看 [frontend/src/pages/ReportPage.tsx](/abs/path/d:/agent-ecommercial/frontend/src/pages/ReportPage.tsx)

够用标准：

- 你能解释“为什么现在先做结构化只读报告页，而不是富文本编辑器”

### 4.2 为什么这一步先做同步生成也没问题

你需要学到什么程度：

- 知道 `Phase 5` 的目标是闭环先成立
- 知道现在重点不是长时间异步推理，而是把 report 数据路径做实

学会后怎么看项目：

- 直接看 [backend/app/api/research.py](/abs/path/d:/agent-ecommercial/backend/app/api/research.py)
- 重点看 `POST /research/{job_id}/report`

够用标准：

- 你能解释“为什么现在先把报告闭环做出来，比先做复杂智能更重要”

## 5. 当前阶段最关键的调用路径

### 报告生成路径

`CandidatesPage`
-> `generateReport(jobId)`
-> `POST /research/{job_id}/report`
-> `ResearchService.generate_report()`
-> `Report Agent`
-> `research_reports`

### 报告展示路径

`ReportPage`
-> `useReport(jobId)`
-> `GET /research/{job_id}/report`
-> `ResearchService.get_report()`
-> 前端渲染只读报告页

## 6. 你现在必须能回答的问题

- 报告现在是保存在前端状态里，还是数据库里？
- `Report Agent` 现在是真实 LLM，还是受控 mock 生成？
- 候选页里哪个动作会触发报告生成？
- 报告页为什么能刷新后还在？
- 为什么 `Phase 5` 先做只读页而不是复杂编辑器？

## 7. 这一阶段和整个系统的关系

`Phase 4` 解决的是“人能确认候选商品”，`Phase 5` 解决的是“系统能基于确认结果输出第一版报告草稿”。

从这一阶段开始，项目第一次具备真正完整的 `MVP` 主链路：
`输入研究方向 -> Agent 产出候选 -> 人确认候选 -> 系统生成报告`

## 8. 下一步最值得看的文件

如果你只看 10 分钟，我建议你看：

1. [backend/tests/test_report_api.py](/abs/path/d:/agent-ecommercial/backend/tests/test_report_api.py)
2. [backend/app/services/research_service.py](/abs/path/d:/agent-ecommercial/backend/app/services/research_service.py)
3. [backend/app/agent/report_agent.py](/abs/path/d:/agent-ecommercial/backend/app/agent/report_agent.py)
4. [frontend/src/pages/ReportPage.tsx](/abs/path/d:/agent-ecommercial/frontend/src/pages/ReportPage.tsx)
