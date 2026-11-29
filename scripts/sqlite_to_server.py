"""Copies a BIRD SQLite database into MySQL or PostgreSQL with the conventions of BIRD's own
Mini-Dev dumps, so that BIRD train databases can serve as development data for those dialects.

  .venv/bin/python scripts/sqlite_to_server.py --engine postgresql --namespace car_retails \\
      external/data/bird-train/train/train_databases/car_retails/car_retails.sqlite

The conventions were read off BIRD's Mini-Dev dumps (MySQL 8.4 and PostgreSQL 14) by comparing
them with the SQLite files of the same 11 databases:

- names: MySQL keeps every table and column name; PostgreSQL writes table names and simple column
  names ([A-Za-z_][A-Za-z0-9_]*) in lower case and keeps other column names (with spaces etc.) as
  quoted identifiers;
- types: INTEGER -> int / bigint, TEXT -> text (MySQL: varchar(256) for key, foreign-key and
  indexed columns, which MySQL cannot index as text), REAL -> double / real, DATE -> date,
  DATETIME -> datetime / timestamp with time zone; BLOB -> longblob / bytea;
- primary keys, NOT NULL, foreign keys and the indexes of the SQLite file.

Each database gets its own namespace (a MySQL database, a PostgreSQL schema), because table names
of different train databases collide; Mini-Dev keeps BIRD's one shared namespace. The namespace is
dropped and loaded again. A foreign key that the data violates is reported and left out, as in a
database that does not enforce it. Root credentials come from MYSQL_ROOT_PASSWORD or
POSTGRES_PASSWORD (work/dialect-servers/root.env); nothing is printed."""
from __future__ import annotations

import argparse
import os
import re
import sqlite3
import sys
from pathlib import Path
from typing import Any

SIMPLE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*\Z")
PORTS = {"mysql": 13306, "postgresql": 15432}
TYPES = {"mysql": {"INTEGER": "int", "TEXT": "text", "REAL": "double", "DATE": "date",
                   "DATETIME": "datetime", "BLOB": "longblob"},
         "postgresql": {"INTEGER": "bigint", "TEXT": "text", "REAL": "real", "DATE": "date",
                        "DATETIME": "timestamp with time zone", "BLOB": "bytea"}}
BATCH = 5000


def type_class(declared: str) -> str | None:
    """The class of a declared SQLite type, by SQLite's own affinity rules (datatype3.html, 3.1)
    with DATE and DATETIME apart, as BIRD's dumps keep them: INTEGER, TEXT, REAL, DATE,
    DATETIME or BLOB. None for a column without a type and for NUMERIC affinity (NUMERIC,
    DECIMAL, BOOLEAN, ...), whose values SQLite stores as integer, real or text alike; such a
    column is loaded as text and reported."""
    t = declared.upper().strip()
    if t in ("DATE", "DATETIME"):
        return t
    if "INT" in t:
        return "INTEGER"
    if any(x in t for x in ("CHAR", "CLOB", "TEXT")):
        return "TEXT"
    if "BLOB" in t:
        return "BLOB"
    if any(x in t for x in ("REAL", "FLOA", "DOUB")):
        return "REAL"
    return None


def server_name(engine: str, name: str, table: bool) -> str:
    if engine == "postgresql" and (table or SIMPLE.match(name)):
        return name.lower()
    return name


def quote(engine: str, name: str) -> str:
    if engine == "mysql":
        return "`" + name.replace("`", "``") + "`"
    return '"' + name.replace('"', '""') + '"'


def read_sqlite(path: Path) -> list[dict[str, Any]]:
    conn = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    tables = []
    names = [r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table' "
                                        "AND name NOT LIKE 'sqlite_%' ORDER BY name")]
    for name in names:
        q = '"' + name.replace('"', '""') + '"'
        columns = [{"name": r[1], "type": (r[2] or "").upper(), "notnull": bool(r[3]), "pk": r[5]}
                   for r in conn.execute(f"PRAGMA table_info({q})")]
        fks: dict[int, dict[str, Any]] = {}
        for fid, seq, target, src, dst, *_ in conn.execute(f"PRAGMA foreign_key_list({q})"):
            fk = fks.setdefault(fid, {"target": target, "src": [], "dst": []})
            fk["src"].append(src)
            fk["dst"].append(dst)
        indexes = []
        for _, iname, unique, origin, _partial in conn.execute(f"PRAGMA index_list({q})"):
            if origin == "c":  # created by CREATE INDEX; key and UNIQUE constraints are part of the table
                cols = [r[2] for r in conn.execute(f"PRAGMA index_info(\"{iname}\")")]
                indexes.append({"name": iname, "unique": bool(unique), "columns": cols})
        tables.append({"name": name, "columns": columns, "fks": list(fks.values()), "indexes": indexes,
                       "rows": conn.execute(f"SELECT * FROM {q}")})
    return tables


def key_columns(tables: list[dict[str, Any]]) -> set[tuple[str, str]]:
    """(table, column) pairs that are part of a key, a foreign key (either side) or an index."""
    keys = set()
    for t in tables:
        keys |= {(t["name"], c["name"]) for c in t["columns"] if c["pk"]}
        for fk in t["fks"]:
            keys |= {(t["name"], c) for c in fk["src"]}
            target = next((x for x in tables if x["name"].lower() == fk["target"].lower()), None)
            if target:
                dst = fk["dst"] if all(fk["dst"]) else [c["name"] for c in target["columns"] if c["pk"]]
                keys |= {(target["name"], c) for c in dst}
        for ix in t["indexes"]:
            keys |= {(t["name"], c) for c in ix["columns"]}
    return keys


