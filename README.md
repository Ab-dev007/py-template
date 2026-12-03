# project-name

> One line: what it is + the headline number (e.g. "GPT-2 inference engine, 3.1x faster with KV cache").

## What
One short paragraph: the problem and what this builds.

## Setup & run
```bash
uv sync             # makes .venv/ with Python 3.12 + everything in uv.lock
uv run pytest        # CPU tests
uv run python bench/run.py --out results/bench.csv       # speed  → results/bench.csv
uv run python evals/run.py --out results/eval.csv        # quality → results/eval.csv
with-keys uv run python -m project.main   # if the project needs API keys (names in .env.example)
```
GPU parts run on Kaggle: `uv run pytest -m gpu`.

## Numbers
| Setup (model, hardware, batch) | Metric | Value |
|---|---|---|

How to reproduce: one command.

## Design
See [docs/design.md](docs/design.md).
