# AGENTS.md: guide for AI agents working in this repo

## What this is
(One line, filled in when the project starts.) Part of Abhi's HFT + AI plan; lives in `abhi-hq/projects/<track>/`.

## Commands
- Environment: **Pixi only** (`pixi add <pkg>`, `pixi add --pypi <pkg>`); never bare pip.
- `pixi run test` (CPU) · `pixi run test-gpu` (Kaggle) · `pixi run lint` · `pixi run fmt`
- `pixi run bench` → `results/bench.csv` · `pixi run eval` → `results/eval.csv`
- Needs API keys? List the NAMES in `.env.example`, then run `with-keys pixi run <task>`. `with-keys --check` to verify.

## Rules
- Abhi designs; you write code; explain every choice simply so he understands each line.
- Code lives in `src/project/`; notebooks only for exploring. Settings in `configs/`, not hard-coded.
- Every number in the README comes from `results/` (a measured run), never typed by hand.
- Big files (data, checkpoints, weights) never go in git.
- Never read `.env` files or print key values. A missing key → tell Abhi its name.

## Learned (one line per mistake not to repeat, with date)
-
