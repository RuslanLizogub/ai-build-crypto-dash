# Technical Specifications - Crypto Watchlist MVP

## Tech Stack
- Frontend: Next.js 16 (App Router, Server Components) + Tailwind CSS.
- Backend: FastAPI on Python 3.12+.
- Database: PostgreSQL 18.
- API contract and documentation: OpenAPI/Swagger (`contracts/swagger.json`).
- Local orchestration: Docker Compose with `frontend`, `backend`, and `db` services.

## System Modules
- `frontend`: registration/login pages, private dashboard, watchlist UI.
- `backend`: auth and watchlist REST endpoints.
- `db`: persistent storage for users and watchlist entries.

## API Endpoints (Initial Contract)
- `POST /auth/register`
  - Input: `email`, `password`.
  - Output: bearer access token payload (auto-login on successful registration).
- `POST /auth/login`
  - Input: `email`, `password`.
  - Output: bearer access token payload.
- `GET /watchlist`
  - Auth required.
  - Output: list of current user's watchlist items.
- `POST /watchlist`
  - Auth required.
  - Input: `symbol` in `BASE/QUOTE` format.
  - Output: created watchlist item.
  - Error cases: duplicate symbol for user (`409`), watchlist limit reached (`422`).
- `DELETE /watchlist/{id}`
  - Auth required.
  - Output: `204 No Content`.

## Database Relations
- `users` table
  - Primary key: `id`.
  - Unique: `email`.
  - Fields: `password_hash`, timestamps.
- `watchlists` table
  - Primary key: `id`.
  - Foreign key: `user_id -> users.id` (`ON DELETE CASCADE`).
  - Unique constraint: `(user_id, symbol)` to prevent duplicates per user.

## Security & Data Isolation
- Token-based auth for private routes.
- Access token only in MVP; refresh tokens are intentionally out of scope.
- Backend authorization checks enforce ownership before read/delete.
- Passwords are stored only as secure hashes.
- Registration rejects duplicate email addresses.
- Backend must allow CORS from local frontend origin `http://localhost:3000` (configurable via `FRONTEND_ORIGIN`).

## Business Rules
- Each user can store at most 50 symbols in watchlist.
- `POST /watchlist` must reject the 51st symbol attempt.

## Local Runtime Contracts
- Local website must be accessible at `http://localhost:3000`.
- Local API must be accessible at `http://localhost:8000`.
- Swagger UI must be accessible at `http://localhost:8000/docs`.
- Local PostgreSQL must be accessible at `localhost:5432`.
