"""The results tables of the README: every run with BIRD's fixed prompt, read from its scores.

The Mode column says single call (one model call) or inspect mode (inspect_mode/analyst.py: the query is run
and the model submits or corrects it); the inspect-mode rows follow all single-call rows, in the same order.

Rows are ordered by model (Mistral Small 4 first, followed by the Claude models by size)
and, within a model and hint setting, by context: schema, schema with BIRD's description
files, KORD bundle only, and schema with the KORD bundle. Raw-description runs exist for
Haiku and Mistral, and bundle-only runs for Haiku, Sonnet and Mistral. BIRD's own reported
figures appear in italics for the Claude models. Columns are
the three Mini-Dev 2026 dialects (evaluation/fixed_prompt.py), their mean and BIRD dev with the
corrected annotations of 2025-11-06 (evaluation/fixed_prompt_dev.py). The Hints column says
whether the prompts carry BIRD's hint ("evidence") or not (`--hints without` of both runners);
within a model, the rows with hints come first. EX comes from each run's scores.json, prompt
tokens from its recorded usage (each model counts with its own tokenizer). The significance table compares two runs of the same model, split
and hint setting question by question (exact two-sided McNemar test): the KORD bundle against the
schema only and, where they exist, BIRD's description files against the schema only and the KORD
bundle against BIRD's description files, and the bundle in place of the schema against the schema only and against the bundle with the schema. The Holm column corrects for testing the same comparison
of one model and hint setting on four splits (Holm-Bonferroni within each model, hint setting and
comparison).

  .venv/bin/python -m evaluation.results_table > work/results-table.md"""
from __future__ import annotations

import json
import sys
from math import comb
from pathlib import Path
from typing import Any

from pipeline.config import WORK_DIR

DIALECTS = ("sqlite", "mysql", "postgresql")
MODELS = {"mistral-small-4": "Mistral Small 4", "haiku-5.5": "Claude Haiku 5.5",
          "sonnet-5.5": "Claude Sonnet 5.5", "opus-5.5": "Claude Opus 5.5"}
# USD per million tokens: input, cache write (5 min), cache read, output; Haiku above 100k prompt tokens.
# Mistral Small 4 runs on a self-hosted server and has no price.
PRICES = {"haiku-5.5": (0.10, 0.125, 0.01, 0.50), "sonnet-5.5": (2.0, 2.5, 0.10, 10.0), "opus-5.5": (4.0, 5.0, 0.20, 20.0)}
HAIKU_LONG = (0.50, 0.625, 0.05, 2.50)
CONTEXT = {"schema": "Schema, reproduced", "descriptions": "Schema + BIRD's description files",
             "bundle-only": "KORD bundle only", "bundle": "Schema + KORD bundle"}
COMPARISONS = (("bundle", "schema", "KORD bundle vs schema"),
               ("descriptions", "schema", "BIRD's descriptions vs schema"),
               ("bundle", "descriptions", "KORD bundle vs BIRD's descriptions"),
               ("bundle-only", "schema", "KORD bundle only vs schema"),
               ("bundle-only", "bundle", "KORD bundle only vs schema + KORD bundle"))
# EX reported by BIRD for its fixed prompt (schema only): the "Baseline results" table of the
# Mini-Dev dataset card, huggingface.co/datasets/birdsql/bird_mini_dev at commit 5b256b5 (2026-10-27)
REPORTED = {"haiku-5.5": (59.60, 55.20, 58.60), "sonnet-5.5": (86.60, 80.40, 85.60), "opus-5.5": (90.00, 84.40, 87.00)}


SPLITS = DIALECTS + ("dev",)


HINTS = ("with", "without")


