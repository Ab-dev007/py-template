"""Quality measurement (how GOOD, not how fast). Agents and models live or die on this.

Each case: an input + a check.
Run: uv run python evals/run.py --out results/eval.csv  → results/eval.csv + pass rate.
"""

import argparse
import csv
from pathlib import Path

from project.core import add

CASES = [
    {"name": "small", "input": (2, 3), "check": lambda out: out == 5},
    {"name": "negative", "input": (-4, 1), "check": lambda out: out == -3},
]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="results/eval.csv")
    args = ap.parse_args()
    rows = []
    for c in CASES:
        out = add(*c["input"])
        rows.append({"case": c["name"], "output": out, "passed": bool(c["check"](out))})
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    with open(args.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["case", "output", "passed"])
        w.writeheader()
        w.writerows(rows)
    passed = sum(r["passed"] for r in rows)
    print(f"pass rate: {passed}/{len(rows)}")


if __name__ == "__main__":
    main()
