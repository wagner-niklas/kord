"""BIRD's fixed-prompt baseline on Mini-Dev, with and without the KORD bundle.

One model call per question, no tools: the prompt is BIRD's own row `prompt` from
baseline_inference/mini_dev_<dialect>.jsonl (Mini-Dev 2026, init.sh pins the files). The
bundle condition inserts one block, "Database Documentation:", between BIRD's schema text and
its question; every other character of BIRD's prompt stays as it is.

  schema        BIRD's prompt unchanged (BIRD reports this baseline per model)
  descriptions  + BIRD's own description files of the database (database_description/*.csv),
                each under its file name, decoded as the builder decodes them
  bundle        + the published KORD bundle: index.md and the text of every page, without the
           YAML-LD headers, which state the same facts (the bundle's page contract)
  bundle-only   the same bundle text in place of BIRD's schema section: "Database Schema:", BIRD's
                schema text and its closing sentence become "Database Documentation:" and the
                bundle; the bundle's table pages carry columns, types, keys and example values

`--hints without` removes BIRD's hint ("evidence", its oracle knowledge) from every prompt: the
question block "<evidence>\\n<question>" becomes "<question>", as BIRD writes it for a question
without evidence; nothing else changes. The run stops if a prompt does not hold that block exactly
once.

The answer is the last ```sql block of the reply (else the last ``` block); it is scored with
BIRD's strict EX (evaluation/benchmark.py, 30 s per query) on the SQLite file or, for
MySQL and PostgreSQL, on the database's server with its own read-only user.

  .venv/bin/python -m evaluation.fixed_prompt run --condition bundle --run-id fixed-bundle-haiku-5.5
  .venv/bin/python -m evaluation.fixed_prompt score --run-id fixed-bundle-haiku-5.5

Model, endpoint, key and temperature are OPENAI_*_EVAL in .env.local.
With Anthropic's endpoint the runner uses its Messages API with prompt caching: everything before
BIRD's question (template, schema, documentation) is the same for all questions of a database and
is marked as a cache prefix; the text the model reads is the same. Each database's first question
is sent alone, so that the others read the prefix from the cache instead of writing it again.
A stopped run continues: answered questions keep their reply."""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

from evaluation.benchmark import compare, compare_server, pages, split
from pipeline.config import ConfigError, ROOT, WORK_DIR, load_env_file
from pipeline.sources import _decode

CONDITIONS = ("schema", "descriptions", "bundle", "bundle-only")
SCHEMA_START = "Database Schema:\n"   # the header of BIRD's schema section
SCHEMA_END = "relevant relationships or constraints."   # the last words of BIRD's schema paragraph
QUESTION_START = "\n\nQuestion:\n"   # BIRD's question block; the cache prefix ends before it
MAX_OUTPUT_TOKENS = 4096
WORK = WORK_DIR / "fixed-prompt"
FRONTMATTER = re.compile(r"\A---\n.*?\n---\n", re.S)


def baseline_rows(cfg: Any) -> dict[str, dict[str, Any]]:
    """BIRD's baseline rows, by task id (<db>-<question_id>), checked against the annotations."""
    path = Path(cfg.annotations).parent.parent / "baseline_inference" / f"mini_dev_{cfg.dialect}.jsonl"
    if not path.is_file():
        raise ConfigError(f"{path} is missing; run init.sh")
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    gold = {f"{r['db_id']}-{int(r['question_id']):05d}": r
            for r in map(json.loads, Path(cfg.annotations).read_text(encoding="utf-8").splitlines()) if r}
    out = {}
    for r in rows:
        task = f"{r['db_id']}-{int(r['question_id']):05d}"
        if gold[task]["SQL"] != r["SQL"] or gold[task]["question"] != r["question"]:
            raise ConfigError(f"{task}: the baseline row differs from the annotations")
        out[task] = r
    return out


def description_text(directory: Path) -> str:
    """BIRD's description files of a database: each CSV under its file name."""
    files = sorted(directory.glob("*.csv"))
    if not files:
        raise ConfigError(f"no description files under {directory}")
    return "\n\n".join(f"=== {f.name} ===\n{_decode(f.read_bytes()).strip()}" for f in files)


