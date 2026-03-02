export type TokenResponse = {
  access_token: string;
  token_type: "bearer";
};

export type WatchlistItem = {
  id: number;
  user_id: number;
  symbol: string;
  created_at: string;
};

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

async function parseApiResponse<T>(response: Response): Promise<T> {
  if (response.ok) {
    if (response.status === 204) {
      return {} as T;
    }
    return (await response.json()) as T;
  }

  let detail = "Unexpected API error";
  try {
    const body = (await response.json()) as { detail?: string };
    if (body.detail) {
      detail = body.detail;
    }
  } catch {
    detail = response.statusText || detail;
  }

  throw new Error(detail);
}

export async function registerUser(email: string, password: string): Promise<TokenResponse> {
  const response = await fetch(`${API_BASE_URL}/auth/register`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ email, password }),
  });

  return parseApiResponse<TokenResponse>(response);
}

export async function loginUser(email: string, password: string): Promise<TokenResponse> {
  const response = await fetch(`${API_BASE_URL}/auth/login`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ email, password }),
  });

  return parseApiResponse<TokenResponse>(response);
}

function authHeaders(token: string): HeadersInit {
  return {
    "Content-Type": "application/json",
    Authorization: `Bearer ${token}`,
  };
}

export async function fetchWatchlist(token: string): Promise<WatchlistItem[]> {
  const response = await fetch(`${API_BASE_URL}/watchlist`, {
    method: "GET",
    headers: authHeaders(token),
  });

  return parseApiResponse<WatchlistItem[]>(response);
}

export async function createWatchlistItem(token: string, symbol: string): Promise<WatchlistItem> {
  const response = await fetch(`${API_BASE_URL}/watchlist`, {
    method: "POST",
    headers: authHeaders(token),
    body: JSON.stringify({ symbol }),
  });

  return parseApiResponse<WatchlistItem>(response);
}

export async function deleteWatchlistItem(token: string, id: number): Promise<void> {
  const response = await fetch(`${API_BASE_URL}/watchlist/${id}`, {
    method: "DELETE",
    headers: authHeaders(token),
  });

  await parseApiResponse<void>(response);
}
