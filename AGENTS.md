# AGENTS.md: how to work in this repo

Helpr is a browser IDE for learning Python data analysis, git and AI-assisted coding on public data.
The spec is [PRD.md](PRD.md); the plan is [TASKS.md](TASKS.md).

**Prime directive:** if anything is unclear, stop and ask. Don't guess.

## Layout

| Path | What |
|---|---|
| `api/` | Python backend (FastAPI): auth, progress, billing, AI gateway, containers |
| `web/` | TypeScript + React frontend: editor, terminal, Pyodide, git, AI pane |
| `content/` | Learning modules (lessons, starter files, hidden tests). CC BY 4.0 |
| `datasets/` | Dataset manifests and `DATASET.md` files. Raw data is never committed |
| `docs/spikes/` | Spike verdicts (one markdown file per `S*` task) |
| `PRD.md` / `TASKS.md` | What we're building and why / the task plan with IDs |
| `DECISIONS.md` | Append-only log of decisions with a real trade-off |
| `BLOCKED.md` | Everything waiting on Evan, with steps to unblock it |

## Commands

```sh
# api/
cd api
uv sync
uv run pytest
uv run ruff check . && uv run ruff format --check .
uv run ty check
# env vars: see api/README.md
uv run uvicorn helpr_api.app:app --reload

# web/
cd web
npm ci
npx vitest run      # tests (same as npm test)
npx tsc -b          # typecheck
npx oxlint          # lint
npm run dev

# hooks (once per clone)
uv tool install prek && prek install
```

## Rules

- Python: use `uv`. Add libraries with `uv add LIB` / `uv add --dev LIB`. Never edit dependencies in `pyproject.toml` by hand.
- TDD: write the failing test first. Python tests use pytest with fixtures in `conftest.py`; web tests use vitest.
- Lint with ruff / oxlint, typecheck with ty / tsc. CI runs all of them, plus gitleaks.
- Use `logging` so failures can be debugged. Don't hide or wrap errors.
- Public repo from the first commit: no secrets, no employer names or data, no non-public datasets. Every dataset must be U.S. federal public domain or our own synthetic data (PRD §4.3).
- One task ID from TASKS.md per PR where possible. Check the task off in the same PR.
- Licenses: code is MIT (`LICENSE`); `content/` is CC BY 4.0 (`content/LICENSE`).

## Workflow (ROCRLL)

Requirements → Orchestrate → Check → Review → Loop → Ledger.

- **Requirements:** `PRD.md` is the spec and `TASKS.md` is the plan. Change them by asking Evan, not by guessing.
- **Orchestrate:** work linearly by default. Fan out to subagents only when a task group has 3 or more independent tasks, giving each one its own git worktree. Subagents write code; design and verdict calls go back to the orchestrator.
- **Check:** test first. Run the affected tests, lint and typecheck at each merge, and the full suite before merging to `main`. The agent never inspects raw data; Evan does.
- **Review:** every merge to `main` gets an independent adversarial review (a fresh-context subagent by default). Evan adjudicates high-severity findings; everything else is advisory.
- **Ledger:** any decision with a real trade-off gets a `DECISIONS.md` entry (chose X, rejected Y, why). The agent drafts the entry and Evan confirms it.
- **Blockers:** anything only Evan can do goes in `BLOCKED.md` as a `- [ ]` line with exact steps to unblock it. Keep the file even when it's empty.
- Never push to `main`; open a PR. Nothing is deployed, published or merged without Evan's approval.
