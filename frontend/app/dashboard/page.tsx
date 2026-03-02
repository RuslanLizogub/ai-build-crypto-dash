"use client";

import { FormEvent, useEffect, useMemo, useState } from "react";
import { useAppRouter } from "@/lib/router";
import {
  WatchlistItem,
  createWatchlistItem,
  deleteWatchlistItem,
  fetchWatchlist,
} from "@/lib/api";
import { clearAccessToken, getAccessToken } from "@/lib/auth";

export default function DashboardPage() {
  const router = useAppRouter();
  const [loading, setLoading] = useState(true);
  const [items, setItems] = useState<WatchlistItem[]>([]);
  const [symbol, setSymbol] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const token = useMemo(() => getAccessToken(), []);

  useEffect(() => {
    if (!token) {
      router.push("/login");
      return;
    }

    let active = true;

    async function loadWatchlist() {
      try {
        const data = await fetchWatchlist(token);
        if (active) {
          setItems(data);
        }
      } catch (err) {
        if (active) {
          const message = err instanceof Error ? err.message : "Failed to load watchlist";
          setError(message);
          if (/unauthorized/i.test(message)) {
            clearAccessToken();
            router.push("/login");
          }
        }
      } finally {
        if (active) {
          setLoading(false);
        }
      }
    }

    void loadWatchlist();

    return () => {
      active = false;
    };
  }, [router, token]);

  async function onAddSymbol(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();

    if (!token) {
      return;
    }

    setError(null);
    setBusy(true);

    try {
      const created = await createWatchlistItem(token, symbol.trim().toUpperCase());
      setItems((prev) => [...prev, created]);
      setSymbol("");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to add symbol");
    } finally {
      setBusy(false);
    }
  }

  async function onDeleteSymbol(item: WatchlistItem) {
    if (!token) {
      return;
    }

    setError(null);
    setBusy(true);

    try {
      await deleteWatchlistItem(token, item.id);
      setItems((prev) => prev.filter((existing) => existing.id !== item.id));
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to remove symbol");
    } finally {
      setBusy(false);
    }
  }

  return (
    <main className="page-shell">
      <section className="panel" style={{ padding: "20px", marginBottom: "14px" }}>
        <h1 style={{ marginTop: 0 }}>My Watchlist</h1>
        <p className="muted" style={{ marginBottom: 0 }}>
          Manage your personal symbol pairs. Limit: 50 symbols.
        </p>
      </section>

      <section className="panel" style={{ padding: "20px", marginBottom: "14px" }}>
        <form onSubmit={onAddSymbol} style={{ display: "grid", gap: "10px", maxWidth: "460px" }}>
          <label htmlFor="symbol" style={{ display: "grid", gap: "6px" }}>
            <span>Symbol</span>
            <input
              id="symbol"
              className="input"
              type="text"
              placeholder="BTC/USDT"
              value={symbol}
              onChange={(event) => setSymbol(event.target.value)}
              required
            />
          </label>
          <button type="submit" className="btn btn-primary" disabled={busy}>
            Add Symbol
          </button>
        </form>
      </section>

      {error ? (
        <section className="panel" style={{ padding: "14px", marginBottom: "14px" }}>
          <p className="error-text" style={{ margin: 0 }}>
            {error}
          </p>
        </section>
      ) : null}

      <section className="panel" style={{ padding: "20px" }}>
        {loading ? <p className="muted">Loading watchlist...</p> : null}

        {!loading && items.length === 0 ? (
          <p className="muted">Your watchlist is empty. Add your first symbol above.</p>
        ) : null}

        {!loading && items.length > 0 ? (
          <ul style={{ margin: 0, padding: 0, listStyle: "none", display: "grid", gap: "10px" }}>
            {items.map((item) => (
              <li
                key={item.id}
                style={{
                  border: "1px solid rgba(145, 203, 246, 0.2)",
                  borderRadius: "12px",
                  padding: "12px 14px",
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "space-between",
                  gap: "12px",
                }}
              >
                <div>
                  <strong>{item.symbol}</strong>
                  <p className="muted" style={{ margin: "2px 0 0", fontSize: "12px" }}>
                    Added {new Date(item.created_at).toLocaleString()}
                  </p>
                </div>
                <button
                  type="button"
                  className="btn btn-secondary"
                  aria-label={`Remove ${item.symbol}`}
                  onClick={() => void onDeleteSymbol(item)}
                  disabled={busy}
                >
                  Remove
                </button>
              </li>
            ))}
          </ul>
        ) : null}
      </section>
    </main>
  );
}