def run_path(condition: str, split: str, model: str, hints: str = "with") -> Path:
    if hints == "without":
        if split == "dev":
            return WORK_DIR / "fixed-prompt-dev" / f"nohints-dev-{condition}-{model}" / "scores.json"
        # Mini-Dev no-hint runs of evaluation/fixed_prompt.py; the first Haiku and Sonnet ones sit under fixed-prompt-dev
        name = f"nohints-minidev-{split}-{condition}-{model}"
        found = [WORK_DIR / d / name / "scores.json" for d in ("fixed-prompt", "fixed-prompt-dev")]
        return next((p for p in found if p.is_file()), found[0])
    if split == "dev":
        return WORK_DIR / "fixed-prompt-dev" / f"dev-{condition}-{model}" / "scores.json"
    middle = "" if split == "sqlite" else f"-{split}"
    return WORK_DIR / "fixed-prompt" / f"fixed-{condition}{middle}-{model}" / "scores.json"


def request_cost(model: str, prompt: int, write: int, read: int, output: int) -> float:
    if model not in PRICES:
        return 0.0
    price = HAIKU_LONG if model == "haiku-5.5" and prompt > 100_000 else PRICES[model]
    return ((prompt - write - read) * price[0] + write * price[1] + read * price[2] + output * price[3]) / 1e6


def stats(path: Path, model: str) -> dict[str, Any]:
    s = json.loads(path.read_text(encoding="utf-8"))
    # Older Mini-Dev scores omitted usage on no-SQL answers. Prefer the retained
    # response when available, and support score-only deposits through the fallback.
    usage = []
    for task, result in s["results"].items():
        answer = path.parent / "answers" / f"{task}.json"
        record = json.loads(answer.read_text(encoding="utf-8")) if answer.is_file() else result
        usage.append(record)
    cost = sum(request_cost(model, r.get("promptTokens", 0), r.get("cacheWriteTokens", 0), r.get("cacheReadTokens", 0),
                            r.get("completionTokens", 0)) for r in usage)
    repeat_log = path.parent / "technical-repeats.json"
    repeats = json.loads(repeat_log.read_text(encoding="utf-8")) if repeat_log.is_file() else []
    return {"ex": 100 * s["correct"] / s["tasks"],
            "prompt": sum(r.get("promptTokens", 0) for r in usage) / s["tasks"], "cost": cost,
            "output": sum(r.get("completionTokens", 0) for r in usage) / s["tasks"],
            "formattingExtraCalls": len(repeats), "calls": 1 + len(repeats) / s["tasks"],
            "outcome": {t: r["outcome"] for t, r in s["results"].items()}}


def mcnemar(a: dict[str, str], b: dict[str, str]) -> tuple[int, int, float]:
    only_a = sum(a[t] == "correct" and b[t] != "correct" for t in a)
    only_b = sum(b[t] == "correct" and a[t] != "correct" for t in a)
    n, k = only_a + only_b, min(only_a, only_b)
    return only_a, only_b, min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n) if n else 1.0


def holm(pvalues: list[float]) -> list[float]:
    """Holm-Bonferroni adjusted p-values, in the order given."""
    order = sorted(range(len(pvalues)), key=lambda i: pvalues[i])
    adjusted, running = [0.0] * len(pvalues), 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(pvalues) - rank) * pvalues[i]))
        adjusted[i] = running
    return adjusted


def row(mode: str, context: str, model: str, hints: str, found: dict[str, dict[str, Any]]) -> str:
    """Calls and prompt tokens per question are Mini-Dev means; prompt tokens add up all calls of a question."""
    ex = [found[d]["ex"] if d in found else None for d in DIALECTS]
    mean = sum(ex) / 3 if all(v is not None for v in ex) else None
    minidev = [v for d, v in found.items() if d != "dev"]
    prompt = sum(v["prompt"] for v in minidev) / len(minidev) if minidev else None
    calls = sum(v["calls"] for v in minidev) / len(minidev) if minidev else None
    dev = found["dev"]["ex"] if "dev" in found else None
    cells = [mode, context, model, hints] + ["–" if v is None else f"{v:.1f}" for v in ex] + \
            ["–" if mean is None else f"**{mean:.2f}**", "n/a" if dev is None else f"{dev:.1f}",
             "–" if calls is None else f"{calls:.2f}", "–" if prompt is None else f"{prompt:,.0f}"]
    return "| " + " | ".join(cells) + " |"


