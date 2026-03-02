import { cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

import DashboardPage from "../../../frontend/app/dashboard/page";

const pushMock = vi.fn();

vi.mock("@/lib/router", () => ({
  useAppRouter: () => ({ push: pushMock, replace: pushMock }),
}));

beforeEach(() => {
  pushMock.mockReset();
  localStorage.clear();
});

afterEach(() => {
  cleanup();
  vi.restoreAllMocks();
  vi.unstubAllGlobals();
});

function ok<T>(payload: T) {
  return {
    ok: true,
    json: async () => payload,
    status: 200,
  };
}

function fail(detail: string) {
  return {
    ok: false,
    json: async () => ({ detail }),
    statusText: detail,
  };
}

describe("DashboardPage", () => {
  it("loads watchlist and renders symbols", async () => {
    localStorage.setItem("cw_access_token", "token");

    const fetchMock = vi.fn().mockImplementation(() =>
      Promise.resolve(
        ok([{ id: 1, user_id: 1, symbol: "BTC/USDT", created_at: "2026-03-01T10:00:00Z" }]),
      ),
    );

    vi.stubGlobal("fetch", fetchMock);

    render(<DashboardPage />);

    expect(await screen.findByText("BTC/USDT")).toBeInTheDocument();
    expect(fetchMock.mock.calls.length).toBeGreaterThan(0);
  });

  it("shows API error when add symbol returns 422", async () => {
    localStorage.setItem("cw_access_token", "token");

    const fetchMock = vi.fn().mockImplementation((_: string, init?: RequestInit) => {
      const method = init?.method ?? "GET";
      if (method === "GET") {
        return Promise.resolve(ok([]));
      }
      if (method === "POST") {
        return Promise.resolve(fail("Watchlist limit reached"));
      }
      return Promise.resolve(ok({}));
    });

    vi.stubGlobal("fetch", fetchMock);

    render(<DashboardPage />);

    await screen.findByRole("heading", { name: /my watchlist/i });

    fireEvent.change(screen.getByLabelText(/symbol/i), {
      target: { value: "ETH/USDT" },
    });

    fireEvent.click(screen.getByRole("button", { name: /add symbol/i }));

    expect(await screen.findByText(/watchlist limit reached/i)).toBeInTheDocument();
  });

  it("redirects to login when no token", async () => {
    const fetchMock = vi.fn();
    vi.stubGlobal("fetch", fetchMock);

    render(<DashboardPage />);

    await waitFor(() => expect(pushMock).toHaveBeenCalledWith("/login"));
    expect(fetchMock).not.toHaveBeenCalled();
  });
});
