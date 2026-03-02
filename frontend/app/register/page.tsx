"use client";

import { FormEvent, useState } from "react";
import Link from "next/link";
import { useAppRouter } from "@/lib/router";
import { registerUser } from "@/lib/api";
import { setAccessToken } from "@/lib/auth";

export default function RegisterPage() {
  const router = useAppRouter();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  async function onSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError(null);
    setLoading(true);

    try {
      const token = await registerUser(email.trim(), password);
      setAccessToken(token.access_token);
      router.push("/dashboard");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Registration failed");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="page-shell">
      <section className="panel" style={{ padding: "28px", maxWidth: "560px", margin: "0 auto" }}>
        <h1 style={{ marginTop: 0 }}>Create Account</h1>
        <p className="muted">Register and start tracking up to 50 symbol pairs.</p>

        <form onSubmit={onSubmit} style={{ display: "grid", gap: "14px" }}>
          <label htmlFor="email" style={{ display: "grid", gap: "6px" }}>
            <span>Email</span>
            <input
              id="email"
              className="input"
              type="email"
              value={email}
              onChange={(event) => setEmail(event.target.value)}
              required
            />
          </label>

          <label htmlFor="password" style={{ display: "grid", gap: "6px" }}>
            <span>Password</span>
            <input
              id="password"
              className="input"
              type="password"
              value={password}
              onChange={(event) => setPassword(event.target.value)}
              minLength={8}
              required
            />
          </label>

          {error ? <p className="error-text">{error}</p> : null}

          <button className="btn btn-primary" type="submit" disabled={loading}>
            {loading ? "Creating..." : "Create Account"}
          </button>
        </form>

        <p className="muted" style={{ marginBottom: 0 }}>
          Already registered? <Link href="/login">Sign in</Link>
        </p>
      </section>
    </main>
  );
}
