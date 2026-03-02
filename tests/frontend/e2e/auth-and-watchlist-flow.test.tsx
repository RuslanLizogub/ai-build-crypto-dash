import { cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

import LoginPage from "../../../frontend/app/login/page";
import RegisterPage from "../../../frontend/app/register/page";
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

describe("UI flow tests", () => {
  it("register -> auto-login -> open dashboard", async () => {
    const fetchMock = vi.fn().mockResolvedValue(
      ok({ access_token: "token-flow", token_type: "bearer" }),
    );

    vi.stubGlobal("fetch", fetchMock);

    render(<RegisterPage />);

    fireEvent.change(screen.getByLabelText(/^email$/i), {
      target: { value: "flow@example.com" },
    });
    fireEvent.change(screen.getByLabelText(/^password$/i), {
      target: { value: "password123" },
    });

    fireEvent.click(screen.getByRole("button", { name: /create account/i }));

    await waitFor(() => expect(pushMock).toHaveBeenCalledWith("/dashboard"));
    expect(localStorage.getItem("cw_access_token")).toBe("token-flow");
  });

  it("load dashboard -> add and remove symbol", async () => {
    localStorage.setItem("cw_access_token", "token-abc");

    let watchlist: Array<{ id: number; user_id: number; symbol: string; created_at: string }> = [];

    const fetchMock = vi.fn().mockImplementation((url: string, init?: RequestInit) => {
      const method = init?.method ?? "GET";

      if (method === "GET") {
        return Promise.resolve(ok(watchlist));
      }

      if (method === "POST") {
        const created = {
          id: 2,
          user_id: 1,
          symbol: "ETH/USDT",
          created_at: "2026-03-02T11:00:00Z",
        };
        watchlist = [...watchlist, created];
        return Promise.resolve(ok(created));
      }

      if (method === "DELETE") {
        const itemId = Number(url.split("/").pop());
        watchlist = watchlist.filter((item) => item.id !== itemId);
        return Promise.resolve(ok({}));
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

    expect(await screen.findByText("ETH/USDT")).toBeInTheDocument();

    fireEvent.click(screen.getByRole("button", { name: /remove ETH\/USDT/i }));

    await waitFor(() => {
      expect(screen.queryByText("ETH/USDT")).not.toBeInTheDocument();
    });
  });

  it("login page shows backend auth error", async () => {
    const fetchMock = vi.fn().mockResolvedValue({
      ok: false,
      json: async () => ({ detail: "Invalid credentials" }),
      statusText: "Invalid credentials",
    });

    vi.stubGlobal("fetch", fetchMock);

    render(<LoginPage />);

    fireEvent.change(screen.getByLabelText(/^email$/i), {
      target: { value: "flow@example.com" },
    });
    fireEvent.change(screen.getByLabelText(/^password$/i), {
      target: { value: "wrong" },
    });

    fireEvent.click(screen.getByRole("button", { name: /sign in/i }));

    expect(await screen.findByText(/invalid credentials/i)).toBeInTheDocument();
  });
});
