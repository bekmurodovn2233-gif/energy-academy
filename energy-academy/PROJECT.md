# Project: ENERGY ENGINEERING ACADEMY

## Architecture
**ENERGY ENGINEERING ACADEMY** is a full-stack, trilingual (`UZ` Latin / `RU` / `EN`) interactive energy engineering education, calculation, 3D simulation, and autonomous AI scientific research platform located at `/home/antigravity/energy-engineering-academy/`.

- **Frontend (`frontend/`)**: React `19.3.1` + TypeScript `~5.9.3` + Vite `^7.3.8` + Tailwind CSS `^4.3.5` (`@tailwindcss/vite`) + React Router `^7.18.8` + Recharts `^3.11.3` (`react-is@19.3.1`) + Three.js `^0.188.0` + `@react-three/fiber@^9.8.2` + `@react-three/drei@^10.7.9` + `lucide-react` + `axios`. Testing: `vitest@^5.1.2`, `@vitest/coverage-v8`, `@testing-library/react@^16.3.3`, `@testing-library/jest-dom@^8.0.0`, `jsdom`.
- **Backend (`backend/`)**: Python `3.12` + FastAPI `0.115.6` + SQLAlchemy `2.0.36` (async `asyncpg` + sync `psycopg[binary]` for Alembic) + Alembic `1.14.0` + Pydantic v2 `2.10.4` + `PyJWT` + `argon2-cffi` + `httpx` + `pgvector` + `pymupdf` (`fitz`) + `pdfplumber` + `pypdf` + `numpy` + `tenacity`. Testing: `pytest`, `pytest-asyncio`, `pytest-cov`, `respx`.
- **Database**: PostgreSQL 16 + `pgvector` (`pgvector/pgvector:pg16` in `docker-compose.yml`, with native `postgresql-16` + `postgresql-16-pgvector` fallback). Databases: `eea_db` (runtime) and `eea_test` (pytest savepoint-rollback isolation).
- **Data Flow**: Client SPA ↔ REST JSON + JWT Bearer (`/api/v1/*`) ↔ FastAPI Services & 7-Agent Orchestrator ↔ PostgreSQL 16 + `pgvector` + Live Scientific APIs (OpenAlex, Crossref, Semantic Scholar, CORE, arXiv, SerpAPI Google Scholar, DOAJ, OpenAIRE, OAI-PMH).

## Feature Inventory
Every Survey & User Request feature is assigned to a milestone (zero unassigned):

