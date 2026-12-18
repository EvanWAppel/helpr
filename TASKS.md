# TASKS — Helpr

_The plan derived from [PRD.md](PRD.md). Small checkbox tasks with unique IDs, TDD per feature, minimal vertical slice first._
_Target: **Feb 1, 2027** MVP (PRD §10). Weeks are counted from Mon Dec 21, 2026._

Rules:
- Check a task off only when its tests pass and it's merged to `main`.
- Spikes (`S*`) produce a short written verdict in `docs/spikes/`, not production code.
- A task that grows past about a day gets split.
- Open questions from PRD §14 are tracked as `Q*` tasks; anything blocked by one says so.

---

## Week 1 (Dec 21–27): foundation + spikes

### F — Repo foundation
- [x] **F1** Monorepo layout: `web/` (TypeScript), `api/` (Python), `content/` (modules), `datasets/` (manifests + `DATASET.md`s), `docs/`.
- [x] **F2** `api/`: uv project, pytest, ruff, ty; one passing smoke test.
- [x] **F3** `web/`: Vite + React + TypeScript, vitest, oxlint/tsc; one passing smoke test.
- [x] **F4** prek hooks: ruff, ty, gitleaks, oxlint/tsc. Gitleaks must run before any further commits.
- [x] **F5** GitHub Actions CI: lint, typecheck and tests for both apps on every PR.
- [x] **F6** `AGENTS.md` (prime directive, conventions, how to run everything) and `CLAUDE.md` → `@AGENTS.md`.
- [x] **F7** LICENSE files: MIT for code, CC BY 4.0 for `content/` (**Q2**).

### S — Spikes (each ends in a verdict doc)
- [x] **S1** Pyodide: are pandas, Polars and DuckDB available? Measure load time, plus memory and speed on 10 / 50 / 100 MB samples. Verdict: which libraries the free tier teaches, and the sample-size ceiling.
- [x] **S2** Browser git (research verdict; hands-on push test moves to G2): isomorphic-git on the browser file system (OPFS or IndexedDB). Clone, commit and push to a test repo with a GitHub OAuth token through a CORS proxy. Verdict: proxy choice and token scopes.
- [ ] **S3** Containers: Fly.io Machines vs Fly Sprites vs E2B. Measure cold start, idle auto-stop, volume persistence, a WebSocket terminal, and real cost for 30 hours/month. Verdict: host for the paid tier (**Q4**). _Provisional verdict written (Fly Machines); hands-on test needs a Fly account._
- [x] **S4** Bring-your-own-key from the browser: can each provider (Anthropic, OpenAI, Google) be called directly from a browser, given their CORS rules? Verdict: where the stateless relay is needed.
- [x] **S5** Hosting for `web/` + `api/` + Postgres within about $10–15/month fixed. Verdict: provider choice, plus budget alerts at $50 and $100.

## Week 2 (Dec 28–Jan 3): vertical slice

### V — Thinnest end-to-end path
- [ ] **V1** Deployed skeleton: `web` and `api` live on the chosen host, with a health check visible from the landing page.
- [ ] **V2** GitHub OAuth sign-in → user row in Postgres → session.
- [ ] **V3** Workspace page: Monaco editor with one file, a "Run" button, Pyodide in a Web Worker, and output in a pane.
- [ ] **V4** One graded step end to end: the lesson renders, the starter file loads, the hidden pytest runs in Pyodide, and the step status is saved to the API.
- [ ] **V5** Slice demo recorded (GIF in README).

## Weeks 3–4 (Jan 4–17): free tier

