# Technology Context

## Why Next.js 16
- Modern React architecture with App Router and Server Components.
- Strong fit for authenticated dashboards and hybrid rendering patterns.
- Mature ecosystem for UI composition and Tailwind integration.

## Why FastAPI (Python 3.12+)
- High developer velocity for typed REST APIs.
- Native OpenAPI generation and Swagger UI alignment.
- Good async capabilities for future integrations.

## Why PostgreSQL 18
- Robust relational consistency for user-bound data.
- Strong indexing/constraint support for watchlist ownership and uniqueness.
- Production-proven transactional reliability.

## Runtime Notes
- Local browser integration requires CORS allowance for `http://localhost:3000` on backend.
- Current containerized Next.js runtime is configured with webpack mode for stability in this environment.