| # | Feature | Description | Milestone | Source |
|---|---------|-------------|-----------|--------|
| F1 | Monorepo & PostgreSQL+pgvector Infra | `docker-compose.yml` (`pgvector/pgvector:pg16`), `.env.example`, `README.md`, Alembic migrations (`eea_db`, `eea_test`), `/api/v1/health` | M1 | ORIGINAL_REQUEST, Survey 1 & 4 |
| F2 | Secure Username+Password Auth & RBAC | Username (`login`) + Password (`parol`) auth (no email or passport/ID required), JWT Access+Refresh with `revoked_tokens` rotation/logout (including access-token `jti` revocation), `argon2-cffi` hashing, roles (`student`/`engineer`/`admin`), activity tracking (`last_login_at`, `last_seen_at`, `login_count`) | M1 / v2 | ORIGINAL_REQUEST, Founder v2 |
| F3 | Design System, i18n (UZ/RU/EN) & Core Pages | Responsive industrial UI, dark/light theme, compile-time typed `UZ`/`RU`/`EN` i18n + `pickI18n`, interactive `HomePage`, `LoginPage`, `RegisterPage`, `DashboardPage`, `ProfilePage` | M1 | ORIGINAL_REQUEST, Survey 3 |
| F4 | Courses, Lessons, Quizzes & Progress | 4 engineering courses × 3–4 trilingual lessons with formulas & server-graded quizzes, idempotent DB seed, `/api/v1/courses/*` & `/api/v1/progress/summary` | M2 | ORIGINAL_REQUEST, Survey 2 |
| F5 | Thermal Power Engineering Module | Rankine cycle, turbine power, boiler FIK, $b_e$, condenser load, pressure/temperature sensitivity curves + energy balance + UI & history | M2 | ORIGINAL_REQUEST, Survey 2 & 3 |
| F6 | Solar Energy Engineering Module | Uzbekistan PSH DB (Tashkent, Samarkand, Bukhara, Nukus, Fergana, Custom), kWp, panels, area, annual kWh, CO2, CAPEX/Payback/LCOE, monthly & cashflow charts + UI & history | M2 | ORIGINAL_REQUEST, Survey 2 & 3 |
| F7 | Electrical Power Engineering Module | 3-phase P/Q/S/cosφ, line current, ΔU%, IEC cable sizing, capacitor bank, transformer loading/losses/efficiency curves + UI & history | M2 | ORIGINAL_REQUEST, Survey 2 & 3 |
| F8 | Energy Audit Module | ISO 50002 building envelope heat loss $Q=\sum U_i A_i \Delta T$, SEC, energy class, ECMs (LED/VFD/insulation/HVAC), ROI/Payback/CO2 + UI & history | M2 | ORIGINAL_REQUEST, Survey 2 & 3 |
| F9 | Interactive 3D Laboratory (3 Labs) | Three.js/R3F scenes (`thermal_turbine`, `solar_tracker`, `substation_110kv`) with pure-TS physics kernel, live sliders, animations, thermal glow, component inspector, `WebGLErrorBoundary`, `/api/v1/labs/sessions` persistence | M3 | ORIGINAL_REQUEST, Survey 2 & 3 |
| F10 | Classic AI Engineering Tutor | Dual-mode Gemini + deterministic multilingual physics & inline formula-solving engine, `/api/v1/ai-tutor/*`, persistent `ai_conversations`/`ai_messages` + UI | M3 | ORIGINAL_REQUEST, Survey 2 & 3 |
| F11 | Autonomous Research Engine (Real APIs) | Live async connectors for OpenAlex (RU+EN), Crossref, Semantic Scholar (with 429 rate-limit/backoff), CORE, arXiv, SerpAPI Google Scholar (config-gated), DOAJ & OpenAIRE/OAI-PMH; all 10 categories; RU-first ranking & deduplication | M4 | ORIGINAL_REQUEST Follow-up, Survey 4 |
| F12 | 7 Specialized AI Agents & 12-Step Pipeline | Research, Source Verification (3-tier copyright/license gating), Document Retrieval (PDF text/table/formula extraction + language detection), RU→UZ Translation (formula/SI/table locking, bilingual terms, copyright `excerpt_only` guard), Engineering Validation, Knowledge Base, and RAG AI Tutor agents | M4 | ORIGINAL_REQUEST Follow-up, Survey 4 |
| F13 | PostgreSQL + pgvector Knowledge Base & RAG | 6 tables (`research_documents` with all 11 metadata fields, `document_chunks` with `vector(384)` HNSW + `tsvector` GIN, `research_jobs`, `agent_activity_logs`, `translation_history`, `approval_queue`), RRF hybrid search & cited RAG | M4 | ORIGINAL_REQUEST Follow-up, Survey 4 |
| F14 | Central AI Agent Orchestrator & HITL | Concurrent execution, status monitoring, safe retries, API rate limit tracker, deduplication, activity logs, human-in-the-loop approval queue for uncertain sources/restricted actions, `/api/v1/research/*` API | M4 | ORIGINAL_REQUEST Follow-up, Survey 4 |
| F15 | AI Research Center UI (8 Sub-sections) | `/research-center` with hero query bar (`"Bug' qozonlarining foydali ish koeffitsiyentini oshirish usullari"`), Search Literature, RU→UZ Translation, Scientific Books Library, Research Papers, RAG AI Tutor with citations, Translation History, Verified KB, Agent Activity Monitor & HITL Approvals | M5 | ORIGINAL_REQUEST Follow-up, Survey 4 |
| F16 | Full E2E Suite, Coverage & Final Hardening | Opaque-box E2E Tiers 1–4 (`TEST_INFRA.md` / `TEST_READY.md`), Tier 5 adversarial hardening, Backend `pytest-cov ≥ 85%`, Frontend `vitest --coverage ≥ 80%`, `tsc --noEmit && npm run build` | M6 / E2E | ORIGINAL_REQUEST, Survey 2, 3, 4 |
| F17 | Founder-Only Admin Analytics & User DB Panel | Strictly RBAC-protected (`role == "admin"`) `/admin` dashboard & `/api/v1/admin/*` API: online (15m), active (24h/7d), inactive (>7d), course pass/fail stats, 3D lab usage, searchable user table, activate/deactivate, password reset, CSV export | v2 | Founder Request |
| F18 | 12 Verified Open-Access Textbooks Catalog | Curated catalog (`open_books_catalog.py`) of 12 legal open-access PDF textbooks (US DOE, MIT OCW, OpenStax, Sandia/EPRI, IRENA) + 1-command parallel downloader (`scripts/download_open_books.py`) | v2 | Founder Request |

## Milestones

