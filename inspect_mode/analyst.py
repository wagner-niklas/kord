"""Inspection mode: BIRD's prompt, then the query's result shown to the model, which submits or corrects it.

Turn 1 is BIRD's prompt exactly as in the one-call runs (evaluation/fixed_prompt.py; the bundle condition
inserts the same "Database Documentation:" block), so the first SQL is a one-call answer. It is executed,
read-only, and the model gets one message in the form of BIRD's prompt: "Query Result:" (columns, rows, or
the error), "Instructions:" (what to check, BIRD's two output instructions word for word, repeat or
correct) and BIRD's "Output Format:" word for word. Every reply is read as in turn 1, by its last ```sql
block:

  the same as an earlier query   that query is submitted (spacing, case and a final ";" do not matter)
  a new query                    it is executed and shown, as the next correction
  none, or a new query when no correction is left   the last query counts

At most CANDIDATES queries per question, the first included. The text of every turn is the same in both
conditions; only BIRD's prompt differs (schema, or schema + bundle).

A reply the deployment cut off (finish reason "stop", its code block left open or none at all;
evaluation/technical_repeats.py) is a technical failure, not an answer: the same call is repeated, at most
MAX_CALLS calls in all, and every cut-off attempt is kept in the trajectory ("technicalRepeats"). A reply
still cut off after that is used as it is.

Gold SQL never enters the run step: questions are reduced to task, database and prompt before the loop.
`score` compares the first and the submitted query with gold afterwards (BIRD's EX,
evaluation/benchmark.py) and counts wrong→right and right→wrong.

Sources: `train` (the 9 BIRD train databases of the frozen subset, a fixed-seed sample, schema text in
BIRD's format from evaluation/bird_test.py) for development; the Mini-Dev splits for the measurement.

  .venv/bin/python -m inspect_mode.analyst run --source train --condition bundle --limit 500 --run-id train-bundle
  .venv/bin/python -m inspect_mode.analyst run --source bird-mini-dev-sqlite --condition bundle --run-id minidev-sqlite-bundle
  .venv/bin/python -m inspect_mode.analyst score --run-id train-bundle

Model, endpoint and key are OPENAI_*_EVAL in .env.local, as for the one-call runs; `--endpoint bundle`
uses the builder's endpoint instead (OPENAI_*_BUNDLE, DeepSeek V4 Flash), with the builder's settings:
temperature 0 and its reasoning phase switched off; `--endpoint anthropic` uses Anthropic's Messages API with
prompt caching and the API's default sampling, as the Claude one-call runs did, with the key in
ANTHROPIC_API_KEY_EVAL (.env.local or the environment) and the model of `--model` (default
claude-haiku-5-5). Outputs go to
work/inspect-mode/<run-id>/: manifest.json, trajectories/<task>.json (every call, every execution,
every turn's text), failed/ (attempts interrupted by an API error, kept), scores.json."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import re
import sqlite3
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Callable
from urllib.parse import quote

from pipeline.config import BUNDLE_DIR, ConfigError, ROOT, WORK_DIR, load_env_file

CANDIDATES = 3
SHOW_ROWS, CELL_CHARS = 20, 100
QUERY_SECONDS = 30.0
TRAIN_DATABASES = ("car_retails", "cookbook", "cs_semester", "food_inspection_2", "movielens", "regional_sales",
                   "superstore", "university", "video_games")
WORK = WORK_DIR / "inspect-mode"
TEMPLATE = ROOT / "external" / "data" / "bird-mini-dev" / "baseline_inference" / "prompt_template.txt"

CHECK = ("- Check whether this result answers the question, using the information about the database above. "
         "A query that runs can still be wrong; an empty result can be right.")
# BIRD's two output instructions and its output format, word for word (baseline_inference/prompt_template.txt)
BIRD_INSTRUCTIONS = ("- Make sure you only output the information that is asked in the question. If the question asks "
                     "for a specific column, make sure to only include that column in the SELECT clause, nothing more.\n"
                     "- The generated query should return all of the information asked in the question without any "
                     "missing or extra information.")
BIRD_OUTPUT = ("Output Format:\nIn your answer, please enclose the generated SQL query in a code block:\n"
               "```sql\n-- Your SQL query\n```")
DECIDE = "- If the query is correct, repeat it unchanged. Otherwise, write the corrected query ({left})."
LAST = "- No corrections left: repeat the query you submit, one of the queries above."


# --- what the model sees ---------------------------------------------------------------

def cell(value: Any) -> str:
    """A value as shown to the model: NULL stays NULL, empty text shows as '', long cells are cut."""
    if value is None:
        return "NULL"
    if isinstance(value, (bytes, bytearray, memoryview)):
        return f"<{len(bytes(value))} bytes>"
    text = repr(value) if isinstance(value, float) else str(value)
    if text.strip() == "":
        return repr(text) if text else "''"
    text = text.replace("\r", "\\r").replace("\n", "\\n")
    return text if len(text) <= CELL_CHARS else text[:CELL_CHARS] + "…"


def result_text(ex: dict[str, Any]) -> str:
    lines = ["Query Result:"]
    if ex["status"] == "error":
        lines.append(f"Error: {ex['error']}")
    elif ex["status"] == "timeout":
        lines.append(f"No result within {ex['limit']:g} s")
    else:
        n = ex["totalRows"]
        lines.append("Columns: " + (" | ".join(ex["columns"]) or "(none)"))
        lines.append(f"Rows: {n}" + (f" (first {SHOW_ROWS} shown)" if n > SHOW_ROWS else ""))
        lines += [" | ".join(cell(v) for v in row) for row in ex["rows"]]
    return "\n".join(lines)


def turn_text(ex: dict[str, Any], left: int) -> str:
    """The message after a query: its result, the instructions, BIRD's output format."""
    decide = LAST if left == 0 else DECIDE.format(left=f"{left} correction{'' if left == 1 else 's'} left")
    return f"{result_text(ex)}\n\nInstructions:\n{CHECK}\n{BIRD_INSTRUCTIONS}\n{decide}\n\n{BIRD_OUTPUT}"


