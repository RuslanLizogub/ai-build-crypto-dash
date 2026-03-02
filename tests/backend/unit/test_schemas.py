from __future__ import annotations

import pytest
from pydantic import ValidationError

from app.schemas import WatchlistCreateRequest


@pytest.mark.parametrize(
    "symbol",
    [
        "BTC/USDT",
        "ETH2/USD1",
        "SOL/USDC",
    ],
)
def test_watchlist_symbol_accepts_contract_format(symbol: str) -> None:
    payload = WatchlistCreateRequest(symbol=symbol)
    assert payload.symbol == symbol


@pytest.mark.parametrize(
    "symbol",
    [
        "btc/usdt",
        "BTCUSDT",
        "BT/USDTT_TOO_LONG",
        "B/USDT",
        "BTC/U",
        "BTC/-USDT",
    ],
)
def test_watchlist_symbol_rejects_invalid_format(symbol: str) -> None:
    with pytest.raises(ValidationError):
        WatchlistCreateRequest(symbol=symbol)
