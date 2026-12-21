# helpr-api

Backend for Helpr. See the repo-root `AGENTS.md` for commands.

```sh
uv sync
uv run pytest
uv run uvicorn helpr_api.app:app --reload
```

## Environment variables

Set these in `api/.env` locally (never committed) and as Fly secrets in production.

| Variable | Needed from | What |
|---|---|---|
| `LOG_LEVEL` | now | `DEBUG`, `INFO` (default), `WARNING` or `ERROR`. An unknown value fails at startup. |
| `GITHUB_CLIENT_ID` / `GITHUB_CLIENT_SECRET` | V2 | GitHub OAuth App. Dev callback: `http://localhost:5173/auth/callback`. |
| `DATABASE_URL` | V2 | Postgres connection string. |
| `SESSION_SECRET` | V2 | Signs session cookies. Generate with `python -c "import secrets; print(secrets.token_urlsafe(32))"`. |