QUOTED = re.compile(r"('(?:[^']|'')*'|\"(?:[^\"]|\"\")*\"|`[^`]*`)")


def normal_sql(sql: str) -> str:
    """Spacing, case and a final ";" do not matter, except inside quoted literals and identifiers."""
    parts = QUOTED.split(sql.strip().rstrip(";").strip())
    return "".join(p if i % 2 else " ".join(p.split()).lower() for i, p in enumerate(parts))


def same_sql(a: str, b: str) -> bool:
    return normal_sql(a) == normal_sql(b)


# --- executing a query -----------------------------------------------------------------

# What a query may do on the SQLite file: read tables and call functions, nothing else (no VACUUM INTO,
# ATTACH, PRAGMA or writes, which mode=ro alone does not all prevent).
READ_ONLY = {sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ, sqlite3.SQLITE_FUNCTION, sqlite3.SQLITE_RECURSIVE}


def read_only(action: int, *_: Any) -> int:
    return sqlite3.SQLITE_OK if action in READ_ONLY else sqlite3.SQLITE_DENY


def run_sqlite(path: Path, sql: str, seconds: float) -> dict[str, Any]:
    conn = sqlite3.connect(f"file:{quote(str(path))}?mode=ro", uri=True)
    conn.set_authorizer(read_only)
    deadline = time.monotonic() + seconds
    conn.set_progress_handler(lambda: 1 if time.monotonic() > deadline else 0, 10_000)
    start = time.monotonic()
    try:
        cur = conn.execute(sql)
        columns = [d[0] for d in cur.description] if cur.description else []
        rows, total = [], 0
        for row in cur:
            if total < SHOW_ROWS:
                rows.append(tuple(row))
            total += 1
        return {"status": "ok", "columns": columns, "rows": rows, "totalRows": total,
                "seconds": round(time.monotonic() - start, 3)}
    except (sqlite3.Error, sqlite3.Warning) as exc:
        if "interrupted" in str(exc):
            return {"status": "timeout", "limit": seconds}
        return {"status": "error", "error": f"{type(exc).__name__}: {str(exc)[:300]}"}
    finally:
        conn.close()


