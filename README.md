# project-name

> One line: what it is + the headline number (e.g. "GPT-2 inference engine, 3.1x faster with KV cache").

## What
One short paragraph: the problem and what this builds.

## Setup & run
```bash
pixi install
pixi run test        # CPU tests
pixi run bench       # speed  → results/bench.csv
pixi run eval        # quality → results/eval.csv
with-keys pixi run main   # if the project needs API keys (names in .env.example)
```
GPU parts run on Kaggle: `pixi run test-gpu`.

## Numbers
| Setup (model, hardware, batch) | Metric | Value |
|---|---|---|

How to reproduce: one command.

## Design
See [docs/design.md](docs/design.md).
