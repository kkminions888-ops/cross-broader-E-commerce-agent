# Manual Testing Bugs

## 2026-05-01 - Frontend `fail to fetch` when starting mock research

### Symptom

- On `http://127.0.0.1:5173/candidates`
- Clicking `Run Mock Research` showed `fail to fetch`

### Root Cause

- Backend was running normally
- Browser request from frontend `5173` to backend was initially blocked by missing CORS configuration
- A second issue was found during verification:
  - `127.0.0.1:8000` was already occupied by another local project
  - frontend requests were hitting the wrong backend service

### Fix

- Added FastAPI `CORSMiddleware` in [backend/app/main.py](/abs/path/d:/agent-ecommercial/backend/app/main.py)
- Allowed origins:
  - `http://127.0.0.1:5173`
  - `http://localhost:5173`
- Moved this project backend from port `8000` to `8010`
- Updated frontend API base URL to `http://127.0.0.1:8010`
- Added regression test:
  - [backend/tests/test_cors.py](/abs/path/d:/agent-ecommercial/backend/tests/test_cors.py)

### Verification

- CORS test passed
- Backend full test suite passed: `12 passed`
- Frontend should now call the correct backend service on `8010`
