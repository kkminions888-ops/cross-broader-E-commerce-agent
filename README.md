# Cross-Border Fashion Research Agent

This repository contains the phased MVP build for the cross-border fashion product research agent described in `architecture_dev_doc.pdf`.

## Current Scope

The repository currently includes:

- Phase 1 foundation: FastAPI health endpoint and React landing page
- Phase 2 backend skeleton: PostgreSQL, SQLAlchemy, Alembic, research job models, and research job API
- Phase 3 mock agent runtime: async mock research agent, ReAct runner, tool registry, harness, and trace logging
- Phase 4 candidate workflow: real candidate persistence and APIs backed by a demo mock dataset
- Phase 5 report workflow: real report persistence and APIs backed by a mock report agent
- Phase 6 real provider skeleton: configurable `Qwen + SerpAPI` minimum path with mock fallback
- Owner-facing implementation and learning documentation

## Project Structure

- `backend/`: FastAPI backend foundation
- `frontend/`: React frontend foundation
- `docs/implementation/`: phase-by-phase execution records
- `docs/learning/`: owner learning guides
- `skills/`: reusable collaboration skills for this project

## Local Run

### Database

```powershell
docker compose up -d postgres --wait
```

The project PostgreSQL service is exposed on `127.0.0.1:55432`.

### Backend

```powershell
cd backend
C:\Users\a1882\AppData\Roaming\Python\Python311\Scripts\uv.exe sync --extra dev
C:\Users\a1882\AppData\Roaming\Python\Python311\Scripts\uv.exe run alembic upgrade head
C:\Users\a1882\AppData\Roaming\Python\Python311\Scripts\uv.exe run uvicorn app.main:app --reload --port 8010
```

Optional real provider setup:

1. Copy [backend/.env.example](/abs/path/d:/agent-ecommercial/backend/.env.example) to `backend/.env`
2. Fill in:
   - `LLM_PROVIDER=qwen`
   - `SEARCH_PROVIDER=serpapi`
   - `DASHSCOPE_API_KEY=...`
   - `SERPAPI_API_KEY=...`

If these values are not filled, the backend will continue to use the existing mock provider path.

Health check:

```powershell
Invoke-WebRequest http://127.0.0.1:8010/health
```

Create a research job:

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8010/research/start -ContentType "application/json" -Body '{"user_query":"toddler boys pants","target_market":"US"}'
```

Query job status:

```powershell
Invoke-RestMethod http://127.0.0.1:8010/research/<job_id>/status
```

In Phase 3, the returned job starts as `created`, then the backend mock agent runs in the background and eventually moves the job to `waiting_candidate_confirmation`.

Load candidates:

```powershell
Invoke-RestMethod http://127.0.0.1:8010/research/<job_id>/candidates
```

Update candidates:

```powershell
Invoke-RestMethod -Method Patch -Uri http://127.0.0.1:8010/research/<job_id>/candidates -ContentType "application/json" -Body '{"updates":[{"id":"<candidate_id>","included":false,"user_note":"owner-verified","manual_tags":["phase4","keep-eye-on"]}]}'
```

Generate a report draft:

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8010/research/<job_id>/report
```

Load the report draft:

```powershell
Invoke-RestMethod http://127.0.0.1:8010/research/<job_id>/report
```

### Frontend

```powershell
cd frontend
npm install
npm run dev
```

Open:

- `http://127.0.0.1:5173/candidates`
- `http://127.0.0.1:5173/report/<job_id>`

## Tests

### Backend tests

```powershell
cd backend
d:\agent-ecommercial\backend\.venv\Scripts\python.exe -m pytest
```

### Frontend build verification

```powershell
cd frontend
npm run build
```

## Docker Compose

Validate the compose file:

```powershell
docker compose config
```
