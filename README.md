# Cross-Border Fashion Research Agent

This repository contains the phased MVP build for the cross-border fashion product research agent described in `architecture_dev_doc.pdf`.

## Phase 1 Scope

Phase 1 establishes the runnable project foundation:

- FastAPI backend with a health endpoint
- React + TypeScript + Vite frontend landing page
- Environment variable template
- Docker Compose development scaffold
- Owner-facing implementation and learning documentation

## Project Structure

- `backend/`: FastAPI backend foundation
- `frontend/`: React frontend foundation
- `docs/implementation/`: phase-by-phase execution records
- `docs/learning/`: owner learning guides
- `skills/`: reusable collaboration skills for this project

## Local Run

### Backend

```powershell
cd backend
C:\Users\a1882\AppData\Roaming\Python\Python311\Scripts\uv.exe sync --extra dev
C:\Users\a1882\AppData\Roaming\Python\Python311\Scripts\uv.exe run uvicorn app.main:app --reload
```

Health check:

```powershell
Invoke-WebRequest http://127.0.0.1:8000/health
```

### Frontend

```powershell
cd frontend
npm install
npm run dev
```

Open:

- `http://127.0.0.1:5173`

## Tests

### Backend tests

```powershell
cd backend
C:\Users\a1882\AppData\Roaming\Python\Python311\Scripts\uv.exe run pytest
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