def run_server(engine: Any, sql: str, seconds: float) -> dict[str, Any]:
    from pipeline.engines import QueryFailed, QueryTimeout
    start = time.monotonic()
    try:
        columns, rows = engine._timed(sql, (), seconds, None, raw=True)
    except QueryFailed as exc:
        return {"status": "error", "error": str(exc)[:300]}
    except QueryTimeout:
        return {"status": "timeout", "limit": seconds}
    return {"status": "ok", "columns": list(columns), "rows": rows[:SHOW_ROWS], "totalRows": len(rows),
            "seconds": round(time.monotonic() - start, 3)}


class Executor:
    """Read-only execution on the question's database: the SQLite file, or a server connection per
    thread and database (a driver connection is not shared between threads)."""

    def __init__(self, source: "Source"):
        self.source, self.local, self.engines, self.lock = source, threading.local(), [], threading.Lock()

    def __call__(self, database: str, sql: str, seconds: float) -> dict[str, Any]:
        if self.source.dialect == "sqlite":
            return run_sqlite(self.source.database_path(database), sql, seconds)
        engines = self.local.__dict__.setdefault("engines", {})
        if database not in engines:
            engines[database] = self.source.cfg.server_engine(database)
            with self.lock:
                self.engines.append(engines[database])
        return run_server(engines[database], sql, seconds)

    def close(self) -> None:
        for engine in self.engines:
            engine.close()


# --- the loop --------------------------------------------------------------------------

def analyse(task: str, database: str, prompt: str, complete: Callable[[list[dict]], dict],
            execute: Callable[[str, str, float], dict], extract: Callable[[str], str],
            candidates: int = CANDIDATES) -> dict[str, Any]:
    """One question's trajectory. complete(messages) -> {"reply", "finishReason", token counts};
    execute(database, sql, seconds) -> execution record; extract(reply) -> its SQL, as in the one-call runs.
    Raises on an API error (the caller keeps the attempt)."""
    from evaluation.technical_repeats import MAX_CALLS, cut_off
    messages: list[dict[str, str]] = [{"role": "user", "content": prompt}]
    record: dict[str, Any] = {"task": task, "database": database, "promptSha256": hashlib.sha256(prompt.encode()).hexdigest(),
                              "calls": [], "executions": [], "turns": [], "candidates": []}

    def call() -> str:
        answer = complete(messages)
        for _ in range(MAX_CALLS - 1):
            if not cut_off(answer):
                break
            record.setdefault("technicalRepeats", []).append({"turn": len(record["calls"]) + 1, **answer})
            answer = complete(messages)
        record["calls"].append(answer)
        messages.append({"role": "assistant", "content": answer["reply"]})
        return answer["reply"]

    def run(sql: str) -> dict[str, Any]:
        record["candidates"].append(sql)
        ex = execute(database, sql, QUERY_SECONDS)
        record["executions"].append({"sql": sql, **{k: v for k, v in ex.items() if k != "rows"},
                                     "rowsShown": [[cell(v) for v in r] for r in ex.get("rows", [])]})
        return ex

    def finish(index: int | None, reason: str) -> dict[str, Any]:
        record.update(finalIndex=index, stopReason=reason, firstSql=record["candidates"][0] if record["candidates"] else "",
                      finalSql=record["candidates"][index - 1] if index else "")
        return record

    sql = extract(call())
    if not sql:
        return finish(None, "no-sql")
    ex = run(sql)
    while True:
        k = len(record["candidates"])
        text = turn_text(ex, candidates - k)
        record["turns"].append(text)
        messages.append({"role": "user", "content": text})
        sql = extract(call())
        same = next((i for i, c in enumerate(record["candidates"], start=1) if sql and same_sql(sql, c)), None)
        if same:
            return finish(same, "submitted")
        if not sql or k >= candidates:
            return finish(k, "invalid-reply")
        ex = run(sql)