def documentation(cfg: Any, database: str, condition: str) -> str:
    """The text inserted for a database, or '' for the schema condition."""
    if condition == "schema":
        return ""
    if condition == "descriptions":   # the SQLite file, or for a server dialect its SQLite twin, holds them
        return description_text(cfg.database_path(database).parent / "database_description")
    bundle = cfg.bundle_path(database)
    parts = []
    for page in pages(bundle):
        body = FRONTMATTER.sub("", page.read_text(encoding="utf-8"), count=1).strip()
        parts.append(f"=== {page.relative_to(bundle)} ===\n{body}")
    return "\n\n".join(parts)


def with_documentation(prompt: str, text: str) -> str:
    """BIRD's prompt with the documentation block after its schema paragraph."""
    if not text:
        return prompt
    if prompt.count(SCHEMA_END) != 1:
        raise ConfigError("BIRD's prompt does not have exactly one schema paragraph end")
    i = prompt.index(SCHEMA_END) + len(SCHEMA_END)
    return f"{prompt[:i]}\n\nDatabase Documentation:\n{text}{prompt[i:]}"


def instead_of_schema(prompt: str, text: str) -> str:
    """BIRD's prompt with its schema section (header, schema text, closing sentence) replaced by the documentation."""
    if prompt.count(SCHEMA_START) != 1 or prompt.count(SCHEMA_END) != 1:
        raise ConfigError("BIRD's prompt does not have exactly one schema section")
    i, j = prompt.index(SCHEMA_START), prompt.index(SCHEMA_END) + len(SCHEMA_END)
    if not text or j <= i:
        raise ConfigError("no documentation, or the schema section is out of order")
    return f"{prompt[:i]}Database Documentation:\n{text}{prompt[j:]}"


def insert(prompt: str, text: str, condition: str) -> str:
    """The prompt of a condition: BIRD's, with the documentation added, or in place of the schema."""
    return instead_of_schema(prompt, text) if condition == "bundle-only" else with_documentation(prompt, text)


def insertion(condition: str) -> str:
    return "in place of BIRD's schema section" if condition == "bundle-only" else f"after '{SCHEMA_END}'"


def extract_sql(reply: str) -> str:
    blocks = re.findall(r"```sql\s*\n(.*?)```", reply, re.S | re.I) or re.findall(r"```[a-z]*\s*\n(.*?)```", reply, re.S)
    return blocks[-1].strip() if blocks else ""


def split_prompt(prompt: str) -> tuple[str, str]:
    """The prompt as cache prefix (everything before BIRD's question) and the rest."""
    if prompt.count(QUESTION_START) != 1:
        raise ConfigError("BIRD's prompt does not have exactly one question block")
    i = prompt.index(QUESTION_START)
    return prompt[:i], prompt[i:]


class Model:
    """One reply per prompt: Anthropic's Messages API with a cached prefix, or any
    OpenAI-compatible endpoint without caching."""

    def __init__(self, env: dict[str, str]):
        self.model, base, key = (env.get("OPENAI_MODEL_EVAL", ""), env.get("OPENAI_BASE_URL_EVAL", ""),
                                 env.get("OPENAI_API_KEY_EVAL", ""))
        if not (self.model and base and key):
            raise ConfigError("needs OPENAI_BASE_URL_EVAL, OPENAI_API_KEY_EVAL and OPENAI_MODEL_EVAL in .env.local")
        raw = env.get("OPENAI_TEMPERATURE_EVAL", "").strip().lower()
        self.sampling = {} if raw in ("none", "default") else {"temperature": float(raw or 0)}
        self.native = "api.anthropic.com" in base
        if self.native:
            import anthropic
            self.client = anthropic.Anthropic(api_key=key, base_url=base.rstrip("/").removesuffix("/v1"),
                                              max_retries=5, timeout=300)
        else:
            from openai import OpenAI
            self.client = OpenAI(base_url=base, api_key=key, max_retries=5, timeout=300)

    @property
    def api(self) -> str:
        return "anthropic-messages, prompt caching" if self.native else "openai-chat-completions"

    def complete(self, prompt: str) -> dict[str, Any]:
        if not self.native:
            r = self.client.chat.completions.create(model=self.model, messages=[{"role": "user", "content": prompt}],
                                                    max_tokens=MAX_OUTPUT_TOKENS, **self.sampling)
            return {"reply": r.choices[0].message.content or "", "finishReason": r.choices[0].finish_reason,
                    "promptTokens": r.usage.prompt_tokens, "completionTokens": r.usage.completion_tokens}
        prefix, rest = split_prompt(prompt)
        r = self.client.messages.create(
            model=self.model, max_tokens=MAX_OUTPUT_TOKENS, **self.sampling,
            messages=[{"role": "user", "content": [
                {"type": "text", "text": prefix, "cache_control": {"type": "ephemeral"}},
                {"type": "text", "text": rest}]}])
        u = r.usage
        write, read = u.cache_creation_input_tokens or 0, u.cache_read_input_tokens or 0
        return {"reply": "".join(b.text for b in r.content if b.type == "text"), "finishReason": r.stop_reason,
                "promptTokens": u.input_tokens + write + read, "completionTokens": u.output_tokens,
                "cacheWriteTokens": write, "cacheReadTokens": read}


def without_hint(prompt: str, question: str, evidence: str) -> str:
    """BIRD's prompt with its hint removed: "<evidence>\\n<question>" becomes "<question>"."""
    evidence = (evidence or "").strip()
    if not evidence:
        return prompt
    block = f"{evidence}\n{question}"
    if prompt.count(block) != 1:
        raise ConfigError("the prompt does not hold BIRD's question block '<evidence>\\n<question>' exactly once")
    return prompt.replace(block, question)


def run(args: argparse.Namespace) -> int:
    cfg = split(args.benchmark)
    env = load_env_file(ROOT / ".env.local")
    env.update({k: v for k, v in os.environ.items() if k.startswith("OPENAI_")})
    llm = Model(env)
    model, sampling = llm.model, llm.sampling
    rows = baseline_rows(cfg)
    if args.limit:
        rows = dict(list(rows.items())[:args.limit])
    if args.hints == "without":
        rows = {t: {**r, "prompt": without_hint(r["prompt"], r["question"], r.get("evidence", ""))} for t, r in rows.items()}
    run_dir = WORK / args.run_id
    answers = run_dir / "answers"
    answers.mkdir(parents=True, exist_ok=True)
    manifest = {"runId": args.run_id, "benchmark": args.benchmark, "condition": args.condition, "hints": args.hints,
                "model": model, "sampling": sampling, "api": llm.api, "maxOutputTokens": MAX_OUTPUT_TOKENS,
                "insertion": insertion(args.condition)}
    known = run_dir / "manifest.json"
    if known.is_file():
        previous = json.loads(known.read_text())
        if previous["condition"] != args.condition or previous.get("hints", "with") != args.hints:
            raise ConfigError(f"run {args.run_id} has another condition or hint setting; use another --run-id")
    known.write_text(json.dumps(manifest, indent=1) + "\n", encoding="utf-8")
    docs: dict[str, str] = {}
    for r in rows.values():
        if r["db_id"] not in docs:
            docs[r["db_id"]] = documentation(cfg, r["db_id"], args.condition)
    pending = {t: r for t, r in rows.items() if not (answers / f"{t}.json").is_file()}
    print(f"{args.run_id}: {len(rows)} questions, {len(rows) - len(pending)} answered, condition {args.condition}, model {model}")

    def ask(task: str, row: dict[str, Any]) -> tuple[str, bool]:
        prompt = insert(row["prompt"], docs[row["db_id"]], args.condition)
        try:
            answer = llm.complete(prompt)
        except Exception as exc:   # noqa: BLE001 - reported; the question stays open for the next start
            return f"{task}: {type(exc).__name__}: {str(exc)[:200]}", False
        record = {"task": task, "database": row["db_id"], "sql": extract_sql(answer["reply"]), **answer}
        (answers / f"{task}.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
        return task, True

    failed = done = 0
    by_db: dict[str, list[str]] = {}
    for t, r in pending.items():
        by_db.setdefault(r["db_id"], []).append(t)
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for tasks in by_db.values():
            # the first question writes the database's cache prefix; the others read it
            for wave in (tasks[:1], tasks[1:]):
                for future in as_completed([pool.submit(ask, t, pending[t]) for t in wave]):
                    message, ok = future.result()
                    failed += not ok
                    done += 1
                    if not ok:
                        print(message)
                    elif done % 50 == 0:
                        print(f"[{done}/{len(pending)}]")
    print(f"{len(pending) - failed} answered, {failed} failed")
    return 1 if failed else 0


def score(args: argparse.Namespace) -> int:
    run_dir = WORK / args.run_id
    manifest = json.loads((run_dir / "manifest.json").read_text())
    cfg = split(manifest["benchmark"])
    rows = baseline_rows(cfg)
    results = {}
    engines: dict[str, Any] = {}

    def check(database: str, submitted: str, gold: str) -> tuple[str, dict[str, Any]]:
        if cfg.dialect == "sqlite":
            return compare(cfg.database_path(database), submitted, gold)
        if database not in engines:
            engines[database] = cfg.server_engine(database)
        return compare_server(engines[database], submitted, gold)

    def one(task: str) -> tuple[str, dict[str, Any]]:
        path = run_dir / "answers" / f"{task}.json"
        if not path.is_file():
            return task, {"outcome": "not-run"}
        record = json.loads(path.read_text(encoding="utf-8"))
        if not record["sql"]:
            return task, {"outcome": "no-sql", "finishReason": record["finishReason"],
                          **{k: record.get(k, 0) for k in ("promptTokens", "completionTokens",
                                                          "cacheWriteTokens", "cacheReadTokens")}}
        outcome, counts = check(rows[task]["db_id"], record["sql"], rows[task]["SQL"])
        return task, {"outcome": outcome, **counts, "promptTokens": record["promptTokens"],
                      "completionTokens": record["completionTokens"],
                      "cacheWriteTokens": record.get("cacheWriteTokens", 0), "cacheReadTokens": record.get("cacheReadTokens", 0)}

    try:
        if cfg.dialect == "sqlite":
            with ThreadPoolExecutor(max_workers=8) as pool:
                scored = list(pool.map(one, rows))
        else:   # one server connection per database, used by one thread
            scored = [one(task) for task in rows]
    finally:
        for engine in engines.values():
            engine.close()
    for task, result in scored:
        results[task] = {"difficulty": rows[task]["difficulty"], **result}
    correct = sum(r["outcome"] == "correct" for r in results.values())
    outcomes: dict[str, int] = {}
    for r in results.values():
        outcomes[r["outcome"]] = outcomes.get(r["outcome"], 0) + 1
    summary = {**manifest, "tasks": len(results), "correct": correct,
               "executionAccuracy": round(correct / len(results), 4), "outcomes": outcomes,
               "promptTokens": sum(r.get("promptTokens", 0) for r in results.values()),
               "completionTokens": sum(r.get("completionTokens", 0) for r in results.values()),
               "cacheWriteTokens": sum(r.get("cacheWriteTokens", 0) for r in results.values()),
               "cacheReadTokens": sum(r.get("cacheReadTokens", 0) for r in results.values()),
               "results": results}
    (run_dir / "scores.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    print(f"{args.run_id} ({manifest['condition']}, {manifest['model']}): {correct} of {len(results)} correct "
          f"(EX {100 * correct / len(results):.1f} %); outcomes {outcomes}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m evaluation.fixed_prompt", description=__doc__.split("\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    r = sub.add_parser("run")
    r.add_argument("--condition", required=True, choices=CONDITIONS)
    r.add_argument("--run-id", required=True)
    r.add_argument("--benchmark", default="bird-mini-dev-sqlite")
    r.add_argument("--hints", choices=["with", "without"], default="with",
                   help="without: remove BIRD's hint (evidence) from every prompt")
    r.add_argument("--workers", type=int, default=8)
    r.add_argument("--limit", type=int, help="first N questions (for a check)")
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
