"""BIRD's fixed prompt, with or without the KORD bundle, on BIRD dev (corrected annotations of 2025-11-06).

The same setup as on Mini-Dev (evaluation/fixed_prompt.py, whose prompt helpers and model client it
uses; scoring is evaluation/benchmark.py), one model call per question, no tools. BIRD publishes ready prompts only for Mini-Dev; for dev the prompt is
assembled from BIRD's own parts of the Mini-Dev release (baseline_inference/): prompt_template.txt,
the schema text of each database (schemas/sqlite.json; BIRD dev uses the same 11 databases) and the
question block "<evidence>\\n<question>" (the question alone when there is no evidence). `check`
shows that this assembly reproduces all 500 of BIRD's Mini-Dev SQLite prompts byte for byte, and
that each dev database has the tables, columns and types of its schema text. One adaptation:
BIRD's 2026 text for toxicology lists an empty table `element` that the dev database does not have;
its CREATE TABLE is left out. The example values in the schema texts come from BIRD's Mini-Dev
snapshots.

`--hints without` leaves out BIRD's hint ("evidence"): the question block is the question alone,
as BIRD writes it for a question without evidence, and as on Mini-Dev (evaluation/fixed_prompt.py).

The descriptions condition inserts BIRD's description files of the dev database as on Mini-Dev.
The bundle-only condition puts the same text in place of BIRD's schema section, as on Mini-Dev.
The bundle is inserted exactly as on Mini-Dev: "Database Documentation:" followed by index.md and
the text of every page (YAML-LD header removed), between BIRD's schema paragraph and the question.
With Anthropic's endpoint everything before the question is a cached prefix; any other
OpenAI-compatible endpoint gets the same prompt without caching. Scoring is BIRD's
strict EX on the dev SQLite file (set equality, 30 s for both queries together).

  .venv/bin/python -m evaluation.fixed_prompt_dev check
  .venv/bin/python -m evaluation.fixed_prompt_dev run --condition bundle --run-id dev-bundle-haiku-5.5
  .venv/bin/python -m evaluation.fixed_prompt_dev score --run-id dev-bundle-haiku-5.5

Model, endpoint, key and temperature: OPENAI_*_EVAL in .env.local."""
from __future__ import annotations

import argparse
import json
import os
import re
import sqlite3
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

from evaluation.benchmark import compare, pages
from evaluation.fixed_prompt import (FRONTMATTER, MAX_OUTPUT_TOKENS, Model, description_text, extract_sql, insert,
                                     insertion)
from pipeline.config import BUNDLE_DIR, ROOT, WORK_DIR, ConfigError, load_env_file

BASELINE = ROOT / "external" / "data" / "bird-mini-dev" / "baseline_inference"
WORK = WORK_DIR / "fixed-prompt-dev"
DEV_ONLY_MISSING = {"toxicology": ["element"]}   # tables of BIRD's 2026 schema text absent in dev


def env() -> dict[str, str]:
    values = load_env_file(ROOT / ".env.local")
    values.update({k: v for k, v in os.environ.items() if k.startswith(("OPENAI_", "SSQ_"))})
    return values


def dev_paths(e: dict[str, str]) -> tuple[Path, Path]:
    """The database directory and question file of BIRD dev."""
    resolve = lambda p: Path(p) if Path(p).is_absolute() else ROOT / p   # noqa: E731
    db_dir, annotations = e.get("SSQ_BIRD_DEV_DB_DIR", ""), e.get("SSQ_BIRD_DEV_ANNOTATIONS", "")
    if not (db_dir and annotations):
        raise ConfigError("needs SSQ_BIRD_DEV_DB_DIR and SSQ_BIRD_DEV_ANNOTATIONS in .env.local; run init.sh")
    return resolve(db_dir), resolve(annotations)


def schema_texts() -> dict[str, str]:
    """BIRD's schema text per database, with the tables the dev databases lack left out."""
    texts = json.loads((BASELINE / "schemas" / "sqlite.json").read_text(encoding="utf-8"))
    for database, tables in DEV_ONLY_MISSING.items():
        for table in tables:
            block = re.compile(rf"CREATE TABLE `{re.escape(table)}` \(.*?\n\);\n*", re.S)
            if len(block.findall(texts[database])) != 1:
                raise ConfigError(f"{database}: expected one CREATE TABLE `{table}` in BIRD's schema text")
            texts[database] = block.sub("", texts[database]).rstrip("\n") + ("\n" if texts[database].endswith("\n") else "")
    return texts


