# DECISIONS

Append-only log of decisions with a real trade-off: what we chose, what we rejected, and why.
Claude drafts each entry, and Evan confirms it. Entries marked **Proposed** are still waiting on Evan.

---

## D-001 — 2026-12-18 — License: MIT for code, CC BY 4.0 for content
**Status:** Confirmed (Q2, decided 2026-12-18).
- **Chose:** MIT for the code; CC BY 4.0 for `content/`.
- **Rejected:** a single license for everything; a non-commercial content license (CC BY-NC).
- **Why:** Lessons are prose and need a content license. CC BY keeps them reusable, including commercially, which matches Helpr being a paid product built on public-domain data.

## D-002 — 2026-12-18 — Free-tier data: Parquet samples, ~2M rows per table max
**Status:** Proposed (from S1).
- **Chose:** ship samples only as Parquet. The default is 500K–1M rows, with a ceiling of about 2M rows (~12 MB) per table.
- **Rejected:** CSV samples; larger samples in the browser.
- **Why:** DuckDB in WebAssembly is 10–15× slower on CSV than on Parquet. wasm32 caps a tab at 4 GB of memory. Learners lose the "read a CSV" exercise in the free tier; it moves to synthetic files or to paid.

## D-003 — 2026-12-18 — Polars in the free tier is in-memory only
**Status:** Proposed (from S1).
- **Chose:** teach Polars in the browser via `duckdb.sql(...).pl()` or `pl.from_pandas`. Polars file I/O becomes a paid-container lesson.
- **Rejected:** dropping Polars from the free tier; waiting for Pyodide's Polars to support file I/O.
- **Why:** Polars' in-memory operations work and are fast, but its `read_*`/`scan_*`/`write_*` functions are broken in Pyodide's build. Re-test on each Pyodide upgrade.

## D-004 — 2026-12-18 — GitHub OAuth App, not a GitHub App
**Status:** Proposed (from S2).
- **Chose:** an OAuth App. Sign-in asks for no scopes; the first push upgrades to `public_repo`, and private repos are an opt-in to `repo`.
- **Rejected:** a GitHub App, which has finer-grained permissions but has to be installed on each repo.
- **Why:** Learners should be able to push to any repo they own without an install step. The cost is broader scopes once granted, so the token is stored encrypted server-side.

## D-005 — 2026-12-18 — Self-host the git CORS proxy
**Status:** Proposed (from S2).
- **Chose:** `@isomorphic-git/cors-proxy` as a small Node service next to the API. It's locked to the Helpr origin, only forwards to `github.com`, requires a Helpr session and is rate-limited per user.
- **Rejected:** the public `cors.isomorphic-git.org`, which has no SLA and is a third party seeing users' tokens.
- **Why:** GitHub's git endpoints block CORS. Users' tokens pass through the proxy, so it has to be ours. The cost is one more service to run.

## D-006 — 2026-12-18 — BYOK: Anthropic and Google direct, OpenAI through the relay
**Status:** Proposed (from S4).
- **Chose:** call Anthropic (with its browser-access header) and Google directly from the browser. OpenAI goes through a stateless relay with a host allowlist.
- **Rejected:** routing every provider through the relay; storing users' keys server-side.
- **Why:** Calling providers directly keeps keys off Helpr servers. OpenAI blocks browser CORS, so it can't be called that way. Keeping the relay generic lets a provider move between direct and relay by config.

## D-007 — 2026-12-18 — Hosting: Cloudflare Pages + R2, Fly.io for API and Postgres
**Status:** Proposed (from S5). **Open sub-question:** how web (Pages) and api (Fly) share a session cookie: a custom domain, or a Pages proxy for `/api` (see `BLOCKED.md`).
- **Chose:** Cloudflare Pages (web), R2 (dataset samples, no egress fees), Fly Machine (API + git proxy), Fly Managed Postgres Developer. About $9–10/month.
- **Rejected:** Neon or Supabase free Postgres (kept as the fallback if the ~$4 matters); a single host for everything.
- **Why:** R2's lack of egress fees suits serving samples. Keeping the API, database and paid containers on Fly means one bill and one set of alerts.

## D-008 — 2026-12-18 — Paid containers: Fly Machines (provisional)
**Status:** Proposed (from S3); hands-on test still pending, which closes Q4.
- **Chose:** Fly.io Machines with one volume per user, auto-stopping when idle.
- **Rejected for now:** Fly Sprites (kept as the fallback; ~$0.06/hr but less orchestration work), E2B and Daytona (pricier, and persistence takes extra work).
- **Why:** Machines are the cheapest, at about $0.35–0.70 per user per month for 30 hours. The cost is that we write the start/stop and volume logic ourselves.
