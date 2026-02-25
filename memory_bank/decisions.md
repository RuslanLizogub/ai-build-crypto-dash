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
