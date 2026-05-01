# 项目技术学习路线 - Phase 06

日期：2026-04-30

## 1. 这份文档的目的

这份文档只帮助你看懂 `Phase 6` 最重要的变化：

- 真实 Provider 是怎么接进现有后端骨架的
- 为什么这一步先做配置骨架和 provider 切换，而不是直接做复杂智能
- 你后面应该去哪里填 API Key

学完后，你至少应该能说清楚：
`Phase 6 让系统具备了切换 mock / real provider 的能力，但这不等于 Agent 智能已经做强。`

## 2. 本阶段建议阅读顺序

按这个顺序最容易看懂：

1. [backend/tests/test_real_provider_config.py](/abs/path/d:/agent-ecommercial/backend/tests/test_real_provider_config.py)
2. [backend/.env.example](/abs/path/d:/agent-ecommercial/backend/.env.example)
3. [backend/app/core/config.py](/abs/path/d:/agent-ecommercial/backend/app/core/config.py)
4. [backend/app/agent/research_agent.py](/abs/path/d:/agent-ecommercial/backend/app/agent/research_agent.py)
5. [backend/app/providers/qwen_provider.py](/abs/path/d:/agent-ecommercial/backend/app/providers/qwen_provider.py)
6. [backend/app/providers/serpapi_provider.py](/abs/path/d:/agent-ecommercial/backend/app/providers/serpapi_provider.py)
7. [backend/app/tools/registry.py](/abs/path/d:/agent-ecommercial/backend/app/tools/registry.py)
8. [backend/app/tools/search_provider.py](/abs/path/d:/agent-ecommercial/backend/app/tools/search_provider.py)

## 3. P0：现在必须看懂的点

### 3.1 为什么先做 `.env.example`

你需要学到什么程度：

- 知道真实 key 不应该发在聊天里
- 知道 `.env.example` 是模板，不放真实值
- 知道 `backend/.env` 才是你本地实际填写 key 的地方

学会后怎么看项目：

- 先看 [backend/.env.example](/abs/path/d:/agent-ecommercial/backend/.env.example)
- 再看 [.gitignore](/abs/path/d:/agent-ecommercial/.gitignore)

够用标准：

- 你能说出“哪个文件可以提交，哪个文件不能提交”

### 3.2 mock / real provider 是怎么切换的

你需要学到什么程度：

- 知道不是改一堆业务代码来切换
- 知道切换逻辑集中在 `research_agent.py`
- 知道有 key 且配置为 real 时才会走真实 provider

学会后怎么看项目：

- 看 [backend/app/agent/research_agent.py](/abs/path/d:/agent-ecommercial/backend/app/agent/research_agent.py)
- 重点看 `build_research_runtime()`

够用标准：

- 你能解释“什么时候走 mock，什么时候走 real”

### 3.3 为什么这一步还不等于 Agent 智能已经完成

你需要学到什么程度：

- 知道真实 Provider 解决的是“接真实外部能力”
- 知道它不等于“会更聪明地判断热度、继续搜索、做规划”

学会后怎么看项目：

- 看 [backend/app/providers/qwen_provider.py](/abs/path/d:/agent-ecommercial/backend/app/providers/qwen_provider.py)
- 再看 [backend/app/providers/serpapi_provider.py](/abs/path/d:/agent-ecommercial/backend/app/providers/serpapi_provider.py)

够用标准：

- 你能清楚区分“真实数据接入”和“智能设计增强”

## 4. P1：重要，但可以跟着项目慢慢补

### 4.1 为什么搜索工具层要抽象

你需要学到什么程度：

- 知道工具本身不应该写死 mock 搜索
- 知道 `ToolRegistry` 现在会注入搜索 provider

学会后怎么看项目：

- 看 [backend/app/tools/registry.py](/abs/path/d:/agent-ecommercial/backend/app/tools/registry.py)
- 再看 [backend/app/tools/search_provider.py](/abs/path/d:/agent-ecommercial/backend/app/tools/search_provider.py)

够用标准：

- 你能说出搜索结果是通过哪一层注入进 Agent 的

### 4.2 为什么要先做 fallback

你需要学到什么程度：

- 知道没有 key 时系统仍要能跑
- 知道我们不能让整个项目因为外部服务没配好就直接失效

学会后怎么看项目：

- 看 [backend/tests/test_real_provider_config.py](/abs/path/d:/agent-ecommercial/backend/tests/test_real_provider_config.py)

够用标准：

- 你能说出“没 key 时系统会怎样”

## 5. 当前阶段最关键的调用路径

### mock / real 选择路径

`get_settings()`
-> `build_research_runtime()`
-> 选择 `MockLLMActionDecider` 或 `QwenActionDecider`
-> 选择 `MockSearchProvider` 或 `SerpAPISearchProvider`

### 真实搜索工具路径

`Research Agent`
-> `ToolRegistry.for_research_agent(search_provider=...)`
-> `build_search_public_web_tool(...)`
-> `search_provider.search(...)`

## 6. 你现在必须能回答的问题

- `backend/.env.example` 和 `backend/.env` 的区别是什么？
- 为什么 key 不能直接发到聊天里？
- 真实 provider 的切换逻辑在哪个文件？
- 没有 key 的时候，系统会怎样？
- 为什么接入真实 Provider 后，Agent 还不一定“更聪明”？

## 7. 这一阶段和整个系统的关系

`Phase 6` 让你的 `Version 1` 首次具备了从 mock 世界过渡到真实外部世界的能力。它解决的是工程接入问题，不是最终的 Agent 智能问题。

完成这一阶段后，你就可以在本地填入 key，验证真实 `Qwen + SerpAPI` 能进入现有 Agent 骨架。

## 8. 下一步最值得看的文件

如果你只看 10 分钟，我建议你看：

1. [backend/tests/test_real_provider_config.py](/abs/path/d:/agent-ecommercial/backend/tests/test_real_provider_config.py)
2. [backend/app/agent/research_agent.py](/abs/path/d:/agent-ecommercial/backend/app/agent/research_agent.py)
3. [backend/.env.example](/abs/path/d:/agent-ecommercial/backend/.env.example)
4. [backend/app/providers/qwen_provider.py](/abs/path/d:/agent-ecommercial/backend/app/providers/qwen_provider.py)
