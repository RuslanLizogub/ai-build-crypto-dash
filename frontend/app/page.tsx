"use client";

import { useEffect } from "react";
import { useAppRouter } from "@/lib/router";
import { getAccessToken } from "@/lib/auth";

export default function HomePage() {
  const router = useAppRouter();

  useEffect(() => {
    if (getAccessToken()) {
      router.replace("/dashboard");
      return;
    }
    router.replace("/login");
  }, [router]);

  return (
    <main className="page-shell">
      <section className="panel" style={{ padding: "24px" }}>
        <p className="muted">Redirecting...</p>
      </section>
    </main>
  );
}