# --- questions -------------------------------------------------------------------------

class Source:
    """Where the questions come from: their prompts per condition and hint setting, the databases and,
    for scoring only, the gold SQL."""

    def __init__(self, name: str):
        self.name = name
        if name == "train":
            env = load_env_file(ROOT / ".env.local")
            resolve = lambda p: Path(p) if Path(p).is_absolute() else ROOT / p   # noqa: E731
            self.db_dir = resolve(env.get("SSQ_BIRD_TRAIN_DB_DIR", "external/data/bird-train/train/train_databases"))
            self.dialect, self.cfg = "sqlite", None
        else:
            from evaluation.benchmark import split
            self.cfg = split(name)
            self.dialect = self.cfg.dialect

    def database_path(self, database: str) -> Path:
        return self.db_dir / database / f"{database}.sqlite" if self.cfg is None else self.cfg.database_path(database)

    def rows(self, limit: int = 0, seed: int = 2026) -> dict[str, dict[str, Any]]:
        """task -> {db_id, question, evidence, SQL, prompt (BIRD's, with hints)}."""
        if self.cfg is not None:
            from evaluation.fixed_prompt import baseline_rows
            rows = baseline_rows(self.cfg)
            return dict(list(rows.items())[:limit]) if limit else rows
        from evaluation.bird_test import render, schema_text
        data = json.loads((self.db_dir.parent / "train.json").read_text(encoding="utf-8"))
        rows = {f"{r['db_id']}-{i:05d}": r for i, r in enumerate(data) if r["db_id"] in TRAIN_DATABASES}
        if limit:
            rows = {t: rows[t] for t in sorted(random.Random(seed).sample(sorted(rows), limit))}
        template, schemas = TEMPLATE.read_text(encoding="utf-8"), {}
        out = {}
        for t, r in rows.items():
            d = r["db_id"]
            if d not in schemas:
                schemas[d] = schema_text(self.database_path(d), self.db_dir / d / "database_description")
            out[t] = {**r, "evidence": (r.get("evidence") or "").strip(),
                      "prompt": render(template, schemas[d], r["question"], (r.get("evidence") or "").strip())}
        return out

    def prompt(self, row: dict[str, Any], condition: str, hints: str, docs: dict[str, str]) -> str:
        from evaluation.fixed_prompt import documentation, insert, with_documentation, without_hint
        prompt = row["prompt"] if hints == "with" else without_hint(row["prompt"], row["question"], row.get("evidence", ""))
        d = row["db_id"]
        if self.cfg is not None:
            if d not in docs:
                docs[d] = documentation(self.cfg, d, condition)
            return insert(prompt, docs[d], condition)
        if condition == "schema":
            return prompt
        if d not in docs:
            from evaluation.bird_test import bundle_text
            docs[d] = bundle_text(d, BUNDLE_DIR / "bird-train-subset")
        return with_documentation(prompt, docs[d])


# --- the model -------------------------------------------------------------------------

