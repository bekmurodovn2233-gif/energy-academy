# TEST_INFRA.md — ENERGY ENGINEERING ACADEMY (Opaque-Box E2E Suite)

## 1. Purpose & Opaque-Box Isolation
This document specifies the independent, requirement-driven End-to-End (E2E) test infrastructure for **ENERGY ENGINEERING ACADEMY** (`/home/antigravity/energy-engineering-academy/e2e/`).

**Strict Opaque-Box Contract**:
- Tests interact **exclusively** with the running FastAPI backend (`EEA_API_BASE_URL`, default `http://localhost:8000/api/v1`) via HTTP (`httpx`) and the running Frontend SPA (`EEA_WEB_BASE_URL`, default `http://localhost:5173`) via headless Chromium (`playwright`).
- **Zero internal imports**: No file under `e2e/` may import from `backend`, `app`, or `frontend/src`.
- All requests, payloads, enum values, status codes, and UI routes are derived strictly from `PROJECT.md` and `ORIGINAL_REQUEST.md`.

---

## 2. Feature Inventory Mapped to `PROJECT.md` (F1–F15)

| Feature | Name | Primary Endpoints / UI Routes | E2E Tiers |
|---------|------|-------------------------------|-----------|
| **F1** | Monorepo & PostgreSQL+pgvector Infra | `GET /api/v1/health` (`status`, `database`, `pgvector`, `ai_mode`) | T1 |
| **F2** | Secure Auth & RBAC | `POST /auth/register`, `POST /auth/login`, `POST /auth/refresh`, `POST /auth/logout`, `GET /auth/me`, `PATCH /auth/me`; roles `student`/`engineer`/`admin`; `preferred_lang` (`uz`/`ru`/`en`) | T1, T2, T3, T4 |
| **F3** | Design System, i18n (UZ/RU/EN) & Core Pages | `/`, `/login`, `/register`, `/dashboard`, `/profile`; UZ/RU/EN switcher, theme toggle, responsive layout | T1, T4 |
| **F4** | Courses, Lessons, Quizzes & Progress | `GET /courses`, `GET /courses/{slug}`, `GET /courses/lessons/{id}`, `POST /courses/lessons/{id}/complete`, `POST /courses/lessons/{id}/quiz`, `GET /progress/summary`, `POST /courses` (admin) | T1, T2, T3, T4 |
| **F5** | Thermal Power Engineering Module | `POST /calculators/thermal`, `GET/DELETE /calculators/history`, Rankine cycle & sensitivity curves | T1, T2, T3, T4 |
| **F6** | Solar Energy Engineering Module | `GET /calculators/solar/regions`, `POST /calculators/solar`, Uzbekistan PSH regions, CAPEX/Payback/LCOE | T1, T2, T3, T4 |
| **F7** | Electrical Power Engineering Module | `POST /calculators/electrical`, 3-phase P/Q/S/cosφ, ΔU%, IEC cable sizing, capacitor bank, transformer curves | T1, T2, T3, T4 |
| **F8** | Energy Audit Module | `POST /calculators/audit`, ISO 50002 envelope heat loss, SEC, ECM ROI/Payback/CO2 | T1, T2, T3, T4 |
| **F9** | Interactive 3D Laboratory (3 Labs) | `POST/GET/DELETE /labs/sessions` (`thermal_turbine`, `solar_tracker`, `substation_110kv`) + 3D UI route | T1, T2, T3, T4 |
| **F10** | Classic AI Engineering Tutor | `GET/POST/DELETE /ai-tutor/conversations`, `POST /ai-tutor/chat` | T1, T2, T3 |
| **F11** | Autonomous Research Engine (Real APIs) | `POST /research/search`, `POST /research/ask`, 10 categories, RU-first ranking & deduplication | T1, T2, T4 |
| **F12** | 7 Specialized AI Agents & 12-Step Pipeline | `POST /research/jobs`, `GET /research/jobs/{id}`, `POST /research/translate`, `GET /research/translations`, copyright `excerpt_only` guard, formula/SI preservation, validation | T1, T2, T3, T4 |
| **F13** | PostgreSQL + pgvector Knowledge Base & RAG | `GET /research/documents`, `GET /research/documents/{id}` (11 metadata fields), `POST /research/kb/search`, `POST /research/tutor/query` (cited RAG) | T1, T2, T3, T4 |
| **F14** | Central AI Agent Orchestrator & HITL | `GET /research/monitor/activity`, `GET /research/approvals`, `POST /research/approvals/{id}/decision` | T1, T2, T4 |
| **F15** | AI Research Center UI (8 Sub-sections) | `/research-center` (hero query bar, Literature Search, RU→UZ Translation, Books Library, Research Papers, RAG AI Tutor, Translation History, Verified KB, Agent Activity Monitor & HITL) | T1, T4 |

---

## 3. Test Architecture

```text
/home/antigravity/energy-engineering-academy/e2e/
├── pytest.ini                  # Markers (tier1, tier2, tier3, tier4, browser), strict-markers
├── requirements.txt            # httpx, pytest, playwright
├── README.md                   # Usage, env vars, CI/local execution guide
├── run_e2e.py                  # Unified CLI runner supporting --tier all|1|2|3|4, --api-url, --web-url
├── conftest.py                 # HTTP client fixtures, unique user registration/auth helpers, cleanup, Playwright fixture
├── test_tier1_features.py      # Tier 1: Isolated happy-path coverage for F1–F15
├── test_tier2_boundaries.py    # Tier 2: Physical bounds (422), Auth/RBAC/IDOR (401/403), copyright excerpt_only, formula/SI edge cases
├── test_tier3_journeys.py      # Tier 3: Multi-step cross-feature workflows
└── test_tier4_scenarios.py     # Tier 4: 8 Real-world engineering & browser scenarios
```

