"""Predictions for BIRD's hidden test split: BIRD's fixed prompt plus the KORD bundle of each database.

The same setup as the Mini-Dev and dev evaluation (evaluation/fixed_prompt.py): one model call per
question, no tools; BIRD's prompt template with the database's schema text and the question block
"<evidence>\\n<question>", and the bundle inserted between schema and question. BIRD publishes
schema texts only for the Mini-Dev databases, so for the test databases `schema_text` writes them
in BIRD's format from the SQLite file and its database_description/ files: CREATE TABLE with each
column's declared type, its description (column_description, else column_name) and up to two
example values (distinct, non-NULL, from the first five rows, whitespace collapsed, at most 80
characters), then the primary and foreign keys. `check` measures this against BIRD's published
Mini-Dev schema texts (1,157 of 1,194 lines identical, 1,176 apart from the example values).

  .venv/bin/python -m evaluation.bird_test check
  .venv/bin/python -m evaluation.bird_test predict --questions <test.json> --out predict_test.json

The bundles are those built for the test databases (bundles/bird-test/, scripts/bird_test.sh);
the model is OPENAI_*_EVAL. The prediction file is BIRD's format: question index -> "<SQL>\\t-----
bird -----\\t<db_id>"."""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import sqlite3
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

from evaluation.benchmark import pages
from evaluation.fixed_prompt import FRONTMATTER, MAX_OUTPUT_TOKENS, Model, extract_sql, with_documentation
from evaluation.fixed_prompt_dev import env
from pipeline.config import BUNDLE_DIR, ROOT, WORK_DIR, ConfigError
from pipeline.sources import _decode, slug

BASELINE = ROOT / "external" / "data" / "bird-mini-dev" / "baseline_inference"
WORK = WORK_DIR / "bird-test"
EXAMPLE_ROWS = 5


def descriptions(directory: Path) -> dict[str, dict[str, str]]:
    """table -> column -> description, from BIRD's database_description/*.csv."""
    out: dict[str, dict[str, str]] = {}
    for path in directory.glob("*.csv"):
        for row in csv.DictReader(io.StringIO(_decode(path.read_bytes()))):
            text = (row.get("column_description") or "").strip() or (row.get("column_name") or "").strip()
            out.setdefault(path.stem.lower(), {})[(row.get("original_column_name") or "").strip().lower()] = " ".join(text.split())
    return out


def _example(value: Any) -> str:
    return repr(" ".join(value.split())[:80] if isinstance(value, str) else value)


