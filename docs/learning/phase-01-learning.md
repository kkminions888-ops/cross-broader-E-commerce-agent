# 项目技术学习路线 - Phase 01

日期：2026-04-30

## 1. 这份文档的目的

这份文档帮助项目 owner 理解 Phase 01 已经搭好的最小工程骨架，以及这些文件之间如何配合形成“能启动”的系统。

目标是让你能：

- 看懂前端和后端代码分别放在哪里
- 看懂最小入口文件和运行命令
- 理解健康检查为什么是第一阶段最重要的后端接口
- 知道后续所有功能会建立在这套骨架之上

## 2. 建议学习顺序

1. 先看仓库顶层目录和 `README.md`
2. 再看后端入口 `backend/app/main.py`
3. 再看健康检查接口 `backend/app/api/health.py`
4. 再看配置文件 `backend/app/core/config.py`
5. 然后看前端入口 `frontend/src/main.tsx`
6. 最后看页面组件 `frontend/src/App.tsx`

不要一开始学习数据库、Agent、LangGraph。这一阶段只需要理解“一个前后端项目怎样跑起来”。

## 3. P0：不会就根本看不懂项目

### 3.1 目录和入口文件

需要学到什么程度：

- 知道 `backend/` 是后端
- 知道 `frontend/` 是前端
- 知道 `README.md` 说明怎么运行
- 知道 `main.py` 和 `main.tsx` 都是入口

对应项目位置：

- `README.md`
- `backend/app/main.py`
- `frontend/src/main.tsx`

### 3.2 Python package 和 import

需要学到什么程度：

- 知道 `app` 是 Python 包
- 看懂 `from app.api.health import router`
- 知道不同文件是如何连接起来的

对应项目位置：

- `backend/app/main.py`
- `backend/app/api/health.py`
- `backend/app/core/config.py`

### 3.3 React 挂载入口

需要学到什么程度：

- 知道浏览器页面不是直接从 `App.tsx` 启动
- 知道 `main.tsx` 会把 React 挂载到 `index.html` 的 `root` 节点

对应项目位置：

- `frontend/index.html`
- `frontend/src/main.tsx`
- `frontend/src/App.tsx`

## 4. P1：不会就很难改代码

### 4.1 FastAPI 最小应用结构

需要学到什么程度：

- 知道 `FastAPI()` 是应用对象
- 知道路由需要通过 `include_router` 注册
- 知道 `/health` 是最小可验收接口

对应项目位置：

- `backend/app/main.py`
- `backend/app/api/health.py`

### 4.2 环境变量配置

需要学到什么程度：

- 知道配置不应该写死在业务代码里
- 知道 `.env.example` 是给开发者看的配置模板
- 知道 `config.py` 是统一读取配置的地方

对应项目位置：

- `backend/.env.example`
- `backend/app/core/config.py`

### 4.3 前端构建工具

需要学到什么程度：

- 知道 `Vite` 是前端开发服务器和构建工具
- 知道 `package.json` 定义依赖和脚本
- 知道 `npm run dev` 和 `npm run build` 的区别

对应项目位置：

- `frontend/package.json`
- `frontend/vite.config.ts`

## 5. P2：暂时不会也不影响推进

- TypeScript 更深入的类型系统
- CSS 更高级的布局能力
- Docker Compose 更复杂的服务编排

这些内容后面会逐步遇到，现在只要知道它们存在即可。

## 6. 当前阶段新增目录与文件作用

- `backend/`：后端代码和依赖管理目录
- `backend/app/main.py`：后端启动入口
- `backend/app/api/health.py`：最小健康检查接口
- `backend/app/core/config.py`：集中配置读取入口
- `backend/tests/test_health.py`：后端最小自动化测试
- `frontend/`：前端代码和依赖管理目录
- `frontend/src/main.tsx`：前端挂载入口
- `frontend/src/App.tsx`：页面主体组件
- `docker-compose.yml`：本地前后端编排骨架
- `README.md`：运行和验证说明

## 7. 关键调用路径

### 7.1 后端调用路径

启动命令：

`uv run uvicorn app.main:app --reload`

调用路径：

`uvicorn` -> `backend/app/main.py` -> `create_app()` -> `include_router(health_router)` -> `GET /health` -> `backend/app/api/health.py`

### 7.2 前端调用路径

启动命令：

`npm run dev`

调用路径：

`Vite` -> `frontend/index.html` -> `frontend/src/main.tsx` -> `App` 组件 -> `frontend/src/App.tsx`

## 8. 作为 owner 必须能回答的问题

- 后端从哪个文件启动？
- 前端从哪个文件开始渲染页面？
- 健康检查接口的地址是什么？
- 如果以后要加数据库配置，优先会放在哪个文件？
- `README.md`、`phase 文档`、`learning 文档` 分别负责什么？

## 9. 这一阶段和整个系统的关系

Phase 01 还没有真正实现选品研究功能。它的作用是先把“工程容器”搭起来。

后面的数据库、鉴权、Research Job、候选商品表、Report Agent，都会在这个基础上逐步增加。

如果你把这一阶段理解透了，后面每加一个功能，你都会更容易看懂它是挂在哪一层上的。

## 10. 下一步阅读建议

进入 Phase 02 前，建议你重点回看：

1. `backend/app/main.py`
2. `backend/app/api/health.py`
3. `backend/app/core/config.py`
4. `frontend/src/main.tsx`
5. `README.md`