### Runtime Configuration (Environment Variables)
- `EEA_API_BASE_URL`: Backend REST prefix (default: `http://localhost:8000/api/v1`)
- `EEA_WEB_BASE_URL`: Frontend SPA base URL (default: `http://localhost:5173`)
- `EEA_ADMIN_EMAIL` / `EEA_ADMIN_PASSWORD`: Optional seeded admin credentials for admin-only HITL / course creation assertions (falls back gracefully or registers admin if permitted, otherwise verifies 403 RBAC boundary for non-admin).
- `EEA_HTTP_TIMEOUT`: Default HTTP timeout in seconds (default: `45`, extended to `120` for live autonomous research calls).

### Tier Definitions
- **Tier 1 (`-m tier1`) — Feature Coverage**: One or more isolated happy-path tests for every user-facing feature F1–F15.
- **Tier 2 (`-m tier2`) — Boundary & Corner Cases**: Physical-bounds validation (HTTP 422 on invalid steam superheat, `cosφ > 1`, `indoor_temp <= outdoor_temp`, negative power/load), auth security (401 unauthenticated, 403 student on admin routes, revoked refresh token after logout, IDOR isolation across two distinct users on calculator history, lab sessions, and AI tutor conversations), copyright `excerpt_only` enforcement, formula/SI preservation edge cases, and empty/malformed query handling.
- **Tier 3 (`-m tier3`) — Cross-Feature Combinations**: Multi-step user journeys spanning Auth + Profile + Courses/Quizzes + Calculators + History + Dashboard Progress; 3D Lab Session + AI Tutor context; Autonomous Research Pipeline + Knowledge Base Indexing + Cited RAG Tutor.
- **Tier 4 (`-m tier4`) — Real-World Application Scenarios**: 8 end-to-end realistic engineering workflows (below).

---

## 4. Tier 4 Real-World Application Scenarios (8 Scenarios)

1. **Uzbek Student Full Learning & Solar PV Design Journey**: Register Uzbek student (`preferred_lang="uz"`), inspect Tashkent PSH region, design a 50 kWh/day Solar PV system, verify kWp/panel count/annual kWh/payback/LCOE, persist to calculator history, complete a solar lesson & quiz, and confirm updated dashboard progress summary.
2. **Thermal Power Engineer Rankine Cycle Optimization**: Register engineer (`role="engineer"`), run Rankine cycle calculations at 13 MPa / 540 °C with sensitivity sweep verification, compare efficiency improvements, and save a `thermal_turbine` 3D lab session with matching operating parameters.
3. **Industrial Electrical Engineer 110/10 kV Substation Sizing**: Compute 3-phase industrial load P/Q/S/cosφ, line current, voltage drop ΔU%, IEC cable cross-section selection, reactive power capacitor bank compensation, and transformer loading/losses/efficiency, plus save a `substation_110kv` 3D lab session.
4. **ISO 50002 Factory Energy Audit**: Execute building envelope heat loss calculation ($Q = \sum U_i A_i \Delta T$) and multi-measure ECM portfolio (LED lighting, VFD drives, thermal insulation) evaluating SEC, energy class, annual savings, ROI/payback, and $\text{CO}_2$ reduction.
5. **End-to-End Autonomous Research Query (Live RU+EN Discovery → Cited Uzbek Response)**: Submit `"Bug' qozonlarining foydali ish koeffitsiyentini oshirish usullari"` via `POST /api/v1/research/ask`, verify real scientific literature discovery (RU/EN sources with DOI/URLs), verification metadata, and a structured source-referenced Uzbek response.
6. **Russian→Uzbek Engineering Translation + Formula/SI Preservation + Validation + History**: Translate Russian thermal engineering text containing mathematical formulas (e.g., $\eta = 1 - T_2/T_1$, $Q = m c \Delta T$) and SI units (`МПа`/`MPa`, `кВт`/`kW`, `кДж/кг`/`kJ/kg`, `°C`, `K`), verify formula & SI preservation, engineering validation status, and persistence in `GET /api/v1/research/translations`.
7. **Copyrighted Book vs CC-BY Open-Access Compliance & HITL Approval Workflow**: Verify that a copyrighted book without translation permission is gated to `excerpt_only` (no unauthorized full-text translation) while a CC-BY open-access paper allows `full_translation_permitted`, and exercise the HITL Approval Queue (`GET /api/v1/research/approvals` + decision endpoint RBAC/handling).
8. **Headless Browser Full-Stack Smoke Scenario (Playwright + Chromium)**: Navigate `/` → switch languages `UZ` / `RU` / `EN` → register/login → visit module calculator → visit 3D Lab → visit `/research-center`, asserting rendered content and **zero uncaught `pageerror` exceptions**.

---

## 5. Coverage & Quality Thresholds
- **Opaque-Box Purity**: 0 imports from `backend/` or `frontend/src/`.
- **Feature Coverage**: 100% of F1–F15 covered by Tier 1 tests.
- **Tier 4 Scenarios**: ≥ 8 realistic scenarios implemented and runnable independently via `pytest -m tier4`.
- **Static & Collection Validation (Pre-M6)**: `python3 -m py_compile e2e/*.py` exits 0; `pytest e2e/ --collect-only` collects all Tier 1–4 tests with 0 collection errors and 0 warnings on unknown markers.
- **Live Execution Gate (M6)**: 100% pass rate on Tiers 1–4 against the running full-stack application (`backend` + `PostgreSQL/pgvector` + `frontend`).