class Chat:
    """Multi-turn calls with the one-call runner's client and sampling (evaluation/fixed_prompt.Model).
    With Anthropic's endpoint, BIRD's prompt up to the question and the latest turn are cache points.
    endpoint "bundle": the builder's endpoint, temperature 0, reasoning off, as the builder calls it."""

    def __init__(self, env: dict[str, str], endpoint: str = "eval", model: str = "claude-haiku-5-5"):
        from evaluation.fixed_prompt import Model
        self.extra: dict[str, Any] = {}
        if endpoint == "anthropic":
            env = {**env, "OPENAI_BASE_URL_EVAL": "https://api.anthropic.com/v1/",
                   "OPENAI_API_KEY_EVAL": env.get("ANTHROPIC_API_KEY_EVAL", ""),
                   "OPENAI_MODEL_EVAL": model, "OPENAI_TEMPERATURE_EVAL": "default"}
        if endpoint == "bundle":
            env = {**env, "OPENAI_BASE_URL_EVAL": env.get("OPENAI_BASE_URL_BUNDLE", ""),
                   "OPENAI_API_KEY_EVAL": env.get("OPENAI_API_KEY_BUNDLE", ""),
                   "OPENAI_MODEL_EVAL": env.get("OPENAI_MODEL_BUNDLE", ""), "OPENAI_TEMPERATURE_EVAL": "0"}
            self.extra = {"extra_body": {"chat_template_kwargs": {"thinking": False}}}
        self.m = Model(env)
        self.model, self.sampling, self.api = self.m.model, {**self.m.sampling, **self.extra}, self.m.api

    def __call__(self, messages: list[dict[str, str]]) -> dict[str, Any]:
        from evaluation.fixed_prompt import MAX_OUTPUT_TOKENS, split_prompt
        if not self.m.native:
            r = self.m.client.chat.completions.create(model=self.model, messages=messages,
                                                      max_tokens=MAX_OUTPUT_TOKENS, **self.m.sampling, **self.extra)
            return {"reply": r.choices[0].message.content or "", "finishReason": r.choices[0].finish_reason,
                    "promptTokens": r.usage.prompt_tokens, "completionTokens": r.usage.completion_tokens}
        prefix, rest = split_prompt(messages[0]["content"])
        api: list[dict[str, Any]] = [{"role": "user", "content": [
            {"type": "text", "text": prefix, "cache_control": {"type": "ephemeral"}}, {"type": "text", "text": rest}]}]
        for i, m in enumerate(messages[1:], start=1):
            block: dict[str, Any] = {"type": "text", "text": m["content"]}
            if i == len(messages) - 1 and m["role"] == "user":
                block["cache_control"] = {"type": "ephemeral"}
            api.append({"role": m["role"], "content": [block]})
        r = self.m.client.messages.create(model=self.model, max_tokens=MAX_OUTPUT_TOKENS, **self.sampling, messages=api)
        u = r.usage
        write, read = u.cache_creation_input_tokens or 0, u.cache_read_input_tokens or 0
        return {"reply": "".join(b.text for b in r.content if b.type == "text"), "finishReason": r.stop_reason,
                "promptTokens": u.input_tokens + write + read, "completionTokens": u.output_tokens,
                "cacheWriteTokens": write, "cacheReadTokens": read}


# --- commands --------------------------------------------------------------------------

def protocol_sha256() -> str:
    """Everything that defines the loop: the turn texts, the limits and this file."""
    return hashlib.sha256(Path(__file__).read_bytes()).hexdigest()