def reported(name: str, ex: tuple[float, float, float]) -> str:
    cells = ["Single call", "Schema, reported by BIRD", name, "with"] + [f"{v:.1f}" for v in ex] + \
            [f"{sum(ex) / 3:.2f}", "–", "–", "–"]
    return "| " + " | ".join(f"*{c}*" for c in cells) + " |"


def main() -> int:
    out = ["| Mode | Context | Model | Hints | Mini-Dev SQLite | MySQL | PostgreSQL | Mini-Dev mean | BIRD dev "
           "| Calls / question | Prompt tokens / question |",
           "|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    runs: dict[tuple[str, str, str], dict[str, dict[str, Any]]] = {}
    inspected: dict[tuple[str, str], dict[str, dict[str, Any]]] = {}
    inspect_rows: list[str] = []
    for model in MODELS:
        if model in REPORTED:
            out.append(reported(MODELS[model], REPORTED[model]))
        for hints in HINTS:
            for condition, label in CONTEXT.items():
                found = {d: stats(p, model) for d in SPLITS if (p := run_path(condition, d, model, hints)).is_file()}
                if found:
                    runs[(condition, model, hints)] = found
                    out.append(row("Single call", label, MODELS[model], hints, found))
                if hints == "with" and model in INSPECTED:
                    rows = {d: x for d in DIALECTS if (p := inspection_path(condition, d, model)).is_file()
                            and (x := inspection_stats(p)) is not None}
                    if len(rows) == len(DIALECTS):
                        inspected[(condition, model)] = rows
                        inspect_rows.append(row("Inspect mode", label.replace(", reproduced", ""), MODELS[model], hints, rows))
    out += inspect_rows
    out += ["", "| Model | Hints | Comparison (first vs second) | Split | Δ EX (points) | Only the first right "
                "| Only the second right | p (McNemar) | p (Holm) |",
            "|---|---|---|---|---:|---:|---:|---:|---:|"]
    names = {"sqlite": "Mini-Dev SQLite", "mysql": "Mini-Dev MySQL", "postgresql": "Mini-Dev PostgreSQL", "dev": "BIRD dev"}
    for model in MODELS:
        for hints in HINTS:
            for first, second, label in COMPARISONS:
                a, b = runs.get((first, model, hints), {}), runs.get((second, model, hints), {})
                tests = [(d, *mcnemar(a[d]["outcome"], b[d]["outcome"])) for d in SPLITS if d in a and d in b]
                for (d, x, y, p), adjusted in zip(tests, holm([t[3] for t in tests])):
                    out.append(f"| {MODELS[model]} | {hints} | {label} | {names[d]} | {a[d]['ex'] - b[d]['ex']:+.1f} | {x} "
                               f"| {y} | {p:.2g} | {adjusted:.2g} |")
    out += ["", "| Model | Schema input | S+K input | S+K output | Extra formatting calls |",
            "|---|---:|---:|---:|---:|"]
    for model in MODELS:
        schema = runs.get(("schema", model, "with"), {})
        bundle = runs.get(("bundle", model, "with"), {})
        if all(d in schema and d in bundle for d in DIALECTS):
            schema_input = sum(schema[d]["prompt"] for d in DIALECTS) / 3
            bundle_input = sum(bundle[d]["prompt"] for d in DIALECTS) / 3
            bundle_output = sum(bundle[d]["output"] for d in DIALECTS) / 3
            extra = sum(bundle[d]["formattingExtraCalls"] for d in DIALECTS)
            out.append(f"| {MODELS[model]} | {schema_input:,.0f} | {bundle_input:,.0f} | {bundle_output:,.0f} | {extra} |")
    out += inspection_tests(runs, inspected)
    print("\n".join(out))
    return 0


# --- inspect mode ----------------------------------------------------------------------
# Inspect mode (inspect_mode/analyst.py): BIRD's prompt is the first turn; each query is executed and the
# model sees its result, then repeats the query to submit it or writes a correction (at most three queries).
# Runs exist for Mistral Small 4 and the Claude models on Mini-Dev with hints; their scores hold the first and the final query.
INSPECTED = {"mistral-small-4": "mistral", "haiku-5.5": "haiku", "sonnet-5.5": "sonnet", "opus-5.5": "opus"}
DIALECT_NAMES = {"sqlite": "Mini-Dev SQLite", "mysql": "Mini-Dev MySQL", "postgresql": "Mini-Dev PostgreSQL"}


def inspection_path(condition: str, dialect: str, model: str) -> Path:
    return WORK_DIR / "inspect-mode" / f"minidev-{dialect}-{INSPECTED[model]}-bird-{condition}" / "scores.json"


def inspection_stats(path: Path) -> dict[str, Any] | None:
    """None for a run that is not finished: a question without a trajectory has no usage."""
    s = json.loads(path.read_text(encoding="utf-8"))
    r = s["results"]
    if not r or any("calls" not in v for v in r.values()):
        return None
    return {"ex": 100 * sum(v["final"] == "correct" for v in r.values()) / len(r),
            "calls": sum(v["calls"] for v in r.values()) / len(r), "cost": sum(v["costUSD"] for v in r.values()),
            "prompt": sum(v["promptTokens"] for v in r.values()) / len(r),
            "final": {t: v["final"] for t, v in r.items()}, "first": {t: v["first"] for t, v in r.items()}}


def inspection_tests(runs: dict[tuple[str, str, str], dict[str, dict[str, Any]]],
                     found: dict[tuple[str, str], dict[str, dict[str, Any]]]) -> list[str]:
    """The paired tests of inspect mode: against its own first query, the single call and, within it, bundle vs schema."""
    out: list[str] = []
    out += ["", "| Model | Context | Comparison (first vs second) | Split | Δ EX (points) | Only the first right "
                "| Only the second right | p (McNemar) | p (Holm) |",
            "|---|---|---|---|---:|---:|---:|---:|---:|"]
    for model in INSPECTED:
        for condition in ("schema", "bundle"):
            inspected = found.get((condition, model))
            if not inspected:
                continue
            single = runs.get((condition, model, "with"), {})
            pairs = [("Inspect mode vs its first query", {d: (inspected[d]["final"], inspected[d]["first"]) for d in DIALECTS})]
            if all(d in single for d in DIALECTS):
                pairs.append(("Inspect mode vs single call",
                              {d: (inspected[d]["final"], single[d]["outcome"]) for d in DIALECTS}))
            if condition == "bundle" and ("schema", model) in found:
                pairs.append(("Inspect mode: KORD bundle vs schema",
                              {d: (inspected[d]["final"], found[("schema", model)][d]["final"]) for d in DIALECTS}))
            for label, by_dialect in pairs:
                tests = [(d, *mcnemar(*by_dialect[d])) for d in DIALECTS]
                for (d, x, y, p), adjusted in zip(tests, holm([t[3] for t in tests])):
                    a, b = by_dialect[d]
                    delta = 100 * (sum(v == "correct" for v in a.values()) - sum(b[t] == "correct" for t in a)) / len(a)
                    context = "–" if label.startswith("Inspect mode:") else CONTEXT[condition].replace(", reproduced", "")
                    out.append(f"| {MODELS[model]} | {context} | {label} | {DIALECT_NAMES[d]} | {delta:+.1f} | {x} | {y} "
                               f"| {p:.2g} | {adjusted:.2g} |")
    return out


if __name__ == "__main__":
    sys.exit(main())
