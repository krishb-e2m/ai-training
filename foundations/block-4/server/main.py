import os
import psycopg
from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)

# Allow browser requests only from the configured frontend origin
FRONTEND_ORIGIN = os.environ.get("FRONTEND_ORIGIN", "http://localhost:3000").rstrip("/")
DATABASE_URL = os.environ.get("DATABASE_URL")

CORS(app, resources={r"/api/*": {"origins": FRONTEND_ORIGIN}})


@app.get("/health")
def health():
    return jsonify({"status": "ok"}), 200


@app.get("/api/message")
def get_message():
    if not DATABASE_URL:
        app.logger.error("DATABASE_URL is not configured")
        return jsonify({"error": "Server database configuration is missing."}), 500

    try:
        with psycopg.connect(DATABASE_URL, connect_timeout=5) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT id, content FROM messages ORDER BY id LIMIT 1")
                row = cur.fetchone()
    except Exception as exc:
        # Log only the error type so credentials in DATABASE_URL are never exposed
        app.logger.error("Database query failed (%s)", type(exc).__name__)
        return jsonify({"error": "Failed to fetch message from the database."}), 500

    if row is None:
        return jsonify({"error": "No message found in the database."}), 404

    return jsonify({"id": row[0], "content": row[1]}), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    app.run(host="0.0.0.0", port=port)
