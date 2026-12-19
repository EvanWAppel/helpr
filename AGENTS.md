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

## Commands

```sh
# api/
cd api
uv sync
uv run pytest
uv run ruff check . && uv run ruff format --check .
uv run ty check
uv run uvicorn helpr_api.app:app --reload

# web/
cd web
npm ci
npm test            # vitest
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
