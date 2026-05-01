# 项目技术学习路线 - Phase 02

日期：2026-04-30

## 1. 这份文档的目的

这份文档只帮助你看懂 `Phase 2` 新增的“有状态后端”部分，不追求把数据库和后端框架全部讲完。

这阶段学完后，你应该能回答：

- research job 是怎么写进数据库的
- 为什么模型、schema、service、api 要拆开
- 一次 `POST /research/start` 经过了哪些文件
- Alembic 和 SQLAlchemy 在这个项目里各负责什么

## 2. 本阶段建议阅读顺序

按下面顺序看最省力：

1. [backend/app/api/research.py](/abs/path/d:/agent-ecommercial/backend/app/api/research.py)
2. [backend/app/services/research_service.py](/abs/path/d:/agent-ecommercial/backend/app/services/research_service.py)
3. [backend/app/models/research_job.py](/abs/path/d:/agent-ecommercial/backend/app/models/research_job.py)
4. [backend/app/models/agent_trace_step.py](/abs/path/d:/agent-ecommercial/backend/app/models/agent_trace_step.py)
5. [backend/app/schemas/research.py](/abs/path/d:/agent-ecommercial/backend/app/schemas/research.py)
6. [backend/app/db/session.py](/abs/path/d:/agent-ecommercial/backend/app/db/session.py)
7. [backend/alembic/versions/20260430_01_create_research_job_and_trace_tables.py](/abs/path/d:/agent-ecommercial/backend/alembic/versions/20260430_01_create_research_job_and_trace_tables.py)
8. [backend/tests/test_research_api.py](/abs/path/d:/agent-ecommercial/backend/tests/test_research_api.py)

先不要急着看 `docker-compose.yml` 或 `alembic/env.py` 的所有细节，先把主调用链看懂。

## 3. P0：现在必须看懂的点

### 3.1 API、Service、Model、Schema 是怎么分工的

你需要学到什么程度：

- 能区分 `api` 是接 HTTP 请求
- 能区分 `service` 是写业务动作
- 能区分 `model` 是数据库表结构
- 能区分 `schema` 是接口输入输出结构

学会后怎么看项目：

- 先看 [research.py](/abs/path/d:/agent-ecommercial/backend/app/api/research.py)
- 再看 [research_service.py](/abs/path/d:/agent-ecommercial/backend/app/services/research_service.py)
- 然后看 [research_job.py](/abs/path/d:/agent-ecommercial/backend/app/models/research_job.py)
- 最后回到 [research.py](/abs/path/d:/agent-ecommercial/backend/app/schemas/research.py)

你看到这里时要能说出：

- 请求先到 API
- API 调 service
- service 用 model 写数据库
- API 最终按 schema 把结果返回出去

### 3.2 `POST /research/start` 的真实调用路径

你需要学到什么程度：

- 能顺着一次创建 job 的链路走完
- 能知道 `job_id` 是在哪里生成的
- 能知道 mock trace 是在哪里插入的

学会后怎么看项目：

- 从 [backend/tests/test_research_api.py](/abs/path/d:/agent-ecommercial/backend/tests/test_research_api.py) 的 `test_start_research_job_returns_created_job` 开始
- 跳到 [backend/app/api/research.py](/abs/path/d:/agent-ecommercial/backend/app/api/research.py) 的 `start_research_job`
- 再看 [backend/app/services/research_service.py](/abs/path/d:/agent-ecommercial/backend/app/services/research_service.py) 的 `create_research_job`
- 最后看 [backend/app/models/research_job.py](/abs/path/d:/agent-ecommercial/backend/app/models/research_job.py) 和 [backend/app/models/agent_trace_step.py](/abs/path/d:/agent-ecommercial/backend/app/models/agent_trace_step.py)

看到什么程度算够用：

- 知道 `ResearchJob` 和 `AgentTraceStep` 是一次一起落库的
- 知道 `job_id` 由模型默认值生成
- 知道 trace 在这个阶段只是 mock 的“job_created”记录

### 3.3 数据库会话是怎么传进来的

你需要学到什么程度：

- 知道为什么 API 里没有自己手写数据库连接
- 知道 `Depends(get_db_session)` 的作用
- 知道 session 最后为什么会被关闭

学会后怎么看项目：

- 看 [backend/app/db/session.py](/abs/path/d:/agent-ecommercial/backend/app/db/session.py)
- 再看 [backend/app/api/research.py](/abs/path/d:/agent-ecommercial/backend/app/api/research.py)

看到什么程度算够用：

- 知道 `SessionLocal` 是 session 工厂
- 知道每次请求会拿到一个 session
- 知道 API 通过依赖注入拿到 session，而不是全局乱用