| # | Name | Scope | Dependencies | Status |
|---|------|-------|-------------|--------|
| M1 | Core Infra, DB, Auth & Frontend Shell | F1, F2, F3 + stub routers/routes for conflict-free parallel M2–M4 | none | DONE (10 BE tests 96% cov, 15 FE tests 83.75% lines) |
| M2 | 4 Core Engineering Modules & Courses | F4, F5, F6, F7, F8 (backend + frontend + tests) | M1 | DONE (BE 38/38 98% cov, FE 11/11 91–100% cov, Gate PASS) |
| M3 | Interactive 3D Lab & AI Engineering Tutor | F9, F10 (backend + frontend + tests) | M1 | DONE (BE 35/35 98% cov, FE 12/12 >83% lines, Gate PASS) |
| M4 | Autonomous AI Research & Engineering Agents | F11, F12, F13, F14 (backend + pgvector + 9-dimension tests + security/cache fixes) | M1 | DONE (v2 hardened; 38/38 tests 90% cov) |
| M5 | AI Research Center UI, Founder Panel & Full Integration | F15, F17, F18 + username+password auth + modern UI/UX + 3D physics fixes + updated tests | M2, M3, M4 | DONE (v2 integrated; ready for local Vitest/Vite build) |
| M6 | Final Milestone: Live Docker E2E Pass (T1–4) & Tier 5 Hardening | F16 (run 51 E2E tests against live Docker/Postgres + coverage reports) | M5, E2E Track | READY_FOR_LOCAL_RUN |
| E2E | E2E Testing Track (Parallel) | Build opaque-box E2E test infra + Tiers 1–4 suite → `TEST_INFRA.md` & `TEST_READY.md` | none | DONE (51 tests T1–4, TEST_READY.md published) |

## Interface Contracts

### REST API Prefix & Auth
- Base URL: `http://localhost:8000/api/v1`
- Auth Header: `Authorization: Bearer <access_token>`
- Pagination: `{"items": [...], "total": int, "limit": int, "offset": int}`
- Health: `GET /api/v1/health` → `{"status": "ok", "database": "connected", "pgvector": true, "ai_mode": "gemini"|"deterministic"}`

### Locked Domain Enums
- `role`: `"student" | "engineer" | "admin"`
- `lang` / `preferred_lang`: `"uz" | "ru" | "en"`
- `module_type`: `"thermal" | "solar" | "electrical" | "audit"`
- `lab_type`: `"thermal_turbine" | "solar_tracker" | "substation_110kv"`
- `topic_module`: `"thermal" | "solar" | "electrical" | "audit" | "general"`
- `research_category` (10): `"thermal_power" | "thermodynamics" | "boilers_turbines" | "solar_pv" | "bess" | "electrical_power" | "energy_auditing" | "energy_efficiency" | "heat_transfer" | "industrial_energy"`
- `copyright_mode`: `"full_translation_permitted" | "needs_human_review" | "excerpt_only"`

### Endpoint Groups
- **Auth (`/api/v1/auth`)**: `POST /register` (username+password), `POST /login` (username+password), `POST /refresh`, `POST /logout`, `GET /me`, `PATCH /me`
- **Founder Admin (`/api/v1/admin`, `role == "admin"` only)**: `GET /overview`, `GET /users`, `GET /users/export.csv`, `PATCH /users/{id}/status`, `POST /users/{id}/reset-password`, `GET /open-books`
- **Courses & Progress (`/api/v1/courses`, `/api/v1/progress`)**: `GET /courses`, `GET /courses/{slug}`, `GET /courses/lessons/{lesson_id}`, `POST /courses/lessons/{lesson_id}/complete`, `POST /courses/lessons/{lesson_id}/quiz`, `GET /progress/summary`, `POST /courses` (admin)
- **Calculators (`/api/v1/calculators`)**: `POST /thermal`, `POST /solar`, `GET /solar/regions`, `POST /electrical`, `POST /audit`, `GET /history`, `GET /history/{id}`, `DELETE /history/{id}`
- **3D Labs (`/api/v1/labs`)**: `POST /sessions`, `GET /sessions`, `GET /sessions/{id}`, `DELETE /sessions/{id}`
- **Classic AI Tutor (`/api/v1/ai-tutor`)**: `GET /conversations`, `POST /conversations`, `GET /conversations/{id}`, `DELETE /conversations/{id}`, `POST /chat`
- **Autonomous Research (`/api/v1/research`)**: `POST /ask`, `POST /search`, `POST /jobs`, `GET /jobs/{job_id}`, `GET /documents`, `GET /documents/{id}`, `POST /translate`, `GET /translations`, `POST /kb/search`, `POST /tutor/query`, `GET /monitor/activity`, `GET /approvals`, `POST /approvals/{id}/decision`

## Code Layout & Write Ownership

