from __future__ import annotations

from fastapi.testclient import TestClient


def _register_and_get_token(client: TestClient, email: str, password: str = "StrongPass123") -> str:
    response = client.post(
        "/auth/register",
        json={"email": email, "password": password},
    )
    assert response.status_code == 201, response.text
    payload = response.json()
    assert payload["token_type"] == "bearer"
    return payload["access_token"]


def _auth_headers(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


def test_register_auto_login_and_login(client: TestClient) -> None:
    register_response = client.post(
        "/auth/register",
        json={"email": "alice@example.com", "password": "StrongPass123"},
    )
    assert register_response.status_code == 201
    register_payload = register_response.json()
    assert register_payload["access_token"]
    assert register_payload["token_type"] == "bearer"

    login_response = client.post(
        "/auth/login",
        json={"email": "alice@example.com", "password": "StrongPass123"},
    )
    assert login_response.status_code == 200
    login_payload = login_response.json()
    assert login_payload["access_token"]
    assert login_payload["token_type"] == "bearer"


def test_register_duplicate_email_returns_409(client: TestClient) -> None:
    first_response = client.post(
        "/auth/register",
        json={"email": "duplicate@example.com", "password": "StrongPass123"},
    )
    assert first_response.status_code == 201

    second_response = client.post(
        "/auth/register",
        json={"email": "duplicate@example.com", "password": "StrongPass123"},
    )
    assert second_response.status_code == 409


def test_watchlist_requires_auth(client: TestClient) -> None:
    response = client.get("/watchlist")
    assert response.status_code == 401


def test_cors_preflight_allows_frontend_origin(client: TestClient) -> None:
    response = client.options(
        "/auth/login",
        headers={
            "Origin": "http://localhost:3000",
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "content-type,authorization",
        },
    )
    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "http://localhost:3000"


def test_watchlist_crud_and_user_scope(client: TestClient) -> None:
    user1_token = _register_and_get_token(client, "user1@example.com")
    user2_token = _register_and_get_token(client, "user2@example.com")

    create_response = client.post(
        "/watchlist",
        headers=_auth_headers(user1_token),
        json={"symbol": "BTC/USDT"},
    )
    assert create_response.status_code == 201
    watchlist_item = create_response.json()
    watchlist_id = watchlist_item["id"]

    user1_list_response = client.get("/watchlist", headers=_auth_headers(user1_token))
    assert user1_list_response.status_code == 200
    assert len(user1_list_response.json()) == 1

    user2_list_response = client.get("/watchlist", headers=_auth_headers(user2_token))
    assert user2_list_response.status_code == 200
    assert user2_list_response.json() == []

    user2_delete_response = client.delete(
        f"/watchlist/{watchlist_id}",
        headers=_auth_headers(user2_token),
    )
    assert user2_delete_response.status_code == 404

    user1_delete_response = client.delete(
        f"/watchlist/{watchlist_id}",
        headers=_auth_headers(user1_token),
    )
    assert user1_delete_response.status_code == 204
    assert user1_delete_response.content == b""


def test_watchlist_duplicate_symbol_returns_409(client: TestClient) -> None:
    token = _register_and_get_token(client, "dup-symbol@example.com")

    first_response = client.post(
        "/watchlist",
        headers=_auth_headers(token),
        json={"symbol": "ETH/USDT"},
    )
    assert first_response.status_code == 201

    second_response = client.post(
        "/watchlist",
        headers=_auth_headers(token),
        json={"symbol": "ETH/USDT"},
    )
    assert second_response.status_code == 409


def test_watchlist_limit_returns_422_on_51st_symbol(client: TestClient) -> None:
    token = _register_and_get_token(client, "limit@example.com")

    for i in range(50):
        symbol = f"A{i:02d}/USDT"
        response = client.post(
            "/watchlist",
            headers=_auth_headers(token),
            json={"symbol": symbol},
        )
        assert response.status_code == 201, response.text

    limit_response = client.post(
        "/watchlist",
        headers=_auth_headers(token),
        json={"symbol": "OVER/USDT"},
    )
    assert limit_response.status_code == 422


def test_watchlist_invalid_symbol_returns_400(client: TestClient) -> None:
    token = _register_and_get_token(client, "invalid-symbol@example.com")

    response = client.post(
        "/watchlist",
        headers=_auth_headers(token),
        json={"symbol": "btc/usdt"},
    )
    assert response.status_code == 400