### W — Workspace and file system
- [ ] **W1** Persistent browser file system (from **S2**'s choice), with a file tree for create, rename, delete and move.
- [ ] **W2** Multiple open tabs, unsaved-change markers, autosave.
- [ ] **W3** Export the workspace as a zip; reset a module's workspace.

### T — Simulated terminal (free)
- [ ] **T1** xterm.js pane wired to a command parser on the browser file system.
- [ ] **T2** Built-in commands: `ls`, `cd`, `pwd`, `cat`, `mkdir`, `rm`, `mv`, `cp`, `echo`, `head`, `tail`, `clear`, `help`.
- [ ] **T3** `python file.py` and `python` REPL through Pyodide; `pytest` through Pyodide.
- [ ] **T4** Clear "not available on free" messages for real-shell commands (e.g. `pip`, `uv`, `ssh`), with a pointer to paid.

### G — Git (free)
- [ ] **G1** `git init/status/add/commit/log/diff/branch/checkout/merge` through isomorphic-git in the terminal.
- [ ] **G2** Connect GitHub (scope upgrade on first push), `git remote add`, `git push`, `git pull`, `git clone` of public repos.
- [ ] **G3** Friendly errors for the classic mistakes (detached HEAD, merge conflict, rejected push), linked to Git-track lessons.

### D — Datasets
- [ ] **D1** Dataset manifest format: source URL, agency, license line, retrieval date, SHA-256, and sample recipe. One `DATASET.md` per dataset.
- [ ] **D2** Fetch + sample pipeline (Python CLI, offline tests with fixtures) for BTS on-time, CMS Part D, FARS, GHCN-Daily (U.S. stations only), ACS, SSA baby names.
- [ ] **D3** Samples published to object storage behind a CDN, mounted read-only into the browser file system at `/data`.
- [ ] **D4** Data explorer pane: list of datasets, schema, 50-row preview, row count, and a "load in Python" snippet.
- [ ] **D5** USAspending (stretch for Feb 1).

### C — Content: "Python for SQL/SAS people" track
- [ ] **C1** Module file format: `module.yaml` (steps, hints, default AI mode), `lesson.md`, `starter.py` with a stub sentinel, `test_*.py`. A schema validator runs in CI.
- [ ] **C2** Progress engine with statuses `unseen` / `failing` / `shaky` / `solid`, "next step" ordering and cold redo (ported from `tutor`). Tests come first.
- [ ] **C3** Port and rewrite `learn/sql` + `learn/big_data` (Polars/DuckDB tiers) exercises onto the new datasets. No Olist and no taxi.
- [ ] **C4** Track outline and steps. Each step pairs the SQL/SAS idiom with the Python one: SELECT/WHERE → filter, GROUP BY → group_by/agg, JOIN → join/merge, window functions, dates, missing data, DATA step → pipelines, PROC SQL → DuckDB from Python.
- [ ] **C5** Capstone: a small analysis across BTS + GHCN ("do storms delay flights?") that ends with a git push of the user's own repo.
- [ ] **C6** Git track outline plus its first 3 steps.

## Week 5 (Jan 18–24): AI pane

### A — AI
- [ ] **A1** Provider adapter interface (Python and TS sides): streaming chat, tool calls, usage reporting. Fake adapter for tests.
- [ ] **A2** Bring-your-own-key adapters for Anthropic, OpenAI and Google. Keys stay in browser storage, and calls go direct or through the stateless relay (per **S4**). The relay never logs or stores keys, and a test asserts that.
- [ ] **A3** Context assembly: open file, current module step, last terminal output, dataset schema. Measured token budget per message.
- [ ] **A4** **Tutor** mode: port the `tutor` AGENTS.md persona. Hints follow the module's ladder, the answer is revealed only on a second ask, and revealing marks the step `shaky`.
- [ ] **A5** **Advisor** mode: answers and explains, with no file writes.
- [ ] **A6** **Agent** mode: tool calls to read and write files and run terminal commands, each one shown as a diff or command and approved by the user.
- [ ] **A7** Developer-only adapter using the Claude Agent SDK on Evan's subscription, behind a build flag that is **off in production** (a CI test asserts that).

## Week 6 (Jan 25–31): paid tier (test mode) + launch

### B — Billing and limits
- [ ] **B1** Stripe Checkout + customer portal in **test mode**, plus a webhook that sets the user's plan.
- [ ] **B2** Helpr-provided AI: metering per user per month, a $5 cap, Haiku 5.5 for Tutor/Advisor and Sonnet 5.5 for Agent, and a global kill switch.
- [ ] **B3** Admin cost dashboard: spend by day for AI, containers and hosting against the $100/month guardrail.

### P — Paid containers (from **S3**'s choice)
- [ ] **P1** Per-user container image: Python, uv, git, the full datasets mounted read-only.
- [ ] **P2** Create, start and auto-stop on idle, with a persistent volume per user.
- [ ] **P3** Real terminal over WebSocket in the same pane, with a "Free/Paid" runtime switch in the workspace.
- [ ] **P4** File tree and editor backed by the container when the paid runtime is on.

### L — Launch
- [ ] **L1** Landing page: what Helpr is, who it's for, a link to the public repo, and the cost model (PRD §8) in plain numbers.
- [ ] **L2** Onboarding: a first-run tour, choosing an AI and pasting a key, and starting the first module.
- [ ] **L3** Usability test: a stranger signs up and finishes module 1 in under 15 minutes (PRD §11). Fix what blocks them.
- [ ] **L4** Privacy note + terms (what is stored, where keys live).
- [ ] **L5** Tag `v0.1.0`; announce to the beta group (**Q3**).

## After Feb 1 (not scheduled)
- [ ] **N1** Switch Stripe to live mode for beta ($10/month).
- [ ] **N2** Agent CLIs in paid containers: unmodified Claude Code and Codex, signed in with the user's own account. Accept the Anthropic Commercial Terms first (PRD §7.3).
- [ ] **N3** Professional tools track (from the `professional-python` talks).
- [ ] **N4** Full Git track.
- [ ] **N5** PySpark track (paid only), then TypeScript.
- [ ] **N6** Email sign-in.

## Open questions (PRD §14)
- [ ] **Q1** Free tier: a small Helpr-provided Haiku allowance, or bring-your-own-key only? (Default: bring-your-own-key only.)
- [x] **Q2** License for code and lessons. (Suggest MIT for code, CC BY 4.0 for content.)
- [ ] **Q3** Beta group size and who's in it.
- [ ] **Q4** Container host. Resolved by **S3**.
- [ ] **Q5** Domain name and branding.
