# Hello World Full-Stack App

A minimal, beginner-friendly full-stack training app built with **Next.js**, **Flask**, and **PostgreSQL 17**, orchestrated locally with **Docker Compose**.

When you open the frontend in your browser, it sends a `GET /api/message` request to the Flask API, which queries a single row (`"Hello from Postgres!"`) from PostgreSQL and returns it as JSON.

## Folder Structure

```text
foundations/block-4/
  client/
    app/
      globals.css
      layout.js
      page.js
    .dockerignore
    Dockerfile
    next.config.mjs
    package.json
  server/
    .dockerignore
    Dockerfile
    main.py
    requirements.txt
  db/
    Dockerfile
    init.sql
  .env.example
  .gitignore
  compose.yaml
  README.md
```

## Prerequisites

- [Git](https://git-scm.com/)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (includes Docker Compose) — make sure Docker is running before starting the app

## Run Locally (Fresh Clone)

1. Navigate to this directory:

   ```bash
   cd foundations/block-4
   ```

2. Copy `.env.example` to `.env`:

   **Windows (PowerShell):**
   ```powershell
   Copy-Item .env.example .env
   ```

   **macOS / Linux:**
   ```bash
   cp .env.example .env
   ```

   You can leave the default local values unchanged.

3. Build and start all three services:

   ```bash
   docker compose up --build
   ```

   (Add `-d` to run in the background: `docker compose up --build -d`.)

## URLs to Open

- **Frontend (Next.js):** http://localhost:3000
- **API Message endpoint:** http://localhost:8000/api/message
- **API Health check:** http://localhost:8000/health

## Environment Variables

| Variable | Used by | Description | Local default (`.env.example`) |
| --- | --- | --- | --- |
| `POSTGRES_USER` | `db` | PostgreSQL username | `postgres` |
| `POSTGRES_PASSWORD` | `db` | PostgreSQL password (placeholder for local dev only) | `local_dev_password` |
| `POSTGRES_DB` | `db` | Database name created on startup | `hello_world` |
| `DATABASE_URL` | `server` | PostgreSQL connection URI (uses Compose host `db`) | `postgresql://postgres:local_dev_password@db:5432/hello_world` |
| `FRONTEND_ORIGIN` | `server` | Allowed browser origin for CORS | `http://localhost:3000` |
| `NEXT_PUBLIC_API_URL` | `client` (build-time) | API base URL requested by the browser | `http://localhost:8000` |
| `PORT` | `server` | Port gunicorn binds to inside the container | `8000` |

## Stop the App

Stop and remove the containers (keeps your database data):

```bash
docker compose down
```

If you ran in the foreground, press `Ctrl+C` first.

## Reset the Database

PostgreSQL only runs `db/init.sql` the **first time** its data volume is created. After editing `db/init.sql`, wipe the named volume and rebuild:

```bash
docker compose down -v
docker compose up --build
```

## Troubleshooting

- **`Set ... in .env` error when running Docker Compose:** You skipped copying `.env.example` to `.env`, or you ran the command from outside `foundations/block-4/`.
- **Docker daemon / pipe error:** Make sure Docker Desktop is open and running, then retry.
- **Port `3000` or `8000` already in use:** Stop the other process using that port, or change the host port mapping in `compose.yaml` (and update `FRONTEND_ORIGIN` / `NEXT_PUBLIC_API_URL` accordingly).
- **CORS error in the browser console:** Confirm `FRONTEND_ORIGIN` in `.env` matches the exact URL in your browser address bar (`http://localhost:3000`, with no trailing path). Restart `server` after changing it.
- **Frontend still calls the old API URL after editing `.env`:** `NEXT_PUBLIC_API_URL` is baked into the Next.js bundle during the Docker build. Rebuild with `docker compose up --build client`.
- **Changes to `db/init.sql` do not show up:** The existing `postgres_data` volume skips init scripts. Run `docker compose down -v` and then `docker compose up --build`.
- **API returns `500` on `/api/message`:** Check `DATABASE_URL` matches `POSTGRES_USER`, `POSTGRES_PASSWORD`, and `POSTGRES_DB`, and check logs with `docker compose logs server db`.

## Public URL

[https://ai-training-eight-nu.vercel.app/](https://ai-training-eight-nu.vercel.app/)
