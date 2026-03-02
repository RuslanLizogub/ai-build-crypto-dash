# Active Context

Current state: **Full-stack MVP integrated and validated (frontend + backend + db)**.

Focus:
- Keep implementation aligned with `contracts/swagger.json`, `contracts/db_schema.sql`, and `architecture.md`.
- Maintain deterministic test coverage across backend, frontend, and infrastructure checks.
- Keep Docker Compose local runtime stable for one-command startup.

Latest update (2026-03-02):
- Completed frontend implementation for:
  - redirect root (`/`) to `/login` or `/dashboard`
  - `login`, `register`, and `dashboard` pages
  - watchlist add/list/delete UI flows with token persistence
- Added frontend test coverage:
  - component tests (`tests/frontend/component`)
  - e2e flow tests (`tests/frontend/e2e`)
- Added backend CORS support for browser calls from `http://localhost:3000` and covered it with integration test.
- Fixed PostgreSQL 18 Docker volume mapping for compatibility (`/var/lib/postgresql`).
- Verified local stack via Docker Compose:
  - services healthy (`frontend`, `backend`, `db`)
  - in-network smoke-checks passed (`frontend_root=200`, `backend_docs=200`, `backend_openapi=200`)
