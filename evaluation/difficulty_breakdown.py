"""Single-call execution accuracy on corrected BIRD dev by BIRD's difficulty label, with schema
alone and with schema and KORD bundle, for each model and hint setting.

Paired differences use the exact McNemar test, Holm-adjusted over the three difficulty levels
within each model and hint setting. Reads the scores of the evaluation archive.

  KORD_WORK_DIR=<archive> .venv/bin/python -m evaluation.difficulty_breakdown [--latex]
"""
from __future__ import annotations

import json
import os
import sys
from math import comb
from pathlib import Path

WORK_DIR = Path(os.environ.get("KORD_WORK_DIR", Path(__file__).resolve().parents[1] / "work"))
MODELS = {"mistral-small-4": "Mistral", "haiku-5.5": "Haiku", "sonnet-5.5": "Sonnet", "opus-5.5": "Opus"}
LEVELS = ("simple", "moderate", "challenging")


def results(condition: str, model: str, hints: str) -> dict:
    prefix = "dev" if hints == "with" else "nohints-dev"
    path = WORK_DIR / "fixed-prompt-dev" / f"{prefix}-{condition}-{model}" / "scores.json"
    return json.loads(path.read_text())["results"]


def mcnemar(b: int, c: int) -> float:
    n, k = b + c, min(b, c)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n) if n else 1.0


def holm(ps: list[float]) -> list[float]:
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    out, running = [0.0] * len(ps), 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(ps) - rank) * ps[i]))
        out[i] = running
    return out


def rows() -> list[dict]:
    out = []
    for hints in ("without", "with"):
        for model, name in MODELS.items():
            s, k = results("schema", model, hints), results("bundle", model, hints)
            cells, ps = [], []
            for level in LEVELS:
                tasks = [t for t in s if s[t]["difficulty"] == level]
                ok_s = {t for t in tasks if s[t]["outcome"] == "correct"}
                ok_k = {t for t in tasks if k[t]["outcome"] == "correct"}
                ps.append(mcnemar(len(ok_k - ok_s), len(ok_s - ok_k)))
                cells.append({"n": len(tasks), "schema": 100 * len(ok_s) / len(tasks), "bundle": 100 * len(ok_k) / len(tasks)})
            for cell, p in zip(cells, holm(ps)):
                cell["pHolm"] = p
            out.append({"hints": hints, "model": name, "cells": cells})
    return out


def main() -> int:
    data = rows()
    if "--latex" in sys.argv:
        # schema accuracy and the change with the bundle in points; significant changes in bold
        for r in data:
            def delta(c: dict) -> str:
                d = f"{c['bundle'] - c['schema']:+.1f}".replace("-", "$-$")
                return f"\\textbf{{{d}}}$^{{*}}$" if c["pHolm"] < 0.05 else d
            cells = " & ".join(f"{c['schema']:.1f} & {delta(c)}" for c in r["cells"])
            print(f"{r['model']} & {cells}\\\\")
    else:
        print(json.dumps(data, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
