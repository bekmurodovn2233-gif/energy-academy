# TEST_READY.md — ENERGY ENGINEERING ACADEMY E2E Suite Ready

**Status**: **READY FOR M6 LIVE EXECUTION**  
**Architecture**: Strictly Opaque-Box (Zero imports from `backend/`, `app/`, or `frontend/`)  
**Specification Reference**: `TEST_INFRA.md` & `PROJECT.md`

---

## 1. Exact Runner Commands

Run from `/home/antigravity/energy-engineering-academy`:

### Unified CLI Runner (`e2e/run_e2e.py`)
```bash
# Collect all tests (static verification)
python3 e2e/run_e2e.py --collect-only

# Run ALL Tiers (1–4, API + Browser) against default local servers
python3 e2e/run_e2e.py --tier all

# Run individual tiers
python3 e2e/run_e2e.py --tier 1
python3 e2e/run_e2e.py --tier 2
python3 e2e/run_e2e.py --tier 3
python3 e2e/run_e2e.py --tier 4

# Run API-only tests (excluding Playwright browser tests)
python3 e2e/run_e2e.py --tier all --no-browser

# Override target URLs
python3 e2e/run_e2e.py --tier all --api-url http://localhost:8000/api/v1 --web-url http://localhost:5173
```

### Direct `pytest` Commands
```bash
python3 -m pytest -c e2e/pytest.ini e2e/ --collect-only
python3 -m pytest -c e2e/pytest.ini e2e/ -m tier1
python3 -m pytest -c e2e/pytest.ini e2e/ -m tier2
python3 -m pytest -c e2e/pytest.ini e2e/ -m tier3
python3 -m pytest -c e2e/pytest.ini e2e/ -m tier4
python3 -m pytest -c e2e/pytest.ini e2e/ -m browser
```

### Environment Variables
- `EEA_API_BASE_URL` (default: `http://localhost:8000/api/v1`)
- `EEA_WEB_BASE_URL` (default: `http://localhost:5173`)
- `EEA_ADMIN_EMAIL` / `EEA_ADMIN_PASSWORD` (optional seeded admin credentials for admin HITL approval flow)
- `EEA_HTTP_TIMEOUT` (default: `45` seconds; research endpoints use extended timeout)

---

## 2. Verified Test Counts by Tier

| Tier | Marker | File | Collected Tests | Description |
|------|--------|------|-----------------|-------------|
| **Tier 1** | `-m tier1` | `e2e/test_tier1_features.py` | **17** (15 API + 2 Browser) | Isolated happy-path coverage for 100% of F1–F15 |
| **Tier 2** | `-m tier2` | `e2e/test_tier2_boundaries.py` | **23** | 422 physical bounds, 401/403 Auth/RBAC, revoked refresh token, cross-user IDOR, copyright `excerpt_only`, formula/SI preservation, blank query rejections |
| **Tier 3** | `-m tier3` | `e2e/test_tier3_journeys.py` | **3** | Multi-step cross-feature workflows (Learning+Calc+Progress; 3D Lab+AI Tutor; Research+KB+Cited RAG) |
| **Tier 4** | `-m tier4` | `e2e/test_tier4_scenarios.py` | **8** (7 API + 1 Browser) | All 8 Real-World Engineering & Full-Stack Browser Scenarios |
| **Total** | *(all)* | `e2e/` | **51** | **0 collection errors, 0 warnings, 0 forbidden imports** |

---

## 3. Feature Coverage Checklist (F1–F15)

- [x] **F1**: Monorepo & PostgreSQL+pgvector Health (`GET /api/v1/health`)
- [x] **F2**: Secure Auth, RBAC, Refresh Rotation & Logout (`/api/v1/auth/*`)
- [x] **F3**: Design System, UZ/RU/EN i18n & Core Pages (Playwright `/` UZ/RU/EN, `/login`, `/register`, `/dashboard`)
- [x] **F4**: Courses, Lessons, Server-Graded Quizzes & Progress (`/api/v1/courses/*`, `/api/v1/progress/summary`)
- [x] **F5**: Thermal Power Engineering Calculator & History (`POST /calculators/thermal`, `GET/DELETE /calculators/history`)
- [x] **F6**: Solar Energy Engineering Calculator & Uzbekistan PSH Regions (`GET /calculators/solar/regions`, `POST /calculators/solar`)
- [x] **F7**: Electrical Power Engineering Calculator (`POST /calculators/electrical`)
- [x] **F8**: ISO 50002 Energy Audit Calculator (`POST /calculators/audit`)
- [x] **F9**: Interactive 3D Laboratory Sessions (`thermal_turbine`, `solar_tracker`, `substation_110kv` via `/api/v1/labs/sessions`)
- [x] **F10**: Classic AI Engineering Tutor (`/api/v1/ai-tutor/*`)
- [x] **F11**: Autonomous Research Engine Live APIs (`POST /research/search`, `POST /research/ask`)
- [x] **F12**: 7 Specialized AI Agents & 12-Step Pipeline (`POST/GET /research/jobs`, `POST /research/translate`, `GET /research/translations`, copyright `excerpt_only`)
- [x] **F13**: PostgreSQL + pgvector Knowledge Base & Cited RAG (`GET /research/documents`, `POST /research/kb/search`, `POST /research/tutor/query`)
- [x] **F14**: Central AI Agent Orchestrator & HITL Approval Queue (`GET /research/monitor/activity`, `GET/POST /research/approvals`)
- [x] **F15**: AI Research Center UI (Playwright `/research-center` & full-stack smoke scenario)

---

## 4. Pre-M6 Verification Sign-Off
- `python3 -m py_compile e2e/*.py` → **PASS** (exit 0)
- `python3 -m pytest -c e2e/pytest.ini e2e/ --collect-only` → **PASS** (51 tests collected, 0 errors, 0 warnings)
- `python3 e2e/run_e2e.py --collect-only` → **PASS** (51 tests collected, strict-marker & exit-code propagation verified)
- Opaque-Box AST Isolation Audit → **PASS** (0 imports from `backend`, `app`, `frontend`, `sqlalchemy`, or `fastapi`)
- Verification Wave Verdicts: Primary Reviewer **APPROVE**, Secondary Reviewer **APPROVE**, Adversarial Challenger **CONFIRMED**, Forensic Integrity Auditor **CLEAN**.
