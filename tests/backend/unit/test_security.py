from __future__ import annotations

from app.security import (
    create_access_token,
    decode_access_token,
    get_password_hash,
    verify_password,
)


def test_password_hash_roundtrip() -> None:
    plain_password = "SuperSecure123"
    password_hash = get_password_hash(plain_password)

    assert password_hash != plain_password
    assert verify_password(plain_password, password_hash) is True
    assert verify_password("WrongPassword123", password_hash) is False


def test_access_token_roundtrip_contains_subject() -> None:
    access_token = create_access_token(subject="42")

    payload = decode_access_token(access_token)

    assert payload is not None
    assert payload["sub"] == "42"
