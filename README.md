# Crypto Watchlist MVP

Full-stack MVP for a personalized crypto watchlist.

## Scope
- Email/password registration and login.
- Auto-login on successful registration.
- Private dashboard with user-scoped watchlist CRUD:
  - `GET /watchlist`
  - `POST /watchlist`
  - `DELETE /watchlist/{id}`
- Access-token-only auth model (no refresh token in MVP).
- Watchlist limit: `50` symbols per user.

## Source Of Truth
- Architecture: [`architecture.md`](architecture.md)
- API contract: [`contracts/swagger.json`](contracts/swagger.json)
- DB contract: [`contracts/db_schema.sql`](contracts/db_schema.sql)
- Product requirements: [`memory_bank/requirements/product_requirements.md`](memory_bank/requirements/product_requirements.md)
- Technical specs: [`memory_bank/requirements/technical_specs.md`](memory_bank/requirements/technical_specs.md)

## Repository Layout
- `frontend/` - Next.js 16 app (App Router + Tailwind)
- `backend/` - FastAPI app
- `contracts/` - OpenAPI, SQL schema, Postman collection
- `tests/` - backend, frontend, and infrastructure checks
- `memory_bank/` - working documentation and decisions
- `docker-compose.yml` - full-stack local topology (`frontend`, `backend`, `db`)

## Quick Start (Full Stack)
Prerequisite:
- Docker daemon must be running.

Start all services:
```bash
docker compose up --build
```

Open in browser:
- Main app: [http://localhost:3000](http://localhost:3000)
- Swagger UI: [http://localhost:8000/docs](http://localhost:8000/docs)
- OpenAPI JSON: [http://localhost:8000/openapi.json](http://localhost:8000/openapi.json)

Postman documentation/import:
- Collection file: [`contracts/postman_collection.json`](contracts/postman_collection.json)
- Alternative import URL (OpenAPI): [http://localhost:8000/openapi.json](http://localhost:8000/openapi.json)

Stop services:
```bash
docker compose down
```

Stop and remove volumes:
```bash
docker compose down -v
```

## Test Commands
Backend:
```bash
./.venv/bin/pytest tests/backend -q
```

Frontend:
```bash
npm run test:frontend
```

Infrastructure topology check:
```bash
./tests/infrastructure/compose-topology.test.sh
```