def run(args: argparse.Namespace) -> int:
    from evaluation.fixed_prompt import extract_sql
    env = load_env_file(ROOT / ".env.local")
    env.update({k: v for k, v in os.environ.items() if k.startswith(("OPENAI_", "ANTHROPIC_"))})
    chat, source = Chat(env, args.endpoint, args.model), Source(args.source)
    run_dir = WORK / args.run_id
    (run_dir / "trajectories").mkdir(parents=True, exist_ok=True)
    manifest = {"runId": args.run_id, "endpoint": args.endpoint, "source": args.source, "condition": args.condition, "hints": args.hints,
                "limit": args.limit, "model": chat.model, "sampling": chat.sampling, "api": chat.api,
                "candidates": args.candidates, "showRows": SHOW_ROWS, "cellChars": CELL_CHARS,
                "querySeconds": QUERY_SECONDS, "protocolSha256": protocol_sha256()}
    known = run_dir / "manifest.json"
    if known.is_file() and json.loads(known.read_text()) != manifest:
        raise ConfigError(f"run {args.run_id} was started with other settings or another protocol; use another --run-id")
    known.write_text(json.dumps(manifest, indent=1) + "\n", encoding="utf-8")
    docs: dict[str, str] = {}
    # gold SQL stays here: the loop gets task, database and prompt only
    questions = {t: (r["db_id"], source.prompt(r, args.condition, args.hints, docs))
                 for t, r in source.rows(args.limit).items()}
    pending = {t: q for t, q in questions.items() if not (run_dir / "trajectories" / f"{t}.json").is_file()}
    print(f"{args.run_id}: {len(questions)} questions, {len(questions) - len(pending)} done, condition {args.condition}, "
          f"hints {args.hints}, model {chat.model}, at most {args.candidates} queries")
    execute = Executor(source)

    def one(task: str) -> tuple[str, bool]:
        database, prompt = pending[task]
        try:
            record = analyse(task, database, prompt, chat, execute, extract_sql, args.candidates)
        except Exception as exc:   # noqa: BLE001 - reported; the question starts again on the next run
            failed = run_dir / "failed"
            failed.mkdir(exist_ok=True)
            n = len(list(failed.glob(f"{task}-*.json"))) + 1
            (failed / f"{task}-{n}.json").write_text(json.dumps({"task": task, "error": f"{type(exc).__name__}: {exc}"[:500]},
                                                                indent=1) + "\n", encoding="utf-8")
            return f"{task}: {type(exc).__name__}: {str(exc)[:200]}", False
        path = run_dir / "trajectories" / f"{task}.json"
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(record, indent=1, default=str) + "\n", encoding="utf-8")
        tmp.replace(path)
        return task, True

    by_db: dict[str, list[str]] = {}
    for t, (d, _) in pending.items():
        by_db.setdefault(d, []).append(t)
    failed = done = 0
    try:
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            for tasks in by_db.values():
                for wave in (tasks[:1], tasks[1:]):   # the first question writes the database's cache prefix
                    for future in as_completed([pool.submit(one, t) for t in wave]):
                        message, ok = future.result()
                        failed += not ok
                        done += 1
                        if not ok:
                            print(message)
                        elif done % 25 == 0:
                            print(f"[{done}/{len(pending)}]")
    finally:
        execute.close()
    print(f"{len(pending) - failed} done, {failed} failed")
    return 1 if failed else 0


def usage_of(trajectory: dict[str, Any], key: str | None) -> tuple[int, dict[str, int], float]:
    """Calls, tokens and cost of a question: every model call, the cut-off attempts that were repeated included."""
    from evaluation.results_table import PRICES, request_cost
    calls = trajectory["calls"] + trajectory.get("technicalRepeats", [])
    usage = {k: sum(c.get(k, 0) for c in calls) for k in ("promptTokens", "completionTokens", "cacheWriteTokens", "cacheReadTokens")}
    cost = sum(request_cost(key, c.get("promptTokens", 0), c.get("cacheWriteTokens", 0), c.get("cacheReadTokens", 0),
                            c.get("completionTokens", 0)) for c in calls) if key in PRICES else 0.0
    return len(calls), usage, cost


def price_key(model: str) -> str | None:
    return next((f"{m}-5.5" for m in ("opus", "sonnet", "haiku") if m in model), None)


