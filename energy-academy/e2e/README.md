# ENERGY ENGINEERING ACADEMY — Opaque-Box E2E Test Suite

This directory contains the strictly opaque-box End-to-End (E2E) test suite for **ENERGY ENGINEERING ACADEMY**, covering Tiers 1–4 as specified in `../TEST_INFRA.md` and `../PROJECT.md`.

## Design Principles
- **Strictly Opaque-Box**: Zero imports from `backend/`, `app/`, or `frontend/`. All tests interact exclusively with the running FastAPI REST API via `httpx` and the running React SPA via headless Chromium (`playwright`).
- **Four-Tier Structure**:
  - **Tier 1 (`-m tier1`)**: Isolated happy-path feature coverage across all 15 features (`F1`–`F15`).
  - **Tier 2 (`-m tier2`)**: Physical bounds validation (`422`), Auth/RBAC/IDOR security (`401`/`403`/`404`), revoked refresh tokens, copyright `excerpt_only` gating, formula/SI edge cases, and invalid query handling.
  - **Tier 3 (`-m tier3`)**: Multi-step cross-feature user journeys (Auth + Courses/Quiz + Calculator + History + Progress; 3D Lab + AI Tutor; Autonomous Research + Knowledge Base + Cited RAG Tutor).
  - **Tier 4 (`-m tier4`)**: 8 realistic engineering and full-stack browser scenarios.

## Installation
```bash
pip install -r e2e/requirements.txt
playwright install chromium
```

## Environment Variables
| Variable | Default | Description |
|----------|---------|-------------|
| `EEA_API_BASE_URL` | `http://localhost:8000/api/v1` | Running FastAPI backend REST prefix |
| `EEA_WEB_BASE_URL` | `http://localhost:5173` | Running Frontend SPA base URL |
| `EEA_ADMIN_EMAIL` | *(unset)* | Optional seeded admin email for admin-only workflow assertions |
| `EEA_ADMIN_PASSWORD` | *(unset)* | Optional seeded admin password |
| `EEA_HTTP_TIMEOUT` | `45` | Default HTTP timeout in seconds (research endpoints use `max(timeout, 120)`) |

## Running Tests

### Via the Unified CLI Runner (`e2e/run_e2e.py`)
```bash
# Run all tiers (1-4)
python3 e2e/run_e2e.py --tier all

# Run a single tier
python3 e2e/run_e2e.py --tier 1
python3 e2e/run_e2e.py --tier 2
python3 e2e/run_e2e.py --tier 3
python3 e2e/run_e2e.py --tier 4

# Override target URLs
python3 e2e/run_e2e.py --tier all --api-url http://localhost:8000/api/v1 --web-url http://localhost:5173

# Skip browser tests (API-only)
python3 e2e/run_e2e.py --tier all --no-browser

# Collect tests without executing
python3 e2e/run_e2e.py --collect-only
```

### Directly via `pytest`
```bash
pytest -c e2e/pytest.ini e2e/
pytest -c e2e/pytest.ini e2e/ -m tier1
pytest -c e2e/pytest.ini e2e/ -m tier2
pytest -c e2e/pytest.ini e2e/ -m tier3
pytest -c e2e/pytest.ini e2e/ -m tier4
pytest -c e2e/pytest.ini e2e/ -m "not browser"
```
