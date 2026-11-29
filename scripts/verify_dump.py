"""Checks a loaded Mini-Dev dump against the dump itself: every table has the rows the dump
inserts, and the namespace has the primary keys, unique keys and foreign keys the dump declares.

  .venv/bin/python scripts/verify_dump.py --engine postgresql
  .venv/bin/python scripts/verify_dump.py --engine mysql

The dump is read from external/downloads/bird-mini-dev-0703.zip (minidev/MINIDEV_<engine>/
BIRD_dev.sql) without unpacking it. PostgreSQL rows are counted from the COPY sections, MySQL rows
from the INSERT statements with a scanner that respects quoted strings and escapes. Exits 0 if
everything matches, 1 with the differences otherwise. Root credentials come from
work/dialect-servers/root.env; nothing is printed of them."""
from __future__ import annotations

import argparse
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
ZIP = ROOT / "external" / "downloads" / "bird-mini-dev-0703.zip"
MEMBER = {"mysql": "minidev/MINIDEV_mysql/BIRD_dev.sql", "postgresql": "minidev/MINIDEV_postgresql/BIRD_dev.sql"}
NAMESPACE = {"mysql": "BIRD", "postgresql": "public"}


def mysql_rows(values: bytes) -> int:
    """Rows in the VALUES part of one extended INSERT: top-level parenthesised tuples."""
    rows, depth, quote, escaped = 0, 0, 0, False
    for byte in values:
        if quote:
            if escaped:
                escaped = False
            elif byte == 0x5C:          # backslash
                escaped = True
            elif byte == quote:
                quote = 0
            continue
        if byte in (0x27, 0x22):        # ' "
            quote = byte
        elif byte == 0x28:              # (
            if depth == 0:
                rows += 1
            depth += 1
        elif byte == 0x29:              # )
            depth -= 1
    return rows


def expected(engine: str) -> tuple[Counter, Counter]:
    """(rows per table, constraints per kind) as the dump states them."""
    rows: Counter = Counter()
    constraints: Counter = Counter()
    with zipfile.ZipFile(ZIP) as archive, archive.open(MEMBER[engine]) as dump:
        if engine == "postgresql":
            table = None
            for line in dump:
                if table is not None:
                    if line.rstrip(b"\r\n") == b"\\.":
                        table = None
                    else:
                        rows[table] += 1
                    continue
                match = re.match(rb"COPY (?:public\.)?\"?([^\" (]+)\"? .* FROM stdin;", line)
                if match:
                    table = match.group(1).decode().lower()
                    rows.setdefault(table, 0)
                    continue
                kind = re.search(rb"ADD CONSTRAINT \S+ (PRIMARY KEY|FOREIGN KEY|UNIQUE)", line)
                if kind:
                    constraints[kind.group(1).decode()] += 1
        else:
            for line in dump:
                match = re.match(rb"INSERT INTO `([^`]+)` VALUES ", line)
                if match:
                    rows[match.group(1).decode().lower()] += mysql_rows(line[match.end():])
                    continue
                create = re.match(rb"CREATE TABLE `([^`]+)`", line)
                if create:
                    rows.setdefault(create.group(1).decode().lower(), 0)
                stripped = line.strip()
                if stripped.startswith(b"PRIMARY KEY"):
                    constraints["PRIMARY KEY"] += 1
                elif stripped.startswith(b"UNIQUE KEY"):
                    constraints["UNIQUE"] += 1
                elif re.match(rb"CONSTRAINT `[^`]+` FOREIGN KEY", stripped):
                    constraints["FOREIGN KEY"] += 1
    return rows, constraints


def server(engine: str) -> tuple[Counter, Counter]:
    sys.path.insert(0, str(ROOT / "scripts"))
    from server_state import root_url
    from pipeline.engines import ServerEngine
    db = ServerEngine(root_url(engine), NAMESPACE[engine])
    try:
        rows = Counter({t["name"].lower(): db.timed(f"SELECT COUNT(*) FROM {db.dialect.quote(t['name'])}", (), 600)[0][0]
                        for t in db.structure()["tables"]})
        if engine == "postgresql":
            kinds = db.timed("SELECT contype, COUNT(*) FROM pg_constraint c JOIN pg_namespace n ON n.oid = c.connamespace "
                             "WHERE n.nspname = 'public' AND contype IN ('p', 'u', 'f') GROUP BY contype", (), 60)
            names = {"p": "PRIMARY KEY", "u": "UNIQUE", "f": "FOREIGN KEY"}
        else:
            kinds = db.timed("SELECT constraint_type, COUNT(*) FROM information_schema.table_constraints "
                             "WHERE table_schema = 'BIRD' AND constraint_type IN ('PRIMARY KEY', 'UNIQUE', 'FOREIGN KEY') "
                             "GROUP BY constraint_type", (), 60)
            names = {k: k for k in ("PRIMARY KEY", "UNIQUE", "FOREIGN KEY")}
        return rows, Counter({names[k]: n for k, n in kinds})
    finally:
        db.close()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--engine", choices=sorted(MEMBER), required=True)
    args = parser.parse_args()
    want_rows, want_constraints = expected(args.engine)
    have_rows, have_constraints = server(args.engine)
    problems = [f"{t}: {want_rows[t]} rows in the dump, {have_rows.get(t)} on the server"
                for t in sorted(set(want_rows) | set(have_rows)) if want_rows.get(t) != have_rows.get(t)]
    problems += [f"{k}: {want_constraints[k]} in the dump, {have_constraints.get(k, 0)} on the server"
                 for k in sorted(set(want_constraints) | set(have_constraints))
                 if want_constraints.get(k, 0) != have_constraints.get(k, 0)]
    if problems:
        print(f"{args.engine}: the load differs from the dump: " + "; ".join(problems))
        return 1
    print(f"{args.engine}: {len(want_rows)} tables, {sum(want_rows.values())} rows and "
          f"{sum(want_constraints.values())} constraints as in the dump "
          f"({', '.join(f'{v} {k}' for k, v in sorted(want_constraints.items()))})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
