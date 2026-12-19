# PRD — Helpr

_A browser IDE for learning Python data analysis, git and AI-assisted coding on curated public data._
_This document is the **what** and **why**. `TASKS.md` (next) is the plan derived from it._

Status: **draft v0.2** (2026-12-18), written from an interview with Evan. Open questions are in §14.

---

## 1. Purpose

Helpr has two goals, and both are first-class:

1. **Teach.** Give analysts who already think in SQL/SAS a guided, hands-on path into Python data analysis, the terminal, git and agent-assisted coding.
2. **Show.** Be a public portfolio piece that demonstrates a real, working small business Evan built end to end: product, infrastructure, billing, cost model and content.

The subscription exists to **cover server and AI costs**, not to make a profit. It is at cost during development and carries a modest margin during beta.

## 2. Audience

- **Primary:** working analysts (Evan's coworkers are the model) who know some SQL and/or SAS. They have little Python, little or no git, and no experience with agent-assisted coding. They are **not** programming beginners.
- **Secondary:** anyone in the public who finds the site and wants the same path.
- Not for: complete beginners to programming, or experienced software engineers.

## 3. Product summary

A web IDE with four panes and a guided-module layer on top:

| Pane | What it is |
|---|---|
| **Editor + file tree** | A real file system the learner owns: create, edit, rename and delete files; open notebooks-as-scripts. |
| **Terminal** | Shell practice: `ls`, `cd`, `cat`, `python`, `pytest`, `git …`. Simulated in the browser on free, a real Linux shell on paid. |
| **Data explorer** | Browse the curated datasets: schemas, previews and row counts, plus "load into Python" snippets. |
| **AI pane** | Chat with the AI of the user's choice, in one of three modes (§7). It can see the open file, the module and the terminal output. |

**Modules** sit on top. Each module step is a short lesson plus a task whose **hidden test is the spec**, carried over from Evan's `learn` exercise ladders. Helpr grades the work and tracks progress per step.

## 4. Content

### 4.1 Module format (from `learn` + `tutor`)

- Each step has: a lesson (markdown), a starter file with a stub sentinel, hidden pytest tests, and hints arranged as a ladder.
- **Progress statuses** (from `tutor`): `unseen` → `failing` → `shaky` (passed after retries or after revealing the answer) → `solid` (passed first try with no peek). "Next" serves failing steps first, then unseen, then shaky.
- Unattempted steps are skipped, not failed. A cold redo archives the old attempt.
- Content lives in the repo as plain files (markdown + `.py` + YAML metadata), so it is reviewable and versioned.

### 4.2 Tracks

| Track | Feb 1 | Source material |
|---|---|---|
| **Python for SQL/SAS people:** pandas and Polars idioms side by side with the SQL they replace, plus DuckDB SQL from Python | **Yes (complete)** | `learn/sql`, `learn/big_data` (Polars → DuckDB tiers) |
| **Git for analysts:** init, commit, branch, merge, push to your own GitHub, and recovering from mistakes | Outline + first steps | new |
| **Professional tools:** uv, pathlib, pytest, fixtures, TDD, ruff, pre-commit hooks, and the RECL loop for AI-assisted work | After Feb 1 | `professional-python` talks |
| PySpark / Databricks | Later (paid containers only) | `learn/big_data` Spark tier, `learn/spark-databricks` |
| TypeScript | Later | `learn/typescript` |

### 4.3 Datasets (national, public domain, plentiful)

Helpr charges money, so every dataset must permit commercial use and redistribution. The rule is simple: **U.S. federal data**, which is public domain under [17 U.S.C. § 105](https://www.law.cornell.edu/uscode/text/17/105). Each dataset is national in scope, refreshed regularly, and large enough that the paid tier has real "big data" to chew on. The browser tier gets samples.

| Dataset | Agency | Shape | Used for |
|---|---|---|---|
| **Airline On-Time Performance** | DOT / BTS | ~500K flights per month, every U.S. carrier and airport | Grouping, time series, delay analysis, joins to weather |
| **Medicare Part D Prescribers by Provider and Drug** | CMS | ~25M rows per year, national | Big aggregations, top-N, per-capita rates. It's familiar ground for healthcare analysts. |
| **Fatality Analysis Reporting System (FARS)** | DOT / NHTSA | Annual, multi-table relational (crash → vehicle → person) | Joins and keys. FARS is also published as **SAS datasets**, which makes a natural SAS → Python bridge. |
| **GHCN-Daily weather, U.S. stations only** | NOAA | Daily, thousands of stations, decades | Joins with flights and crashes, dates, missing data |
| **American Community Survey** summary tables | Census Bureau | State, county and ZIP-level demographics | Denominators and per-capita joins for every dataset above |
| **USAspending awards** | Treasury | Every federal contract and grant | Messy real-world strings, money, large files |
| **Baby names by state** | SSA | Small, tidy, 100+ years | The first-day warm-up dataset |
| Synthetic datasets (e.g. a store's orders, personal finance statements) | Ours | Any shape we need | Teaching-specific shapes, messy-data exercises |

Caveats to enforce when building `DATASET.md`:
- **GHCN-Daily:** use U.S. stations only. Some non-U.S. station data in GHCN carries restrictions on commercial use.
- **CMS:** avoid files that embed AMA CPT/HCPCS code descriptions, which are copyrighted. Part D drug-level files are fine.
- **Olist and NYC taxi are out.** Olist is CC BY-NC-SA (non-commercial), and taxi is overused. Exercises from `learn` that use those schemas get ported to the datasets above, or to a synthetic store dataset in Olist's shape.
- Every dataset ships with a `DATASET.md` that covers the source, license, attribution text, retrieval date and checksum.
- No employer data, no real personal data. Everything in the repo is public-safe from the first commit.

## 5. Tiers

| Capability | Free | Paid |
|---|---|---|
| Python | In the browser (Pyodide/WebAssembly) | Real container (CPython, uv, full libraries) |
| Terminal | Simulated shell in the browser | Real Linux shell |
| File system | In the browser, persisted (IndexedDB/OPFS) | Container volume, persisted |
| Git | In the browser (isomorphic-git), **including push to the user's own GitHub** | Real git |
| Datasets | Samples | Samples + full |
| Modules and grading | All tracks | All tracks |
| AI: bring your own key | Yes (Anthropic, OpenAI, Google) | Yes |
| AI: provided by Helpr | No at launch (see §14) | Yes, with a monthly cap |
| Agent CLIs (Claude Code, Codex) in the terminal, signed in with the user's own account | No | After Feb 1 (§7.3) |

## 6. Accounts and git

- **Sign in with GitHub** (OAuth). It is the only sign-in at launch. It doubles as the git remote connection.
- Scopes are kept minimal: public profile, plus repo access only when the user first chooses to push.
- Email sign-in may come later.

## 7. AI

### 7.1 Modes

| Mode | Behavior |
|---|---|
| **Tutor** | Socratic. Asks clarifying questions and gives hints one rung at a time. Reveals the answer only if the user asks twice, and revealing marks the step `shaky`. Based on the `tutor` AGENTS.md persona. |
| **Advisor** | Answers questions directly, explains errors and concepts, and reviews code. Doesn't write into the user's files. |
| **Agent** | Full assistant: can edit files and run commands in the workspace, and each action needs the user's approval. This is where users practice agent-assisted coding. |

The user picks the mode per conversation. A module may suggest a default (e.g. Tutor for graded steps).

### 7.2 Providers

- **Bring your own key:** the user pastes an Anthropic, OpenAI or Google API key. Calls go from the browser directly to the provider where its CORS policy allows, or else through a stateless Helpr relay that never stores the key. Keys stay in the browser by default.
- **Helpr-provided (paid):** Helpr's own API keys, metered per user against a monthly cap. Default models: **Claude Haiku 5.5** for Tutor and Advisor, **Claude Sonnet 5.5** for Agent mode.
- **Developer-only adapter:** for Evan's own testing, an adapter that runs through the Claude Agent SDK on Evan's Claude subscription, which includes a monthly Agent SDK credit for personal programmatic use. It is disabled in production builds and never serves another user.

### 7.3 Users' own subscriptions

- A web app may **not** sign users in with their claude.ai or ChatGPT account, or route requests through those plans (Anthropic's terms forbid it; Codex's ChatGPT sign-in only works in OpenAI's own Codex apps).
- What *is* allowed is the official **Claude Code** (unmodified) or **Codex** CLI in a paid user's real terminal, where the user signs in with their own account. Helpr must then accept Anthropic's Commercial Terms, leave all of the CLI's built-in sign-in methods intact, and never pay for or intermediate that usage. This comes after Feb 1.

## 8. Pricing and cost model

Estimates from list prices on 2026-12-18. They get re-checked before beta.

**Fixed: about $10–15/month.** A small app server, a free-tier Postgres, a domain, and object storage for datasets.

**Free user: about $0.** Compute and git run in the user's browser, and AI is bring-your-own-key. The only cost is bandwidth for samples and the app bundle.

**Paid user, worst case per month:**

| Item | Estimate |
|---|---|
| Container, 30 hours at ~$0.01/hr plus a 1 GB volume | ~$0.50 |
| Helpr-provided AI, hard cap | ≤ $5.00 |
| Stripe fee on $10 (2.9% + $0.30) | ~$0.59 |
| **Total** | **≈ $6.10** |

A typical paid user is closer to $2–3. A Haiku 5.5 tutor message costs under $0.001 ($0.10 / $0.50 per million tokens in / out). Agent mode on Sonnet 5.5 ($2 / $10) is what the cap is for.

**Price:**
- **Development:** at cost, about **$6/month** (only invited testers, if anyone).
- **Beta:** **$10/month.** That's about a 40% margin for a user at the cap and more for a typical one. Four paid users cover the fixed costs.
- **Spending guardrail:** total platform spend is capped at **$100/month** during development and beta. That means provider budget alerts, a per-user AI cap, auto-stopping containers, and a global kill switch for Helpr-provided AI.

## 9. Architecture (initial proposal)

- **Frontend:** TypeScript + React. Monaco for the editor, xterm.js for the terminal, and Pyodide in a Web Worker for Python. isomorphic-git runs on the same browser file system, with a small CORS proxy for GitHub.
- **Backend:** Python (FastAPI). It handles auth (GitHub OAuth), the user and progress database (Postgres), Stripe billing, the AI gateway (provider adapters, metering, caps, the bring-your-own-key relay), dataset serving and container orchestration.
- **Paid containers:** one container per user with a persistent volume that stops automatically when idle. The terminal connects over a WebSocket. Leading candidate is Fly.io Machines (cheap per-second billing); alternatives are Fly Sprites, E2B and Daytona. To be decided in a spike.
- **Grading:** hidden pytest suites run where the user's code runs (Pyodide on free, the container on paid). Tests are not security-critical, because a learner who cheats only cheats themselves.
- **Repo conventions** (Evan's standard): uv, pytest TDD, ruff, ty, prek with gitleaks from the first commit, PRD.md → TASKS.md, and AGENTS.md for agent work.

## 10. Feb 1, 2027 launch scope (MVP)

Must be live:
1. Public site, GitHub sign-in, and the free tier end to end: editor, file tree, simulated terminal, Pyodide, data explorer with samples.
2. In-browser git, including **push to the user's GitHub**.
3. AI pane with all three modes on **bring-your-own-key**.
4. **One complete track:** Python for SQL/SAS people, with grading and progress.
5. First steps of the Git track.
6. Paid tier built and working with **Stripe in test mode** (container, Helpr-provided AI with caps). It goes live during beta.
7. Public landing page explaining the project, with a link to the repo and the cost model.

Not in MVP: agent CLIs in containers, email sign-in, the Professional tools / PySpark / TypeScript tracks, team or classroom features.

## 11. Success measures

- **Portfolio:** a stranger can sign up and finish the first module in under 15 minutes with no help, and the repo reads as a well-run product (PRD, tasks, tests, CI, cost model).
- **Learning:** beta users finish at least one track. Progress statuses show `shaky` → `solid` conversions.
- **Business:** platform spend stays under $100/month, and paid revenue covers paid-user cost during beta.

## 12. Non-goals

- Not a general-purpose cloud IDE or notebook host.
- Not a profit-maximizing business.
- No proctored or certified grading.
- No hosting of non-public or employer data.

## 13. Risks

| Risk | Mitigation |
|---|---|
| Six-week timeline | Strict MVP (§10); paid tier ships in test mode. |
| Pyodide limits (package availability, memory, speed with large data) | Verified in S1: pandas, DuckDB and in-memory Polars work; Polars file I/O doesn't yet (go through DuckDB). Parquet samples ≤ ~2M rows on free; full data on paid. |
| Runaway AI or container cost | Per-user caps, idle auto-stop, global kill switch, $100 provider budget alerts. |
| Leaking someone's API key | Keys stay in the browser; the relay never stores or logs them. |
| Abuse of free compute | Free compute is the user's own browser; GitHub sign-in is required. |
| Provider terms change | All AI goes through adapters; terms are re-checked before beta and before shipping agent CLIs. |

## 14. Open questions

1. **Free AI allowance:** should free users get a small Helpr-provided Haiku allowance (≈ $0.10/user/month) or stay bring-your-own-key only? _Default: bring-your-own-key only at launch._
2. ~~**License**~~ Decided 2026-12-18: MIT for code, CC BY 4.0 for `content/`.
3. **Beta size:** Evan is asking around to see who's interested.
4. **Container host:** to be decided after the week-1 spike.
5. **Domain name and branding.**