def schema_text(database: Path, description_dir: Path) -> str:
    """The database's schema in the format of BIRD's fixed-prompt schema texts."""
    conn = sqlite3.connect(f"file:{database}?mode=ro", uri=True)
    try:
        desc = descriptions(description_dir)
        tables = [t for (t,) in conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")]
        keys_of = {t: [r[1] for r in conn.execute(f'PRAGMA table_info("{t}")') if r[5]] for t in tables}
        blocks = []
        for table in tables:
            lines = []
            for _, name, typ, _, _, _ in conn.execute(f'PRAGMA table_info("{table}")').fetchall():
                values: list[Any] = []
                for (v,) in conn.execute(f'SELECT "{name}" FROM "{table}" LIMIT {EXAMPLE_ROWS}'):
                    if v is not None and v not in values and len(values) < 2:
                        values.append(v)
                d = desc.get(table.lower(), {}).get(name.lower(), "")
                lines.append(f"    `{name}` {typ.upper()}, -- " + (f"{d}; " if d else "")
                             + "example: [" + ", ".join(_example(v) for v in values) + "]")
            keys = ["    PRIMARY KEY (" + ", ".join(f"`{k}`" for k in keys_of[table]) + ")"] if keys_of[table] else []
            foreign: dict[int, list[Any]] = {}
            for r in conn.execute(f'PRAGMA foreign_key_list("{table}")'):
                foreign.setdefault(r[0], [r[2], [], []])
                foreign[r[0]][1].append(r[3])
                foreign[r[0]][2].append(r[4])
            for _, (target, source, refs) in sorted(foreign.items()):
                if any(x is None for x in refs):   # a reference to the target's primary key
                    refs = keys_of.get(target) or next((keys_of[t] for t in tables if t.lower() == target.lower()), [])
                line = ("    FOREIGN KEY (" + ", ".join(f"`{x}`" for x in source) + f") REFERENCES `{target}` ("
                        + ", ".join(f"`{x}`" for x in refs) + ")")
                if line not in keys:
                    keys.append(line)
            tail = [k + ("," if i < len(keys) - 1 else "") for i, k in enumerate(keys)]
            blocks.append(f"CREATE TABLE `{table}` (\n" + "\n".join(lines + tail) + "\n);")
        return "\n\n".join(blocks) + "\n"
    finally:
        conn.close()


def render(template: str, schema: str, question: str, evidence: str) -> str:
    block = f"{evidence}\n{question}" if evidence else question
    return template.replace("{engine}", "SQLite").replace("{schema}", schema).replace("{question_block}", block)


def bundle_text(database: str, bundles: Path) -> str:
    bundle = bundles / slug(database)
    if not (bundle / "index.md").is_file():
        raise ConfigError(f"no bundle for {database} under {bundle}; build the test bundles first (scripts/bird_test.sh)")
    return "\n\n".join(f"=== {p.relative_to(bundle)} ===\n{FRONTMATTER.sub('', p.read_text(encoding='utf-8'), count=1).strip()}"
                       for p in pages(bundle))


def check(_: argparse.Namespace) -> int:
    """How close schema_text comes to BIRD's published Mini-Dev schema texts."""
    texts = json.loads((BASELINE / "schemas" / "sqlite.json").read_text(encoding="utf-8"))
    db_root = BASELINE.parent / "sqlite"
    strip = lambda line: re.sub(r"example: \[.*\]$", "example: […]", line)   # noqa: E731
    total = same = shape = 0
    for database, text in texts.items():
        ours = schema_text(db_root / database / f"{database}.sqlite", db_root / database / "database_description")
        a, b = text.splitlines(), ours.splitlines()
        total += len(a)
        same += sum(x == y for x, y in zip(a, b))
        shape += sum(strip(x) == strip(y) for x, y in zip(a, b))
    print(f"BIRD's Mini-Dev schema texts: {same} of {total} lines reproduced byte for byte, "
          f"{shape} apart from the example values")
    return 0


def write_json(path: Path, value: Any) -> None:
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    temporary.replace(path)


def predict(args: argparse.Namespace) -> int:
    e = env()
    llm = Model(e)
    db_dir = Path(args.db_dir or e.get("SSQ_BIRD_TEST_DB_DIR", ""))
    if not db_dir.is_dir():
        raise ConfigError("needs the test databases: --db-dir or SSQ_BIRD_TEST_DB_DIR")
    template = Path(args.template).read_text(encoding="utf-8")
    questions = json.loads(Path(args.questions).read_text(encoding="utf-8"))
    args.run_id = args.run_id or "test-" + llm.model.removeprefix("claude-").replace("-5-5", "-5.5")
    run_dir = WORK / args.run_id
    answers = run_dir / "answers"
    answers.mkdir(parents=True, exist_ok=True)
    databases = sorted({q["db_id"] for q in questions})
    schemas = {d: schema_text(db_dir / d / f"{d}.sqlite", db_dir / d / "database_description") for d in databases}
    docs = {d: bundle_text(d, Path(args.bundles)) for d in databases}
    signature = hashlib.sha256()
    for part in (template, json.dumps([(q["db_id"], q["question"], q.get("evidence") or "") for q in questions]),
                 *(json.dumps([d, schemas[d], docs[d]]) for d in databases)):
        signature.update(hashlib.sha256(part.encode()).digest())
    manifest = {"runId": args.run_id, "model": llm.model, "sampling": llm.sampling, "api": llm.api,
                "maxOutputTokens": MAX_OUTPUT_TOKENS, "inputSha256": signature.hexdigest()}
    manifest_path = run_dir / "manifest.json"
    if manifest_path.exists():
        if json.loads(manifest_path.read_text()) != manifest:
            raise ConfigError("Inputs or model changed since this run. Use a fresh run directory.")
    elif any(answers.glob("*.json")):
        raise ConfigError("Cached answers have no run manifest. Use a fresh run directory.")
    else:
        write_json(manifest_path, manifest)
    pending = [i for i in range(len(questions)) if not (answers / f"{i:05d}.json").is_file()]
    print(f"{args.run_id}: {len(questions)} questions on {len(databases)} databases, {len(questions) - len(pending)} answered, "
          f"model {llm.model}")

    def ask(i: int) -> tuple[int, str]:
        q = questions[i]
        prompt = with_documentation(render(template, schemas[q["db_id"]], q["question"], (q.get("evidence") or "").strip()),
                                    docs[q["db_id"]])
        try:
            answer = llm.complete(prompt)
        except Exception as exc:   # noqa: BLE001 - reported; the question stays open for the next start
            return i, f"{type(exc).__name__}: {str(exc)[:200]}"
        record = {"index": i, "database": q["db_id"], "sql": extract_sql(answer["reply"]), **answer}
        write_json(answers / f"{i:05d}.json", record)
        return i, ""

    by_db: dict[str, list[int]] = {}
    for i in pending:
        by_db.setdefault(questions[i]["db_id"], []).append(i)
    failed = 0
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for group in by_db.values():
            for wave in (group[:1], group[1:]):   # the first question writes the cache prefix
                for future in as_completed([pool.submit(ask, i) for i in wave]):
                    i, error = future.result()
                    if error:
                        failed += 1
                        print(f"question {i}: {error}")
    if failed:
        print(f"{failed} questions failed; run the same command again to answer them")
        return 1
    totals = dict.fromkeys(("promptTokens", "cacheWriteTokens", "cacheReadTokens", "completionTokens"), 0)
    empty = 0
    predictions = {}
    for i, q in enumerate(questions):
        record = json.loads((answers / f"{i:05d}.json").read_text(encoding="utf-8"))
        sql = " ".join(record["sql"].split("\n"))   # one line per prediction, as BIRD's own scripts write it
        empty += not sql.strip()
        for field in totals:
            totals[field] += record.get(field, 0)
        predictions[str(i)] = f"{sql}\t----- bird -----\t{q['db_id']}"
    write_json(Path(args.out), predictions)
    usage = {"questions": len(questions), "emptySql": empty, **totals}
    if llm.model == "claude-opus-5-5" and llm.native:
        from evaluation.results_table import request_cost
        usage["estimatedOpusUSD"] = round(request_cost("opus-5.5", totals["promptTokens"], totals["cacheWriteTokens"],
                                                      totals["cacheReadTokens"], totals["completionTokens"]), 4)
    write_json(run_dir / "usage.json", usage)
    print(f"wrote {args.out}: {len(predictions)} predictions, {empty} empty; usage: {usage}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m evaluation.bird_test", description=__doc__.split("\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("check")
    p = sub.add_parser("predict")
    p.add_argument("--questions", required=True, help="BIRD's test questions (test.json)")
    p.add_argument("--out", default="predict_test.json")
    p.add_argument("--db-dir", help="test databases (default SSQ_BIRD_TEST_DB_DIR)")
    p.add_argument("--bundles", default=str(BUNDLE_DIR / "bird-test"))
    p.add_argument("--template", default=str(BASELINE / "prompt_template.txt"))
    p.add_argument("--run-id", help="default: test-<model>")
    p.add_argument("--workers", type=int, default=8)
    args = parser.parse_args(argv)
    try:
        return check(args) if args.command == "check" else predict(args)
    except ConfigError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
