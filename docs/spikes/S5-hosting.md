# S5: Hosting and budget alerts

**Question:** Where do `web/`, `api/`, Postgres and dataset samples live, within about $10–15/month fixed?

## Plan

| Piece | Choice | Est. monthly |
|---|---|---|
| `web/` (static build) | Cloudflare Pages | $0 |
| Dataset samples (Parquet) | Cloudflare R2: 10 GB free, no egress fees | $0 |
| `api/` (FastAPI) + git CORS proxy | One Fly.io Machine, shared-cpu, 512 MB, always on | ~$4–5 |
| Postgres | Fly Managed Postgres Developer (pauses when idle, 1 GB) | ~$4 |
| Domain | Any registrar | ~$1 |
| **Total** | | **≈ $9–10** |

Neon's or Supabase's free Postgres tier is the fallback if the $4 matters. Keeping API, DB and paid containers on Fly means one provider to watch.

## Budget guardrails (PRD §8: $100/month total)

- **Fly.io:** usage alerts at $25 / $50 / $75 in cost management; containers auto-stop on idle.
- **Anthropic Console:** a dedicated workspace for Helpr-provided AI, with a monthly spend limit of $60 and email alerts.
- **App-level:** per-user $5 AI cap (B2), plus a global kill switch for Helpr-provided AI that the admin dashboard can flip (B3).
- **Cloudflare:** free tier; an R2 usage notification if storage passes 8 GB.

## Verdict

Go with Cloudflare Pages + R2 for static files and data, and Fly.io for the API, Postgres and containers. **Needs Evan:** a Fly.io account and a Cloudflare account (both free to start), before V1 (deployed skeleton) in week 2.
