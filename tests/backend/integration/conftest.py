from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Iterator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL, make_url
from sqlalchemy.orm import Session, sessionmaker

from app.db import get_db
from app.main import app
from app.models import Base


REPO_ROOT = Path(__file__).resolve().parents[3]
SCHEMA_PATH = REPO_ROOT / "contracts" / "db_schema.sql"
DEFAULT_POSTGRES_TEST_DATABASE_URL = (
    "postgresql+psycopg://crypto_user:crypto_password@localhost:5432/crypto_watchlist_test"
)
FALLBACK_SQLITE_PATH = REPO_ROOT / "tests" / "backend" / "integration" / ".sqlite_test.db"


def _is_postgres(url: URL) -> bool:
    return url.drivername.startswith("postgresql")


def _can_connect(url: URL) -> bool:
    connect_args = {"connect_timeout": 2} if _is_postgres(url) else {}
    engine = create_engine(url, future=True, pool_pre_ping=True, connect_args=connect_args)
    try:
        with engine.connect() as conn:
            conn.exec_driver_sql("SELECT 1")
        return True
    except Exception:
        return False
    finally:
        engine.dispose()


def _run_schema_sql(engine_url: URL) -> None:
    schema_sql = SCHEMA_PATH.read_text(encoding="utf-8")
    statements = [statement.strip() for statement in schema_sql.split(";") if statement.strip()]

    engine = create_engine(engine_url, future=True)
    try:
        with engine.begin() as conn:
            conn.exec_driver_sql("DROP SCHEMA IF EXISTS public CASCADE")
            conn.exec_driver_sql("CREATE SCHEMA public")
            for statement in statements:
                conn.exec_driver_sql(statement)
    finally:
        engine.dispose()


@pytest.fixture(scope="session")
def test_database_url() -> URL:
    configured_database_url = os.getenv("TEST_DATABASE_URL")
    if configured_database_url:
        return make_url(configured_database_url)

    postgres_url = make_url(DEFAULT_POSTGRES_TEST_DATABASE_URL)
    if _can_connect(postgres_url):
        return postgres_url

    return make_url(f"sqlite+pysqlite:///{FALLBACK_SQLITE_PATH}")


@pytest.fixture(scope="session", autouse=True)
def ensure_test_database_exists(test_database_url: URL) -> None:
    if not _is_postgres(test_database_url):
        return

    database_name = test_database_url.database
    if not database_name or not re.fullmatch(r"[A-Za-z0-9_]+", database_name):
        raise RuntimeError(f"Unsafe test database name: {database_name!r}")

    admin_url = test_database_url.set(database="postgres")
    admin_engine = create_engine(
        admin_url,
        future=True,
        isolation_level="AUTOCOMMIT",
        pool_pre_ping=True,
    )
    try:
        with admin_engine.connect() as conn:
            exists = conn.execute(
                text("SELECT 1 FROM pg_database WHERE datname = :db_name"),
                {"db_name": database_name},
            ).scalar()
            if not exists:
                conn.exec_driver_sql(f'CREATE DATABASE "{database_name}"')
    finally:
        admin_engine.dispose()


@pytest.fixture(scope="function")
def db_engine(test_database_url: URL):
    if _is_postgres(test_database_url):
        _run_schema_sql(test_database_url)
        engine = create_engine(test_database_url, future=True, pool_pre_ping=True)
    else:
        engine = create_engine(
            test_database_url,
            future=True,
            connect_args={"check_same_thread": False},
        )
        Base.metadata.drop_all(bind=engine)
        Base.metadata.create_all(bind=engine)

    try:
        yield engine
    finally:
        engine.dispose()


@pytest.fixture(scope="function")
def db_session_factory(db_engine) -> sessionmaker:
    return sessionmaker(bind=db_engine, autoflush=False, autocommit=False, future=True)


@pytest.fixture(scope="function")
def client(db_session_factory: sessionmaker) -> Iterator[TestClient]:
    def override_get_db() -> Iterator[Session]:
        db = db_session_factory()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
