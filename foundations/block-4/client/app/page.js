"use client";

import { useEffect, useState } from "react";

const API_BASE_URL = (process.env.NEXT_PUBLIC_API_URL || "").replace(/\/+$/, "");

export default function HomePage() {
  const [status, setStatus] = useState("loading");
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  useEffect(() => {
    if (!API_BASE_URL) {
      setError("NEXT_PUBLIC_API_URL is not configured.");
      setStatus("error");
      return;
    }

    let cancelled = false;

    async function loadMessage() {
      try {
        const res = await fetch(`${API_BASE_URL}/api/message`);
        const data = await res.json().catch(() => null);

        if (!res.ok) {
          throw new Error(data?.error || `Request failed with status ${res.status}`);
        }

        if (!cancelled) {
          setMessage(data?.content ?? "");
          setStatus("success");
        }
      } catch (err) {
        if (!cancelled) {
          setError(err.message || "Could not load message from the API.");
          setStatus("error");
        }
      }
    }

    loadMessage();

    return () => {
      cancelled = true;
    };
  }, []);

  return (
    <main className="card">
      <h1>Hello World Full-Stack App</h1>

      {status === "loading" && (
        <p className="status loading">Loading message from API...</p>
      )}

      {status === "success" && (
        <p className="status success">{message}</p>
      )}

      {status === "error" && (
        <p className="status error">Error: {error}</p>
      )}
    </main>
  );
}
