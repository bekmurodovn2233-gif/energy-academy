# ENERGY ENGINEERING ACADEMY

**ENERGY ENGINEERING ACADEMY** is a full-stack, trilingual (**Uzbek Latin `UZ` / Russian `RU` / English `EN`**) interactive energy engineering education, calculation, 3D simulation, and autonomous AI scientific research platform.

## Architecture

- **Backend (`backend/`)**: Python 3.12, FastAPI, SQLAlchemy 2.0 (async `asyncpg` + sync `psycopg` for Alembic), Alembic migrations, Pydantic v2, JWT (Access + Refresh rotation & revocation), Argon2 password hashing (`argon2-cffi`), PostgreSQL 16 + `pgvector`.
- **Frontend (`frontend/`)**: React 19, TypeScript, Vite, Tailwind CSS v4, Recharts, Three.js + React Three Fiber, compile-time typed UZ/RU/EN i18n.
- **Database**: PostgreSQL 16 with `pgvector` (`eea_db` runtime database and `eea_test` isolated pytest database).
- **Functional Modules**:
  1. **Thermal Power Engineering** — Rankine cycle, turbine power, boiler efficiency, specific fuel consumption, sensitivity curves.
  2. **Solar Energy Engineering** — Uzbekistan regional PSH database, PV sizing, CO2 savings, CAPEX/LCOE/payback, monthly & cashflow curves.
  3. **Electrical Power Engineering** — 3-phase power, line current, voltage drop, IEC cable sizing, capacitor bank compensation, transformer efficiency curves.
  4. **Energy Audit (ISO 50002)** — Building envelope heat loss, SEC, energy class, ECMs, ROI/payback analysis.
  5. **Interactive 3D Laboratory** — Steam turbine, solar tracker, and 110 kV substation simulations with persistent experiment snapshots.
  6. **AI Engineering Tutor** — Dual-mode (Gemini API + deterministic offline multilingual engineering physics & formula solver).
  7. **AI Research Center (Autonomous 7-Agent Engine)** — Multi-provider scientific literature discovery (OpenAlex, Crossref, Semantic Scholar, CORE, arXiv, DOAJ, OpenAIRE, SerpAPI Google Scholar), verification, PDF extraction, RU→UZ technical translation, engineering validation, `pgvector` + `tsvector` hybrid RAG knowledge base, and human-in-the-loop approvals.

## Trilingual Support (`UZ` / `RU` / `EN`)

- User profiles store `preferred_lang` (`uz` | `ru` | `en`).
- Courses, lessons, quizzes, and regional datasets store localized content in PostgreSQL `JSONB` (`{"uz": "...", "ru": "...", "en": "..."}`).
- The AI Tutor and Research Center operate seamlessly in Uzbek, Russian, and English.

## Quickstart

### 1. Environment Configuration

```bash
cp .env.example .env
```

Optional API keys (`GEMINI_API_KEY`, `OPENALEX_EMAIL`, `CORE_API_KEY`, `SEMANTIC_SCHOLAR_API_KEY`, `SERPAPI_API_KEY`) can be added to `.env`. When unset, the AI Tutor runs in deterministic mode and the Research Engine uses free open-access APIs.

### 2. Start PostgreSQL 16 + `pgvector` via Docker Compose

```bash
docker compose up -d db
```

Wait until `eea_postgres` reports healthy (`pg_isready`). This automatically creates both `eea_db` and `eea_test` and enables the `vector` extension in both databases.

### 3. Backend Setup & Database Migrations

```bash
cd backend
uv venv .venv
uv pip install --python .venv/bin/python -r requirements.txt

# Apply Alembic migrations to runtime DB (eea_db)
.venv/bin/alembic upgrade head

# Apply Alembic migrations to test DB (eea_test)
DATABASE_URL=postgresql+asyncpg://eea_user:eea_pass@localhost:5432/eea_test .venv/bin/alembic upgrade head

# Run backend API server
.venv/bin/uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

API interactive documentation is available at `http://localhost:8000/docs` and health check at `http://localhost:8000/api/v1/health`.

### 4. Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

### 5. Running Tests & Coverage

**Backend (real PostgreSQL `eea_test` with savepoint rollback):**

```bash
cd backend
.venv/bin/pytest -v --cov=app --cov-report=term-missing
```

**Frontend (Vitest):**

```bash
cd frontend
npm run test -- --coverage
```
