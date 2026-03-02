# Tests Scaffold

This directory contains test suites grouped by platform and test type.

## Structure
- `backend/unit/` - backend unit tests (security and schema logic).
- `backend/integration/` - backend integration tests (API behavior and contracts).
- `frontend/component/` - frontend component tests (page-level behavior).
- `frontend/e2e/` - frontend e2e flow tests (auth and watchlist journey).
- `infrastructure/` - local environment checks (for example, Docker Compose topology).

Executable checks currently available:
- `../.venv/bin/pytest tests/backend -q` - backend unit + integration suite.
- `npm run test:frontend` - frontend component + e2e suite.
- `infrastructure/compose-topology.test.sh` - validates expected Docker Compose service topology and key env/port bindings.
