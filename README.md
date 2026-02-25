# Crypto Watchlist MVP

Initial architectural scaffolding for a personalized crypto watchlist product.

## Scope (MVP)
- Email/password authentication.
- Private dashboard per authenticated user.
- User-specific watchlist CRUD (add, list, delete symbols like `BTC/USDT`).

## Stack
- Frontend: Next.js 16 + Tailwind CSS
- Backend: FastAPI (Python 3.12+)
- Database: PostgreSQL 18
- API contract: OpenAPI/Swagger

## Repository Structure
- `backend/` - FastAPI service area
- `contracts/` - shared contracts (`db_schema.sql`, `swagger.json`)
- `frontend/` - Next.js app area
- `memory_bank/` - persistent project context and decisions
- `tests/` - backend/frontend test areas
- `architecture.md` - system diagrams and architecture notes
- `docker-compose.yml` - local orchestration baseline

## Current Status
Scaffolding and documentation initialized. Implementation modules are intentionally not created yet.
