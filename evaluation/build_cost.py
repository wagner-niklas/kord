"""One-time build cost of the bundles of a publication: model requests and tokens per database.

Every database of a build run keeps the model answers its final build used (work/<run>/<db>/llm/,
answers taken from the cache included) with the token counts recorded when each answer was first
obtained. Their sum is what building that database from scratch costs, independent of the number of
questions later asked. The MySQL and PostgreSQL twins reuse the SQLite answers and are left out.

  .venv/bin/python -m evaluation.build_cost --tag 2026-11-23b"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from pipeline.config import WORK_DIR

SPLITS = {"bird-mini-dev": "BIRD Mini-Dev 2026", "bird-dev": "BIRD dev", "bird-train-subset": "BIRD train subset"}


def database_cost(db_dir: Path) -> dict[str, float]:
    prompt = completion = requests = seconds = 0.0
    for path in (db_dir / "llm").glob("*.json"):
        record = json.loads(path.read_text(encoding="utf-8"))
        response = record.get("response") or {}
        prompt += response.get("promptTokens", 0)
        completion += response.get("completionTokens", 0)
        seconds += response.get("seconds", 0) or 0
        requests += 1
    return {"requests": requests, "prompt": prompt, "completion": completion, "seconds": seconds}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--tag", required=True)
    args = parser.parse_args(argv)
    print("| Split | Database | Model requests | Prompt tokens | Completion tokens | Model time (min) |")
    print("|---|---|---:|---:|---:|---:|")
    for run, name in SPLITS.items():
        run_dir = WORK_DIR / f"{run}-{args.tag}"
        if not run_dir.is_dir():
            continue
        rows = {d.name: database_cost(d) for d in sorted(run_dir.iterdir()) if (d / "llm").is_dir()}
        for db, c in rows.items():
            print(f"| {name} | {db} | {c['requests']:.0f} | {c['prompt']:,.0f} | {c['completion']:,.0f} | {c['seconds'] / 60:.1f} |")
        n = len(rows)
        total = {k: sum(c[k] for c in rows.values()) for k in ("requests", "prompt", "completion", "seconds")}
        print(f"| **{name}** | **mean of {n}** | **{total['requests'] / n:.0f}** | **{total['prompt'] / n:,.0f}** | "
              f"**{total['completion'] / n:,.0f}** | **{total['seconds'] / n / 60:.1f}** |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
