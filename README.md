# Crypto Watchlist MVP

Documentation-first repository for a personalized crypto watchlist MVP.

## Product Scope (MVP)
- Email/password authentication (`register`, `login`).
- Auto-login on successful registration (returns access token immediately).
- Private dashboard for authenticated users.
- User-scoped watchlist operations:
  - add symbol
  - list current user symbols
  - delete symbol by id

## Core Rules and Constraints
- Auth model: access token only (no refresh token flow in MVP).
- Watchlist isolation: every operation is scoped to current authenticated user.
- Watchlist limit: maximum `50` symbols per user.
- Symbol format: `BASE/QUOTE` with uppercase alphanumeric sides (`2-10` chars each).
- Duplicate protection: symbol uniqueness is enforced per user.

## API Contract (Source of Truth)
Defined in [`contracts/swagger.json`](contracts/swagger.json):
- `POST /auth/register`
  - `201` success + token response
  - `409` email already exists
- `POST /auth/login`
  - `200` success + token response
  - `401` invalid credentials
- `GET /watchlist`
  - `200` current user watchlist
  - `401` unauthorized
- `POST /watchlist`
  - `201` created
  - `409` duplicate symbol
  - `422` user watchlist limit reached
- `DELETE /watchlist/{id}`
  - `204` deleted
  - `404` not found

## Data Model (Source of Truth)
Defined in [`contracts/db_schema.sql`](contracts/db_schema.sql):
- `users`
  - unique `email` (`CITEXT`)
  - `password_hash`
- `watchlists`
  - `user_id` foreign key to `users.id` with `ON DELETE CASCADE`
  - unique `(user_id, symbol)`
  - DB-level regex check for symbol format

## Architecture
High-level architecture and flows are documented in [`architecture.md`](architecture.md):
- system context
- registration auto-login sequence
- watchlist read/create request flows
- ownership and business rule notes

## Design Context
Design intent and UI constraints are captured in:
- [`memory_bank/requirements/design_requirements.md`](memory_bank/requirements/design_requirements.md)
- [`frontend/design/index.html`](frontend/design/index.html)
- [`frontend/design/login.html`](frontend/design/login.html)
- [`frontend/design/register.html`](frontend/design/register.html)

Current design direction:
- Deep Space dark theme
- Neon Cyan accents
- Bento layout and selective glassmorphism

## Repository Structure
- `backend/` - FastAPI service scaffold (`backend/app/`)
- `frontend/` - Next.js scaffold (`frontend/app/`) and design artifacts (`frontend/design/`)
- `contracts/` - API and DB contracts (`swagger.json`, `db_schema.sql`)
- `tests/` - backend/frontend test scaffolding
- `memory_bank/` - requirements, decisions, active context, progress, error log
- `architecture.md` - architecture diagrams and flow notes
- `docker-compose.yml` - local backend + database orchestration baseline

## Project Status
- Contracts, architecture, and requirement docs are in place and synchronized.
- Runtime implementation is scaffold-level and intentionally minimal at this stage.