def render(template: str, schema: str, question: str, evidence: str) -> str:
    block = f"{evidence}\n{question}" if evidence else question
    return template.replace("{engine}", "SQLite").replace("{schema}", schema).replace("{question_block}", block)


def bundle_text(database: str) -> str:
    """index.md and the text of every page, without the YAML-LD header (as on Mini-Dev)."""
    bundle = BUNDLE_DIR / "bird-dev" / database.replace("_", "-")
    if not (bundle / "index.md").is_file():
        raise ConfigError(f"no bundle for {database} under {bundle}")
    return "\n\n".join(f"=== {p.relative_to(bundle)} ===\n{FRONTMATTER.sub('', p.read_text(encoding='utf-8'), count=1).strip()}"
                       for p in pages(bundle))


def questions() -> list[dict[str, Any]]:
    _, annotations = dev_paths(env())
    rows = json.loads(annotations.read_text(encoding="utf-8"))
    return [{**r, "task": f"{r['db_id']}-{int(r['question_id']):05d}", "evidence": (r.get("evidence") or "").strip()}
            for r in rows]


def check(_: argparse.Namespace) -> int:
    """The assembly reproduces BIRD's Mini-Dev prompts, and the dev databases fit the schema texts."""
    template = (BASELINE / "prompt_template.txt").read_text(encoding="utf-8")
    original = json.loads((BASELINE / "schemas" / "sqlite.json").read_text(encoding="utf-8"))
    rows = [json.loads(line) for line in (BASELINE / "mini_dev_sqlite.jsonl").read_text(encoding="utf-8").splitlines() if line]
    same = sum(render(template, original[r["db_id"]], r["question"], (r.get("evidence") or "").strip()) == r["prompt"] for r in rows)
    print(f"BIRD's Mini-Dev SQLite prompts reproduced byte for byte: {same} of {len(rows)}")
    db_dir, _ = dev_paths(env())
    column = re.compile(r"^\s+`([^`]+)` ([A-Za-z]+)", re.M)
    failures = 0
    for database, text in schema_texts().items():
        want = {m.group(1): column.findall(m.group(2)) for m in re.finditer(r"CREATE TABLE `([^`]+)` \((.*?)\n\);", text, re.S)}
        conn = sqlite3.connect(f"file:{db_dir / database / (database + '.sqlite')}?mode=ro", uri=True)
        tables = [t for (t,) in conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name<>'sqlite_sequence'")]
        got = {t: [(r[1], (r[2] or "").upper()) for r in conn.execute(f'PRAGMA table_info("{t}")')] for t in tables}
        want = {t: [(c, ty.upper()) for c, ty in cols] for t, cols in want.items()}
        ok = want == got
        failures += not ok
        print(f"  {database:26s} {'tables, columns and types as in the schema text' if ok else 'DIFFERS'}")
    return 0 if same == len(rows) and not failures else 1


def run(args: argparse.Namespace) -> int:
    llm = Model(env())
    template = (BASELINE / "prompt_template.txt").read_text(encoding="utf-8")
    schemas = schema_texts()
    rows = questions()[: args.limit] if args.limit else questions()
    db_dir, _ = dev_paths(env())
    docs = {d: bundle_text(d) if args.condition in ("bundle", "bundle-only") else
            description_text(db_dir / d / "database_description") if args.condition == "descriptions" else ""
            for d in {r["db_id"] for r in rows}}
    run_dir = WORK / args.run_id
    answers = run_dir / "answers"
    answers.mkdir(parents=True, exist_ok=True)
    known = run_dir / "manifest.json"
    if known.is_file():
        previous = json.loads(known.read_text())
        if previous["condition"] != args.condition or previous.get("hints", "with") != args.hints:
            raise ConfigError(f"run {args.run_id} has another condition or hint setting; use another --run-id")
    (run_dir / "manifest.json").write_text(json.dumps({
        "runId": args.run_id, "split": "dev", "hints": args.hints, "benchmark": "bird-dev (2025-11-06)",
        "condition": args.condition, "model": llm.model, "sampling": llm.sampling, "api": llm.api,
        "maxOutputTokens": MAX_OUTPUT_TOKENS,
        "prompt": "BIRD's prompt_template.txt + schemas/sqlite.json (Mini-Dev release, commit 5b256b5); "
                  "toxicology without the 2026 table `element`", "insertion": insertion(args.condition)}, indent=1) + "\n")
    pending = [r for r in rows if not (answers / f"{r['task']}.json").is_file()]
    print(f"{args.run_id}: {len(rows)} questions, {len(rows) - len(pending)} answered, model {llm.model}")

    def ask(row: dict[str, Any]) -> tuple[str, bool]:
        evidence = row["evidence"] if args.hints == "with" else ""
        prompt = insert(render(template, schemas[row["db_id"]], row["question"], evidence), docs[row["db_id"]], args.condition)
        try:
            answer = llm.complete(prompt)
        except Exception as exc:   # noqa: BLE001 - reported; the question stays open for the next start
            return f"{row['task']}: {type(exc).__name__}: {str(exc)[:200]}", False
        record = {"task": row["task"], "database": row["db_id"], "sql": extract_sql(answer["reply"]), **answer}
        (answers / f"{row['task']}.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
        return row["task"], True

    by_db: dict[str, list[dict[str, Any]]] = {}
    for r in pending:
        by_db.setdefault(r["db_id"], []).append(r)
    failed = done = 0
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for group in by_db.values():
            for wave in (group[:1], group[1:]):   # the first question writes the cache prefix
                for future in as_completed([pool.submit(ask, r) for r in wave]):
                    message, ok = future.result()
                    failed += not ok
                    done += 1
                    if not ok:
                        print(message)
                    elif done % 100 == 0:
                        print(f"[{done}/{len(pending)}]")
    print(f"{len(pending) - failed} answered, {failed} failed")
    return 1 if failed else 0


def score(args: argparse.Namespace) -> int:
    run_dir = WORK / args.run_id
    db_dir, _ = dev_paths(env())
    rows = {r["task"]: r for r in questions()}

    def one(task: str) -> tuple[str, dict[str, Any]]:
        path = run_dir / "answers" / f"{task}.json"
        if not path.is_file():
            return task, {"outcome": "not-run"}
        a = json.loads(path.read_text(encoding="utf-8"))
        outcome = compare(db_dir / rows[task]["db_id"] / f"{rows[task]['db_id']}.sqlite", a["sql"], rows[task]["SQL"])[0] \
            if a["sql"] else "no-sql"
        return task, {"outcome": outcome, **{k: a.get(k, 0) for k in ("promptTokens", "completionTokens",
                                                                       "cacheWriteTokens", "cacheReadTokens")}}

    with ThreadPoolExecutor(max_workers=8) as pool:
        results = {t: {"difficulty": rows[t].get("difficulty"), **r} for t, r in pool.map(one, rows)}
    correct = sum(r["outcome"] == "correct" for r in results.values())
    outcomes: dict[str, int] = {}
    for r in results.values():
        outcomes[r["outcome"]] = outcomes.get(r["outcome"], 0) + 1
    manifest = json.loads((run_dir / "manifest.json").read_text())
    summary = {**manifest, "tasks": len(results), "correct": correct, "executionAccuracy": round(correct / len(results), 4),
               "outcomes": outcomes, **{k: sum(r.get(k, 0) for r in results.values())
                                        for k in ("promptTokens", "completionTokens", "cacheWriteTokens", "cacheReadTokens")},
               "results": results}
    (run_dir / "scores.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    print(f"{args.run_id}: {correct} of {len(results)} correct (EX {100 * correct / len(results):.2f} %); outcomes {outcomes}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m evaluation.fixed_prompt_dev", description=__doc__.split("\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("check")
    r = sub.add_parser("run")
    r.add_argument("--condition", required=True, choices=["schema", "descriptions", "bundle", "bundle-only"])
    r.add_argument("--run-id", required=True)
    r.add_argument("--hints", choices=["with", "without"], default="with",
                   help="without: leave out BIRD's hint (evidence)")
    r.add_argument("--workers", type=int, default=8)
    r.add_argument("--limit", type=int, help="first N questions (for a check)")
    s = sub.add_parser("score")
    s.add_argument("--run-id", required=True)
    args = parser.parse_args(argv)
    try:
        return {"check": check, "run": run, "score": score}[args.command](args)
    except ConfigError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