```text
/home/antigravity/energy-engineering-academy/
├── PROJECT.md                       # Orchestrator-owned
├── TEST_INFRA.md                    # E2E Track-owned
├── TEST_READY.md                    # E2E Track-owned
├── docker-compose.yml               # M1 (pgvector/pgvector:pg16 + backend + frontend)
├── .env.example                     # M1 (updated by M4 if needed via M5)
├── README.md                        # M1 / updated M5
├── backend/
│   ├── requirements.txt             # M1 (includes all core + research/PDF/pgvector packages)
│   ├── alembic.ini                  # M1
│   ├── alembic/versions/
│   │   ├── 001_initial_core.py      # M1 (vector extension + 9 core tables)
│   │   └── 002_research_tables.py   # M4 (6 research/pgvector tables)
│   ├── app/
│   │   ├── main.py                  # M1 (mounts /api/v1/router)
│   │   ├── core/                    # M1 (config, database, security, deps)
│   │   ├── models/
│   │   │   ├── core.py              # M1 (9 core ORM models)
│   │   │   └── research.py          # M4 (6 research ORM models)
│   │   ├── schemas/
│   │   │   ├── auth.py              # M1
│   │   │   ├── courses.py           # M2
│   │   │   ├── calculators.py       # M2
│   │   │   ├── labs.py              # M3
│   │   │   ├── ai_tutor.py          # M3
│   │   │   └── research.py          # M4
│   │   ├── db/seed.py               # M2 (idempotent course/lesson/quiz seeder)
│   │   ├── services/
│   │   │   ├── calculators/         # M2 (thermal.py, solar.py, electrical.py, audit.py)
│   │   │   ├── ai_tutor.py          # M3
│   │   │   ├── research_providers/  # M4 (base, openalex, crossref, semantic_scholar, core_api, arxiv, google_scholar, repositories)
│   │   │   ├── embeddings.py        # M4
│   │   │   ├── pdf_extractor.py     # M4
│   │   │   └── glossary_ru_uz.py    # M4
│   │   ├── agents/                  # M4 (research_agent, verification_agent, retrieval_agent, translation_agent, validation_agent, knowledge_base_agent, tutor_agent, orchestrator)
│   │   └── api/v1/
│   │       ├── router.py            # M1 (includes health, auth, courses, calculators, labs, ai_tutor, research routers)
│   │       ├── health.py            # M1
│   │       ├── auth.py              # M1
│   │       ├── courses.py           # M1 stub → M2 full
│   │       ├── calculators.py       # M1 stub → M2 full
│   │       ├── labs.py              # M1 stub → M3 full
│   │       ├── ai_tutor.py          # M1 stub → M3 full
│   │       └── research.py          # M1 stub → M4 full
│   └── tests/
│       ├── conftest.py              # M1 (real PostgreSQL eea_test savepoint-rollback fixture)
│       ├── integration/test_auth.py # M1
│       ├── unit/test_calculators.py # M2
│       ├── integration/test_courses_progress.py # M2
│       ├── integration/test_calculators_api.py  # M2
│       ├── unit/test_ai_tutor.py    # M3
│       ├── integration/test_labs_api.py         # M3
│       ├── integration/test_ai_tutor_api.py     # M3
│       └── research/                # M4 (9 test files covering all 9 dimensions)
├── frontend/
│   ├── package.json                 # M1
│   ├── vite.config.ts               # M1
│   ├── vitest.config.ts             # M1
│   └── src/
│       ├── App.tsx                  # M1 (routes for all modules + /research-center)
│       ├── i18n/                    # M1 (types, uz, ru, en, I18nContext) + M5 (researchCenter keys)
│       ├── context/                 # M1 (AuthContext, ThemeContext)
│       ├── api/                     # M1 (client, auth) | M2 (courses, calculators) | M3 (labs, aiTutor) | M5 (research)
│       ├── components/              # M1 (layout, ui)
│       ├── pages/                   # M1 (HomePage, LoginPage, RegisterPage, DashboardPage, ProfilePage)
│       ├── modules/
│       │   ├── thermal/             # M1 stub → M2 full
│       │   ├── solar/               # M1 stub → M2 full
│       │   ├── electrical/          # M1 stub → M2 full
│       │   ├── audit/               # M1 stub → M2 full
│       │   ├── lab3d/               # M1 stub → M3 full
│       │   ├── ai_tutor/            # M1 stub → M3 full
│       │   └── research_center/     # M1 stub → M5 full (8 sub-sections)
│       └── __tests__/               # M1, M2, M3, M5 test suites
└── e2e/                             # E2E Testing Track (opaque-box Tiers 1–4 test runner & cases)
```
