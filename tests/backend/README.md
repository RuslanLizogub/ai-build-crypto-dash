# Backend Tests

## Suites
- `unit/`: isolated tests for security helpers and schema validation.
- `integration/`: FastAPI API behavior tests for auth/watchlist flows, status-code rules, and CORS preflight behavior.

## Run
```bash
./.venv/bin/pytest tests/backend -q
```