## 4. P1：很重要，但可以跟着项目慢慢补

### 4.1 SQLAlchemy 模型和 PostgreSQL 表的对应关系

你需要学到什么程度：

- 能看懂 `mapped_column(...)`
- 能看懂主键、外键、字符串、时间字段
- 能看懂 `relationship(...)` 只是让 Python 层访问更方便

学会后怎么看项目：

- 先看 [research_job.py](/abs/path/d:/agent-ecommercial/backend/app/models/research_job.py)
- 再看 [agent_trace_step.py](/abs/path/d:/agent-ecommercial/backend/app/models/agent_trace_step.py)
- 然后对照 [迁移文件](/abs/path/d:/agent-ecommercial/backend/alembic/versions/20260430_01_create_research_job_and_trace_tables.py)

看到什么程度算够用：

- 能指出哪个字段会进 `research_jobs`
- 能指出哪个字段会进 `agent_trace_steps`
- 能说出两个表通过 `job_id` 关联

### 4.2 Alembic 为什么存在

你需要学到什么程度：

- 知道 Alembic 不是业务代码
- 知道它是“把表结构改动正式应用到数据库”的工具
- 知道模型文件改了，不等于数据库就自动变了

学会后怎么看项目：

- 先看 [backend/alembic/versions/20260430_01_create_research_job_and_trace_tables.py](/abs/path/d:/agent-ecommercial/backend/alembic/versions/20260430_01_create_research_job_and_trace_tables.py)
- 再看 [backend/alembic/env.py](/abs/path/d:/agent-ecommercial/backend/alembic/env.py)

看到什么程度算够用：

- 知道 `upgrade()` 是建表
- 知道 `downgrade()` 是回滚
- 知道 `alembic upgrade head` 是把最新结构应用到数据库

### 4.3 测试为什么能跑得快

你需要学到什么程度：

- 知道真实开发用 PostgreSQL
- 知道测试里为了快和稳定，当前 API 测试用了独立 sqlite 临时库
- 知道这不等于项目放弃 PostgreSQL，只是测试策略

学会后怎么看项目：

- 看 [backend/tests/conftest.py](/abs/path/d:/agent-ecommercial/backend/tests/conftest.py)
- 重点看 `db_session` 和 `client` fixture

看到什么程度算够用：

- 能解释“为什么测试没有要求先起 Docker”
- 能解释“为什么真实迁移还是要用 PostgreSQL 再验一次”

## 5. 当前阶段最关键的调用路径

### 创建 research job

`POST /research/start`
-> `backend/app/api/research.py`
-> `ResearchService.create_research_job()`
-> `ResearchJob` / `AgentTraceStep`
-> `session.commit()`
-> 返回 `job_id` 和 `status`

### 查询 research job 状态

`GET /research/{job_id}/status`
-> `backend/app/api/research.py`
-> `ResearchService.get_research_job_status()`
-> 查询 `research_jobs` 和关联 `trace_steps`
-> 转成 `ResearchJobStatusRead`
-> 返回 JSON

### 迁移建表

`alembic upgrade head`
-> `backend/alembic/env.py`
-> 读取 `Base.metadata`
-> 执行版本文件里的 `upgrade()`
-> PostgreSQL 出现 `research_jobs`、`agent_trace_steps`、`alembic_version`

## 6. 你现在必须能回答的问题

- `POST /research/start` 是在哪个文件接住的？
- 真正写数据库的是哪个文件、哪个方法？
- `job_id` 是哪里生成的？
- `schema` 和 `model` 的差别是什么？
- 为什么这阶段既有 PostgreSQL 验证，又有 sqlite 测试？
- 如果以后要给 job 增一个字段，你大概率要改哪三类文件？

## 7. 这一阶段和整个系统的关系

Phase 1 只是把项目跑起来。Phase 2 则让系统第一次“记住东西”。

从这一阶段开始，后面的 Research Agent、候选商品表、Report Agent、反馈和收藏，都不再是纯页面或纯函数，而是会落在这套数据库模型、API 和状态机基础上。

## 8. 下一步最值得补的阅读

如果你只愿意再多看 15 分钟，我建议你按这个顺序复习：

1. [backend/tests/test_research_api.py](/abs/path/d:/agent-ecommercial/backend/tests/test_research_api.py)
2. [backend/app/api/research.py](/abs/path/d:/agent-ecommercial/backend/app/api/research.py)
3. [backend/app/services/research_service.py](/abs/path/d:/agent-ecommercial/backend/app/services/research_service.py)
4. [backend/app/models/research_job.py](/abs/path/d:/agent-ecommercial/backend/app/models/research_job.py)
