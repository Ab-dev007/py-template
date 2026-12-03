"""Speed measurement. README numbers come from here (results/*.csv), never typed by hand.

uv run python bench/run.py --out results/bench.csv   → results/bench.csv
"""

import argparse
import csv
import platform
import statistics
import time
from pathlib import Path

from project.core import add


def measure(fn, iters: int = 100_000, warmup: int = 1_000) -> dict:
    for _ in range(warmup):
        fn()
    samples = []
    for _ in range(iters):
        t0 = time.perf_counter_ns()
        fn()
        samples.append(time.perf_counter_ns() - t0)
    samples.sort()

    def q(p: float) -> int:
        return samples[min(len(samples) - 1, int(p * len(samples)))]

    return {"p50_ns": q(0.50), "p99_ns": q(0.99), "mean_ns": round(statistics.mean(samples), 1)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="results/bench.csv")
    args = ap.parse_args()
    rows = [{"name": "add", **measure(lambda: add(2, 3)), "machine": platform.platform()}]
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    with open(args.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(r)


if __name__ == "__main__":
    main()
