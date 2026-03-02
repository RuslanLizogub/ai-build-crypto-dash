#!/usr/bin/env sh
set -eu

PROJECT_ROOT="$(CDPATH='' cd -- "$(dirname -- "$0")/../.." && pwd)"
cd "$PROJECT_ROOT"

rendered_compose="$(docker compose config)"

assert_contains() {
  expected_fragment="$1"
  if ! printf '%s\n' "$rendered_compose" | grep -Fq "$expected_fragment"; then
    printf 'Missing expected docker-compose fragment: %s\n' "$expected_fragment" >&2
    exit 1
  fi
}

assert_contains "frontend:"
assert_contains "backend:"
assert_contains "db:"

assert_contains "published: \"3000\""
assert_contains "published: \"8000\""
assert_contains "published: \"5432\""

assert_contains "NEXT_PUBLIC_API_BASE_URL: http://localhost:8000"
assert_contains "DATABASE_URL: postgresql+psycopg://crypto_user:crypto_password@db:5432/crypto_watchlist"
assert_contains "FRONTEND_ORIGIN: http://localhost:3000"

printf 'docker-compose topology check passed\n'