def connect(engine: str, namespace: str | None):
    if engine == "mysql":
        import pymysql
        return pymysql.connect(host="127.0.0.1", port=PORTS[engine], user="root",
                               password=os.environ["MYSQL_ROOT_PASSWORD"], database=namespace,
                               charset="utf8mb4", autocommit=True)
    import psycopg
    return psycopg.connect(host="127.0.0.1", port=PORTS[engine], user="postgres",
                           password=os.environ["POSTGRES_PASSWORD"], dbname="BIRD", autocommit=True)


def load(engine: str, namespace: str, path: Path) -> list[str]:
    tables = read_sqlite(path)
    keys = key_columns(tables)
    notes: list[str] = []
    conn = connect(engine, None)
    cur = conn.cursor()
    ns = quote(engine, namespace)
    if engine == "mysql":
        cur.execute(f"DROP DATABASE IF EXISTS {ns}")
        cur.execute(f"CREATE DATABASE {ns} CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci")
        cur.execute(f"USE {ns}")
        cur.execute("SET SESSION sql_mode = 'STRICT_ALL_TABLES,NO_ENGINE_SUBSTITUTION'")
        cur.execute("SET SESSION foreign_key_checks = 0")
        prefix = ""
    else:
        cur.execute(f"DROP SCHEMA IF EXISTS {ns} CASCADE")
        cur.execute(f"CREATE SCHEMA {ns}")
        cur.execute("SET TIME ZONE 'UTC'")
        prefix = ns + "."
    placeholder = "%s"
    for t in tables:
        tname = quote(engine, server_name(engine, t["name"], True))
        defs = []
        for c in t["columns"]:
            base = type_class(c["type"])
            if base is None:
                base = "TEXT"
                notes.append(f"{t['name']}.{c['name']}: declared type {c['type']!r} loaded as text")
            sql_type = TYPES[engine][base]
            if engine == "mysql" and base == "TEXT" and (t["name"], c["name"]) in keys:
                sql_type = "varchar(256)"
            defs.append(f"{quote(engine, server_name(engine, c['name'], False))} {sql_type}"
                        + (" NOT NULL" if c["notnull"] else ""))
        pk = [c["name"] for c in sorted(t["columns"], key=lambda c: c["pk"]) if c["pk"]]
        if pk:
            defs.append("PRIMARY KEY (" + ", ".join(quote(engine, server_name(engine, c, False)) for c in pk) + ")")
        cur.execute(f"CREATE TABLE {prefix}{tname} ({', '.join(defs)})")
        cols = ", ".join(quote(engine, server_name(engine, c["name"], False)) for c in t["columns"])
        insert = f"INSERT INTO {prefix}{tname} ({cols}) VALUES ({', '.join([placeholder] * len(t['columns']))})"
        rows = t["rows"]
        count = 0
        while True:
            batch = rows.fetchmany(BATCH)
            if not batch:
                break
            cur.executemany(insert, batch)
            count += len(batch)
        t["count"] = count
    for t in tables:
        tname = quote(engine, server_name(engine, t["name"], True))
        for ix in t["indexes"]:
            cols = ", ".join(quote(engine, server_name(engine, c, False)) for c in ix["columns"])
            iname = quote(engine, (server_name(engine, ix["name"], True))[:60])
            cur.execute(f"CREATE {'UNIQUE ' if ix['unique'] else ''}INDEX {iname} ON {prefix}{tname} ({cols})")
        for i, fk in enumerate(t["fks"]):
            target = next((x for x in tables if x["name"].lower() == fk["target"].lower()), None)
            if target is None:
                notes.append(f"{t['name']}: foreign key to missing table {fk['target']} left out")
                continue
            dst = fk["dst"] if all(fk["dst"]) else [c["name"] for c in target["columns"] if c["pk"]]
            src_sql = ", ".join(quote(engine, server_name(engine, c, False)) for c in fk["src"])
            dst_sql = ", ".join(quote(engine, server_name(engine, c, False)) for c in dst)
            cname = quote(engine, f"fk_{server_name(engine, t['name'], True)}_{i}"[:60])
            sql = (f"ALTER TABLE {prefix}{tname} ADD CONSTRAINT {cname} FOREIGN KEY ({src_sql}) "
                   f"REFERENCES {prefix}{quote(engine, server_name(engine, target['name'], True))} ({dst_sql})")
            try:
                if engine == "mysql":
                    cur.execute("SET SESSION foreign_key_checks = 1")
                cur.execute(sql)
            except Exception as exc:  # violated by the data or no key on the target: not enforced
                notes.append(f"{t['name']}({', '.join(fk['src'])}) -> {target['name']}({', '.join(dst)}): "
                             f"foreign key left out ({type(exc).__name__}: {str(exc).splitlines()[0][:120]})")
            finally:
                if engine == "mysql":
                    cur.execute("SET SESSION foreign_key_checks = 0")
    for t in tables:
        tname = quote(engine, server_name(engine, t["name"], True))
        cur.execute(f"SELECT COUNT(*) FROM {prefix}{tname}")
        server_count = cur.fetchone()[0]
        if server_count != t["count"]:
            raise SystemExit(f"{t['name']}: {t['count']} rows read, {server_count} on the server")
    conn.close()
    return [f"{len(tables)} tables, {sum(t['count'] for t in tables)} rows"] + notes


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--engine", choices=sorted(PORTS), required=True)
    parser.add_argument("--namespace", required=True, help="MySQL database / PostgreSQL schema")
    parser.add_argument("sqlite", type=Path)
    args = parser.parse_args()
    if not SIMPLE.match(args.namespace):
        parser.error("the namespace must be a simple identifier")
    for line in load(args.engine, args.namespace, args.sqlite):
        print(f"{args.engine} {args.namespace}: {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
