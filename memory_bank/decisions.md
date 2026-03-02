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