def score(args: argparse.Namespace) -> int:
    from evaluation.benchmark import compare, compare_server
    run_dir = WORK / args.run_id
    manifest = json.loads((run_dir / "manifest.json").read_text())
    source = Source(manifest["source"])
    gold = {t: r["SQL"] for t, r in source.rows(manifest["limit"]).items()}
    engines: dict[str, Any] = {}

    def check(task: str, database: str, sql: str) -> str:
        if not sql:
            return "no-sql"
        if source.dialect == "sqlite":
            return compare(source.database_path(database), sql, gold[task])[0]
        if database not in engines:
            engines[database] = source.cfg.server_engine(database)
        return compare_server(engines[database], sql, gold[task])[0]

    key = price_key(manifest["model"])
    results: dict[str, Any] = {}
    try:
        for task in gold:
            path = run_dir / "trajectories" / f"{task}.json"
            if not path.is_file():
                results[task] = {"first": "not-run", "final": "not-run"}
                continue
            t = json.loads(path.read_text(encoding="utf-8"))
            first = check(task, t["database"], t["firstSql"])
            final = first if t["finalIndex"] == 1 else check(task, t["database"], t["finalSql"])
            calls, usage, cost = usage_of(t, key)
            results[task] = {"first": first, "final": final, "stopReason": t["stopReason"], "finalIndex": t["finalIndex"],
                             "calls": calls, "candidates": len(t["candidates"]),
                             "technicalRepeats": len(t.get("technicalRepeats", [])),
                             "firstExecution": t["executions"][0]["status"] if t["executions"] else "none",
                             "costUSD": round(cost, 5), **usage}
    finally:
        for engine in engines.values():
            engine.close()
    ran = [r for r in results.values() if r["first"] != "not-run"]
    n = len(ran) or 1
    count = lambda f: sum(1 for r in ran if f(r))   # noqa: E731
    summary = {**manifest, "questions": len(results), "ran": len(ran),
               "exFirst": round(100 * count(lambda r: r["first"] == "correct") / n, 2),
               "exFinal": round(100 * count(lambda r: r["final"] == "correct") / n, 2),
               "wrongToRight": count(lambda r: r["first"] != "correct" and r["final"] == "correct"),
               "rightToWrong": count(lambda r: r["first"] == "correct" and r["final"] != "correct"),
               "submittedFirst": count(lambda r: r["finalIndex"] == 1),
               "stopReasons": {s: count(lambda r, s=s: r["stopReason"] == s) for s in {r["stopReason"] for r in ran}},
               "meanCalls": round(sum(r["calls"] for r in ran) / n, 2),
               "technicalRepeats": sum(r.get("technicalRepeats", 0) for r in ran),
               "questionsWithTechnicalRepeats": count(lambda r: r.get("technicalRepeats", 0) > 0),
               "meanCandidates": round(sum(r["candidates"] for r in ran) / n, 2),
               "costUSD": round(sum(r["costUSD"] for r in ran), 2),
               "costPerQuestionUSD": round(sum(r["costUSD"] for r in ran) / n, 4),
               "results": results}
    (run_dir / "scores.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    print(f"{args.run_id}: {len(ran)} questions; EX first {summary['exFirst']} %, final {summary['exFinal']} %; "
          f"wrong→right {summary['wrongToRight']}, right→wrong {summary['rightToWrong']}; kept the first candidate "
          f"{summary['submittedFirst']}; {summary['meanCalls']} calls per question; "
          f"stops {summary['stopReasons']}; technical repeats {summary['technicalRepeats']}; cost ${summary['costUSD']} (${summary['costPerQuestionUSD']} per question)")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m inspect_mode.analyst", description=__doc__.split("\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    r = sub.add_parser("run")
    r.add_argument("--source", default="train", help="train, bird-mini-dev-sqlite, bird-mini-dev-mysql or bird-mini-dev-postgresql")
    r.add_argument("--condition", required=True, choices=["schema", "bundle"])
    r.add_argument("--hints", choices=["with", "without"], default="with")
    r.add_argument("--run-id", required=True)
    r.add_argument("--limit", type=int, default=0, help="train: a fixed-seed sample of this size; Mini-Dev: the first n")
    r.add_argument("--candidates", type=int, default=CANDIDATES, help="at most this many queries, the first included")
    r.add_argument("--workers", type=int, default=8)
    r.add_argument("--endpoint", choices=["eval", "bundle", "anthropic"], default="eval",
                   help="bundle: the builder's endpoint (OPENAI_*_BUNDLE); anthropic: Anthropic's API with "
                        "ANTHROPIC_API_KEY_EVAL; eval: OPENAI_*_EVAL")
    r.add_argument("--model", default="claude-haiku-5-5", help="the model for --endpoint anthropic")
    s = sub.add_parser("score")
    s.add_argument("--run-id", required=True)
    args = parser.parse_args(argv)
    try:
        return run(args) if args.command == "run" else score(args)
    except ConfigError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
