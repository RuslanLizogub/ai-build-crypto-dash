# Error Log

Recent issue log:
- Date: 2026-03-01
- Context: Figma capture workflow while trying to append multiple pages into one newly generated file using `outputMode: existingFile`.
- Error: `This figma file could not be accessed`.
- Root cause: File access was not available yet in the current MCP context for append operation.
- Resolution: Captured each target screen into separate new Figma files to unblock design delivery.
- Follow-up action: In the next multi-page capture, claim first file and re-run append flow to validate single-file import path.

- Date: 2026-03-01
- Context: Request to consolidate 3 screens into a single Figma artifact.
- Error: Repeated `existingFile` access failure prevented stable multi-page append in one cloud file.
- Root cause: Permission/access limitation in current MCP+seat context when re-opening generated file keys.
- Resolution: Built and captured `frontend/design/flow.html` as one ordered flow canvas containing all three screens.
- Follow-up action: Keep unified-flow capture pattern as default until append access is confirmed stable.

- Date: 2026-03-02
- Context: Test-first rollout for Docker Compose topology update.
- Error: Infrastructure check failed with `Missing expected docker-compose fragment: frontend:`.
- Root cause: Previous compose baseline included only `backend` and `db`.
- Resolution: Updated `docker-compose.yml` to include `frontend` service and aligned ports/env values.
- Follow-up action: Keep `tests/infrastructure/compose-topology.test.sh` in pre-merge checks for local runtime changes.

- Date: 2026-03-02
- Context: Backend unit tests after initial FastAPI implementation.
- Error: `passlib` + `bcrypt` backend failure during password hash test (`ValueError` triggered by bcrypt backend compatibility issue).
- Root cause: `bcrypt` resolved to `5.x`, which is incompatible with current `passlib==1.7.4` path used in project.
- Resolution: Pinned `bcrypt==4.0.1` in `backend/requirements.txt` and reinstalled dependencies.
- Follow-up action: Keep explicit bcrypt pin until passlib upgrade path is validated.

- Date: 2026-03-02
- Context: Attempt to run PostgreSQL container for integration tests.
- Error: `Cannot connect to the Docker daemon at unix:///Users/.../.docker/run/docker.sock`.
- Root cause: Docker daemon was not running in local execution environment.
- Resolution: Integration tests configured for Postgres-first with automatic SQLite fallback when Postgres is unavailable.
- Follow-up action: Run integration tests with explicit `TEST_DATABASE_URL` against PostgreSQL in environments where Docker/Postgres is available.

- Date: 2026-03-02
- Context: Full-stack Docker Compose startup with `postgres:18`.
- Error: DB container exited with image warning about incompatible data directory mount (`/var/lib/postgresql/data`).
- Root cause: PostgreSQL 18 image layout changed; compose used legacy mount path.
- Resolution: Updated volume mount to `/var/lib/postgresql` and recreated volumes via `docker compose down -v`.
- Follow-up action: Keep compose topology tests plus manual smoke check after postgres major version changes.

- Date: 2026-03-02
- Context: Frontend runtime in Docker (`next dev` default Turbopack).
- Error: Runtime panic and `GET / 500` (`Turbopack Error: Failed to write app endpoint /page`).
- Root cause: Turbopack instability in current containerized environment.
- Resolution: Switched frontend `dev/build` scripts to webpack mode (`next dev --webpack`, `next build --webpack`).
- Follow-up action: Reevaluate Turbopack enablement later after environment/toolchain stabilization.

Latest check:
- Date: 2026-03-02
- Context: Backend MVP implementation, docs sync, and backend test run.
- Error: None.
- Root cause: N/A.
- Resolution: N/A.
- Follow-up action: Maintain contract/schema alignment and add backend CI run for `tests/backend`.

Template for future entries:
- Date:
- Context:
- Error:
- Root cause:
- Resolution:
- Follow-up action:
