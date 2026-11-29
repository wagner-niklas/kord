"""Where a Mini-Dev split's questions, databases, description files and bundles are, and how an
answer is scored (BIRD's execution accuracy, EX).

Scoring follows BIRD's official evaluation (AlibabaResearch/DAMO-ConvAI, bird/llm/src/evaluation.py
and the Mini-Dev scripts): the submitted query runs first, then the gold query, sharing one time
limit of 30 seconds; the answer is correct when set(submitted rows) == set(gold rows), so row order
and duplicate rows do not matter, column order and count do, and there is no numeric tolerance; an
error or a timeout in either query scores 0. SQLite files are opened read-only; MySQL and
PostgreSQL run on the database's server with its own read-only user (scripts/dialect_servers.sh)."""
from __future__ import annotations

import json
import math
import os
import sqlite3
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from urllib.parse import quote

from pipeline.config import BENCHMARKS, BUNDLE_DIR, ROOT, ConfigError, load_env_file
from pipeline.sources import slug

# the question file of each split: (.env.local key of its directory, file name)
QUESTION_FILES = {"bird-mini-dev-sqlite": ("SSQ_BIRD_MINIDEV_ANNOTATIONS_DIR", "mini_dev_sqlite.jsonl"),
                  "bird-mini-dev-mysql": ("SSQ_BIRD_MINIDEV_ANNOTATIONS_DIR", "mini_dev_mysql.jsonl"),
                  "bird-mini-dev-postgresql": ("SSQ_BIRD_MINIDEV_ANNOTATIONS_DIR", "mini_dev_postgresql.jsonl")}
PAGE_FOLDERS = ("tables", "mappings", "values", "rules", "concepts", "references", "policies")
TIME_LIMIT_SECONDS = 30.0
FLOAT_STEPS = 4


@dataclass
class Split:
    benchmark: str
    dialect: str
    db_dir: Path
    annotations: Path
    namespace: str = ""
    server_url: str = ""   # carries the reader's password; never written anywhere

    def database_path(self, database: str) -> Path:
        """The SQLite file of a database; for a server dialect its SQLite twin, which holds the
        description files."""
        path = self.db_dir / database / f"{database}.sqlite"
        if not path.is_file():
            raise ConfigError(f"database not found: {path}")
        return path

    def bundle_path(self, database: str) -> Path:
        path = BUNDLE_DIR / self.benchmark / slug(database)
        if not (path / "index.md").is_file():
            raise ConfigError(f"no published bundle for {database} under {path}; build it first")
        return path

    def server_engine(self, database: str) -> Any:
        """The database on its server, read-only (pipeline/engines.py)."""
        from pipeline.engines import ServerEngine, reader
        if not self.server_url:
            raise ConfigError(f"{self.benchmark} needs SSQ_{self.dialect.upper()}_URL in .env.local; "
                              "run scripts/dialect_servers.sh")
        tables = sorted(p.stem for p in (self.database_path(database).parent / "database_description").glob("*.csv")) \
            if self.namespace else None
        return ServerEngine(self.server_url, self.namespace or database, tables, database, user=reader(database))


def split(benchmark: str) -> Split:
    env = load_env_file(ROOT / ".env.local")
    env.update({k: v for k, v in os.environ.items() if k.startswith("SSQ_")})
    if benchmark not in QUESTION_FILES or benchmark not in BENCHMARKS:
        raise ConfigError(f"unknown split {benchmark}; choose one of {sorted(QUESTION_FILES)}")
    spec = BENCHMARKS[benchmark]
    db_dir, (key, name) = env.get(spec["env"], ""), QUESTION_FILES[benchmark]
    base = env.get(key, "")
    if not db_dir or not base:
        raise ConfigError(f"{spec['env']} or {key} is not set in .env.local; run init.sh first")
    resolve = lambda p: Path(p) if Path(p).is_absolute() else ROOT / p  # noqa: E731
    dialect = spec.get("dialect", "sqlite")
    return Split(benchmark, dialect, resolve(db_dir), resolve(base) / name, spec.get("namespace", ""),
                 env.get(f"SSQ_{dialect.upper()}_URL", "") if dialect != "sqlite" else "")


def pages(bundle: Path) -> list[Path]:
    """The Markdown pages of a bundle: index.md, then each page folder in order."""
    found = [bundle / "index.md"]
    for folder in PAGE_FOLDERS:
        found.extend(sorted((bundle / folder).glob("*.md")))
    return found


# --- scoring ---------------------------------------------------------------------------

def _close(a: Any, b: Any) -> bool:
    """Equal, or two floats at most FLOAT_STEPS representable steps apart."""
    if isinstance(a, float) and isinstance(b, float):
        return abs(a - b) <= FLOAT_STEPS * max(math.ulp(a), math.ulp(b))
    return a == b


def differs_only_by_float_steps(submitted: list[tuple], gold: list[tuple], limit: int = 2000) -> bool:
    """True if the distinct rows pair up one to one, equal except for floats a few steps apart.
    Reported apart; the official comparison stays exact."""
    mine, open_rows = list(set(submitted)), list(set(gold))
    if len(mine) != len(open_rows) or len(mine) > limit:
        return False
    for row in mine:
        match = next((i for i, other in enumerate(open_rows)
                      if len(row) == len(other) and all(_close(x, y) for x, y in zip(row, other))), None)
        if match is None:
            return False
        del open_rows[match]
    return True


def compare(db_path: Path, submitted_sql: str, gold_sql: str) -> tuple[str, dict[str, Any]]:
    """The outcome (correct, wrong, answer-error, gold-error, timeout) and row counts on SQLite."""
    conn = sqlite3.connect(f"file:{quote(str(db_path))}?mode=ro", uri=True)
    deadline = time.monotonic() + TIME_LIMIT_SECONDS
    conn.set_progress_handler(lambda: 1 if time.monotonic() > deadline else 0, 10_000)
    try:
        try:
            submitted = conn.execute(submitted_sql).fetchall()
        except (sqlite3.Error, sqlite3.Warning) as exc:
            return ("timeout" if "interrupted" in str(exc) else "answer-error"), {}
        try:
            gold = conn.execute(gold_sql).fetchall()
        except (sqlite3.Error, sqlite3.Warning) as exc:
            return ("timeout" if "interrupted" in str(exc) else "gold-error"), {}
        counts: dict[str, Any] = {"rows": len(submitted), "goldRows": len(gold)}
        if set(submitted) == set(gold):
            return "correct", counts
        if differs_only_by_float_steps(submitted, gold):
            counts["floatOnly"] = True
        return "wrong", counts
    finally:
        conn.close()


def hashable(value: Any) -> Any:
    """A driver value a set can hold: PostgreSQL arrays become tuples, json values canonical text."""
    if isinstance(value, (tuple, list)):
        return tuple(hashable(v) for v in value)
    if isinstance(value, dict):
        return json.dumps(value, sort_keys=True, default=str)
    return value


def compare_server(engine: Any, submitted_sql: str, gold_sql: str) -> tuple[str, dict[str, Any]]:
    """compare() on a MySQL or PostgreSQL server: both queries on the server, one shared time
    limit, set comparison of the rows as the driver returns them."""
    from pipeline.engines import QueryFailed, QueryTimeout
    deadline = time.monotonic() + TIME_LIMIT_SECONDS
    try:
        submitted = engine.timed_raw(submitted_sql, max(0.001, deadline - time.monotonic()))
    except QueryFailed:
        return "answer-error", {}
    except QueryTimeout:
        return "timeout", {}
    try:
        gold = engine.timed_raw(gold_sql, max(0.001, deadline - time.monotonic()))
    except QueryFailed:
        return "gold-error", {}
    except QueryTimeout:
        return "timeout", {}
    counts: dict[str, Any] = {"rows": len(submitted), "goldRows": len(gold)}
    submitted, gold = [hashable(r) for r in submitted], [hashable(r) for r in gold]
    if set(submitted) == set(gold):
        return "correct", counts
    if differs_only_by_float_steps(submitted, gold):
        counts["floatOnly"] = True
    return "wrong", counts
