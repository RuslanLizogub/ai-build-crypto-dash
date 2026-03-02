# Architectural Decisions

## ADR-001: API-First Contract
- Decision: Define API surface early via OpenAPI (`contracts/swagger.json`).
- Rationale: Enables frontend/backend parallelization and stable integration boundaries.

## ADR-002: User-Scoped Watchlist Model
- Decision: Keep watchlist rows keyed by `user_id` with unique `(user_id, symbol)`.
- Rationale: Guarantees data isolation and prevents duplicate symbols per user.

## ADR-003: Next.js + FastAPI Separation
- Decision: Use independent frontend and backend services.
- Rationale: Clear separation of concerns and easier scaling/deployment evolution.

## ADR-004: Auto-Login on Registration
- Decision: `POST /auth/register` creates account and immediately returns access token.
- Rationale: Reduces first-run friction and keeps onboarding to one API call.

## ADR-005: Access Token Only (MVP)
- Decision: Use access token without refresh token flow in MVP.
- Rationale: Minimizes auth complexity for first release; can evolve later.

## ADR-006: Watchlist Cap
- Decision: Limit watchlist size to 50 symbols per user.
- Rationale: Keeps UX focused and bounds initial backend load for MVP.

## ADR-007: MVP Dashboard Visual Direction
- Decision: Use a Deep Space dark UI with Neon Cyan accents, 16px corner radius, Bento Grid layout, and targeted Glassmorphism 2.0 treatment.
- Rationale: Matches current product brief for a modern crypto-focused interface while remaining consistent with componentized implementation.

## ADR-008: Pre-Implementation Design Scope
- Decision: Complete and review design artifacts first for `Login`, `Register`, and `Desktop Main` screens in Figma before starting development.
- Rationale: Reduces build rework by validating IA, visual language, and core flows upfront.

## ADR-009: Root README as Project Index
- Decision: Keep root `README.md` as the concise top-level index that must stay aligned with contracts, architecture, design references, and MVP rules.
- Rationale: Reduces onboarding time and prevents documentation drift between implementation planning artifacts.

## ADR-010: Unified Figma Flow Delivery Format
- Decision: Deliver one unified Figma file containing 3 ordered screens in a single flow canvas (`01 Login`, `02 Register`, `03 Main`) instead of relying on multi-page append.
- Rationale: `existingFile` append access is unreliable in current MCP seat context; single-capture unified canvas keeps review flow unblocked and sequential.

## ADR-011: Execution Order For Initial Implementation
- Decision: Execute implementation in user-requested order: frontend -> backend -> database integration, while still keeping test-first for each module.
- Rationale: Prioritizes visible UI delivery first, then API realization, then full persistence integration and end-to-end stabilization.

## ADR-012: Docker Compose Full-Stack Local Topology
- Decision: Standardize local orchestration on a 3-service compose topology (`frontend`, `backend`, `db`) with fixed localhost entry points:
  - website `http://localhost:3000`
  - backend API `http://localhost:8000`
  - FastAPI Swagger `http://localhost:8000/docs`
- Rationale: Allows implementation to continue in parallel while preserving a stable, documented local integration target for final assembly and smoke testing.

## ADR-013: FastAPI Validation Error Mapping for Contract Consistency
- Decision: Map FastAPI `RequestValidationError` responses to HTTP `400` with a simple `{ "detail": "<message>" }` payload.
- Rationale: Contract explicitly documents `400` for invalid request payloads on key endpoints (`/auth/register`, `/watchlist` POST), while FastAPI default is `422`.

## ADR-014: JWT Access Token Subject Uses User ID
- Decision: Encode user identifier in JWT `sub` claim and resolve current user by `id` on protected endpoints.
- Rationale: Keeps token payload minimal and stable while enforcing user-scoped authorization in backend logic.

## ADR-015: Integration Tests Use Postgres-First With SQLite Fallback
- Decision: Integration suite attempts PostgreSQL test DB first (`TEST_DATABASE_URL` or local default) and falls back to SQLite when Postgres is unavailable in local environment.
- Rationale: Preserves developer productivity and CI reliability without blocking endpoint-level integration checks when Docker daemon/Postgres are not running.

## ADR-016: Explicit CORS Boundary Between Frontend and Backend
- Decision: Enable FastAPI `CORSMiddleware` and allow frontend origin via `FRONTEND_ORIGIN` (default `http://localhost:3000`).
- Rationale: Frontend and backend run on different origins in local compose topology (`3000` vs `8000`), so CORS must be explicit for browser-based API calls.

## ADR-017: PostgreSQL 18 Data Mount Path In Compose
- Decision: Mount persistent volume to `/var/lib/postgresql` for `postgres:18` service.
- Rationale: PostgreSQL 18 image layout expects major-version-aware storage under this root path; legacy `/var/lib/postgresql/data` mount causes startup failure.

## ADR-018: Frontend Container Uses Webpack Dev Mode
- Decision: Run Next.js dev/build scripts with `--webpack` in this environment.
- Rationale: Turbopack caused runtime panic (`Failed to write app endpoint /page`) in containerized flow; webpack mode restored stable local development runtime.
