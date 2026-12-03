# AGENTS.md: guide for AI agents working in this repo

## What this is
(One line, filled in when the project starts.) Part of Abhi's HFT + AI plan; lives in `abhi-hq/projects/<track>/`.

## Commands
- Environment: **uv only**. `uv sync` once; add a library with `uv add <pkg>`; never bare pip, never system Python.
  Check you're in THIS project's env: `uv run python -c "import sys; print(sys.executable)"` → must be inside `./.venv/`.
- Test: `uv run pytest` (CPU) · `uv run pytest -m gpu` (Kaggle)
- Lint: `uv run ruff check . && uv run ruff format --check .` · Format: `uv run ruff format . && uv run ruff check --fix .`
- Bench: `uv run python bench/run.py --out results/bench.csv` · Eval: `uv run python evals/run.py --out results/eval.csv`
- Run: `uv run python -m project.main`. Needs API keys? List the NAMES in `.env.example`, then `with-keys uv run python -m project.main` (`with-keys --check` to verify).

## Rules
- **Commits are Abhi's**: author Abhishek Kumar <abhiwork8020@gmail.com>. No `Co-Authored-By`, no "Generated with
  Claude Code", no AI mention in commits, PRs, code comments or docs.
- Abhi designs; you write code; explain every choice simply so he understands each line.
- Code lives in `src/project/`; notebooks only for exploring. Settings in `configs/`, not hard-coded.
- Every number in the README comes from `results/` (a measured run), never typed by hand.
- Big files (data, checkpoints, weights) never go in git.
- Never read `.env` files or print key values. A missing key → tell Abhi its name.

## Learned (one line per mistake not to repeat, with date)
-
