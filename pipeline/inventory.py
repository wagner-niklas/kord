"""Snapshot, Structure and Profile states: read-only inspection of the database, no model calls.

The database is an Engine (pipeline/engines.py): a SQLite file or a namespace on a MySQL or
PostgreSQL server. SQL text is written in the dialect active for the build (engines.activate)."""
from __future__ import annotations

import re
import sqlite3
import time
from pathlib import Path
from typing import Any

from pipeline.config import Limits, sha256_file
from pipeline.engines import Engine, QueryFailed, QueryTimeout, active  # noqa: F401 (re-exported)

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
DATETIME_RE = re.compile(r"^\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}(:\d{2}(\.\d+)?)?$")
SLASH_DATE_RE = re.compile(r"^(\d{1,2})/(\d{1,2})/(\d{2}|\d{4})$")
DOT_DATE_RE = re.compile(r"^\d{1,2}\.\d{1,2}\.\d{4}$")
YMD_SLASH_RE = re.compile(r"^\d{4}/\d{1,2}/\d{1,2}$")
NUMBER_TEXT_RE = re.compile(r"^-?(\d{1,3}(,\d{3})+|\d+)(\.\d+)?$")


def stored_pattern(values: list[str]) -> tuple[str | None, str | None]:
    """(date format, number-as-text note) that every checked value follows, else None."""
    if not values:
        return None, None
    if all(DATE_RE.match(v) for v in values):
        return "YYYY-MM-DD", None
    if all(DATETIME_RE.match(v) for v in values):
        return "YYYY-MM-DD hh:mm[:ss]", None
    slash = [SLASH_DATE_RE.match(v) for v in values]
    if all(slash):
        year = "YY" if all(len(m.group(3)) == 2 for m in slash) else \
            "YYYY" if all(len(m.group(3)) == 4 for m in slash) else "YY or YYYY"
        first_day = any(int(m.group(1)) > 12 for m in slash)
        second_day = any(int(m.group(2)) > 12 for m in slash)
        if second_day and not first_day:
            return f"M/D/{year}", None
        if first_day and not second_day:
            return f"D/M/{year}", None
        return f"M/D/{year} or D/M/{year} (ambiguous)", None
    if all(DOT_DATE_RE.match(v) for v in values):
        return "D.M.YYYY", None
    if all(YMD_SLASH_RE.match(v) for v in values):
        return "YYYY/M/D", None
    if all(NUMBER_TEXT_RE.match(v) for v in values):
        if any("," in v for v in values):
            return None, "number stored as text with ',' as thousands separator"
        return None, "number stored as text"
    return None, None


SHAPE_DISTINCT_LIMIT = 50_000   # distinct values read to count shapes; more are not measured


def value_shape(value: str) -> str:
    """The form of a text value: each run of digits becomes 9, each run of letters a."""
    return re.sub(r"[A-Za-z]+", "a", re.sub(r"[0-9]+", "9", value))


def value_shapes(counts: list[tuple[Any, int]]) -> dict[str, Any] | None:
    """The forms of a text column that is neither a date nor a number, from all its distinct
    values with their row counts: at most four forms that cover 95% of the rows, each with
    digits and at least one without letters. Each form is named by its most frequent value
    (then the smallest). None if the column has no such forms. formula_1 `results.time` keeps
    the winner's time as `1:31:18.555` and the others' gap as `+19.570`; thrombosis
    `Laboratory.RF` keeps `<40` beside `32`; both compare as text."""
    rows = sum(n for _, n in counts)
    by: dict[str, int] = {}
    example: dict[str, tuple[int, str]] = {}
    for v, n in counts:
        text = str(v).strip()
        if not text:
            continue
        shape = value_shape(text)
        by[shape] = by.get(shape, 0) + n
        if shape not in example or (-n, text) < (-example[shape][0], example[shape][1]):
            example[shape] = (n, text)
    top = sorted(by.items(), key=lambda sn: (-sn[1], sn[0]))[:4]
    if not rows or not top or sum(n for _, n in top) < 0.95 * rows:
        return None
    if not all(any(ch == "9" for ch in shape) for shape, _ in top) or \
            all(re.search(r"a", shape) for shape, _ in top):
        return None
    return {"forms": [[example[shape][1], n] for shape, n in top], "rows": rows}


def quote_ident(name: str) -> str:
    """An identifier quoted for the active dialect (SQLite and PostgreSQL: "name", MySQL: `name`)."""
    return active().quote(name)


def connect_ro(path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    conn.execute("PRAGMA query_only = ON")
    return conn


class TimedQuery:
    """Runs one statement with a wall-clock limit: an Engine's own limit, or for a plain SQLite
    connection the SQLite progress handler."""

    def __init__(self, conn: Any, seconds: float):
        self.conn, self.seconds = conn, seconds

    def __call__(self, sql: str, params: tuple = ()) -> list[tuple]:
        if isinstance(self.conn, Engine):
            return self.conn.timed(sql, params, self.seconds)
        deadline = time.monotonic() + self.seconds
        self.conn.set_progress_handler(lambda: 1 if time.monotonic() > deadline else 0, 10_000)
        try:
            return self.conn.execute(sql, params).fetchall()
        except sqlite3.OperationalError as exc:
            if "interrupted" in str(exc):
                raise QueryTimeout(sql[:120]) from None
            raise
        finally:
            self.conn.set_progress_handler(None, 0)


# --- Column profile measurement ------------------------------------------------------------
# The statements that measure one column, with the identifier placeholders {column} and
# {table}; {table} is the measured population, the table or its sample. They are published
# unchanged, with LIMIT filled from the limits, as the profile template
# kordp:column-profile-<dialect> of the profile vocabulary (render.py checks that both agree).
# The statements are the same in every dialect; only the identifier quoting differs.
COLUMN_PROFILE_SQL = active().column_profile_sql()


def column_profile_template(top_values: int) -> str:
    """The published template text: the statements above, separated by ';' and a line break."""
    return ";\n".join(s.replace("{top}", str(top_values)) for s in active().column_profile_sql())


# --- Snapshot -------------------------------------------------------------------------

def snapshot(db_path: Path) -> dict[str, Any]:
    return {"path": str(db_path), "file": db_path.name, "sha256": sha256_file(db_path),
            "bytes": db_path.stat().st_size, "sqliteVersion": sqlite3.sqlite_version}


# --- Structure ------------------------------------------------------------------------

def affinity(declared: str) -> str:
    """SQLite type affinity rules (https://www.sqlite.org/datatype3.html#type_affinity)."""
    t = (declared or "").upper()
    if "INT" in t:
        return "INTEGER"
    if any(x in t for x in ("CHAR", "CLOB", "TEXT")):
        return "TEXT"
    if t == "" or "BLOB" in t:
        return "BLOB"
    if any(x in t for x in ("REAL", "FLOA", "DOUB")):
        return "REAL"
    return "NUMERIC"


XSD_FOR_AFFINITY = {"INTEGER": "xsd:integer", "TEXT": "xsd:string", "REAL": "xsd:double",
                    "NUMERIC": "xsd:decimal", "BLOB": "xsd:base64Binary"}


def xsd_datatype(col: dict[str, Any]) -> str:
    """The XSD datatype of a column's values. A declared date or time type names its datatype
    (DATE, DATETIME, TIMESTAMP, TIME, YEAR, in every dialect); other types follow their affinity.
    SQLite gives DATE and DATETIME NUMERIC affinity, which says how SQLite stores and compares
    them, not that their values are decimal numbers."""
    t = (col.get("sqlType") or "").upper()
    if "TIMESTAMP" in t or "DATETIME" in t:
        return "xsd:dateTime"
    if re.match(r"DATE\b", t):
        return "xsd:date"
    if re.match(r"TIME\b", t):
        return "xsd:time"
    if t == "YEAR":
        return "xsd:gYear"
    return XSD_FOR_AFFINITY[col["affinity"]]


def date_like(info: dict[str, Any]) -> str | None:
    """What makes a profiled column a date or time: the date format of its stored text, or its
    declared date or time type on a server (whose values are typed, not text)."""
    return info.get("format") or info.get("temporalType")


def structure(conn: Any) -> dict[str, Any]:
    """Tables, columns, keys and views from the catalog of the database."""
    if isinstance(conn, Engine):
        return conn.structure()
    return sqlite_structure(conn)


def sqlite_structure(conn: sqlite3.Connection) -> dict[str, Any]:
    tables: list[dict[str, Any]] = []
    rows = conn.execute("SELECT name, sql FROM sqlite_master WHERE type='table' "
                        "AND name NOT LIKE 'sqlite_%' ORDER BY name").fetchall()
    views = [r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='view' ORDER BY name")]
    for name, sql in rows:
        q = quote_ident(name)
        without_rowid = bool(re.search(r"WITHOUT\s+ROWID", sql or "", re.I))
        cols = []
        pk_cols = []
        for cid, cname, ctype, notnull, default, pk in conn.execute(f"PRAGMA table_info({q})"):
            cols.append({"name": cname, "position": cid + 1, "sqlType": ctype or "",
                         "affinity": affinity(ctype), "declaredNotNull": bool(notnull),
                         "default": default, "pkPosition": pk or None})
            if pk:
                pk_cols.append((pk, cname))
        pk = [c for _, c in sorted(pk_cols)]
        integer_pk = (len(pk) == 1 and not without_rowid and
                      next(c for c in cols if c["name"] == pk[0])["sqlType"].strip().upper() == "INTEGER")
        unique_keys = []
        for _, iname, unique, origin, partial in conn.execute(f"PRAGMA index_list({q})"):
            if unique and not partial and origin in ("u", "c"):
                key = [r[2] for r in conn.execute(f"PRAGMA index_info({quote_ident(iname)})")]
                if key and key != pk:
                    unique_keys.append(key)
        fks: dict[int, dict[str, Any]] = {}
        for fid, seq, target, src, dst, *_ in conn.execute(f"PRAGMA foreign_key_list({q})"):
            entry = fks.setdefault(fid, {"target": target, "pairs": []})
            entry["pairs"].append((seq, src, dst))
        foreign_keys = []
        for entry in fks.values():
            pairs = sorted(entry["pairs"])
            foreign_keys.append({"targetTable": entry["target"],
                                 "sourceColumns": [p[1] for p in pairs],
                                 "targetColumns": [p[2] for p in pairs]})  # None -> target PK
        for c in cols:
            c["provenNotNull"] = proven_not_null(c, pk, integer_pk, without_rowid)
        tables.append({"name": name, "ddl": sql or "", "withoutRowid": without_rowid, "columns": cols,
                       "primaryKey": pk, "integerPrimaryKey": integer_pk, "uniqueKeys": unique_keys,
                       "foreignKeys": foreign_keys})
    # resolve FK targets that reference the implicit primary key
    by_name = {t["name"].lower(): t for t in tables}
    for t in tables:
        for fk in t["foreignKeys"]:
            target = by_name.get(fk["targetTable"].lower())
            fk["targetResolved"] = target is not None
            if target and any(c is None for c in fk["targetColumns"]):
                fk["targetColumns"] = list(target["primaryKey"])
            if target:
                fk["targetTable"] = target["name"]
    return {"tables": tables, "views": views}


def proven_not_null(col: dict[str, Any], pk: list[str], integer_pk: bool, without_rowid: bool) -> bool:
    """Which declarations prove that a column has no NULL (docs/METHOD.md §7).
    A PRIMARY KEY of an ordinary table and UNIQUE do not."""
    if col["declaredNotNull"]:
        return True
    if col["name"] in pk and (without_rowid or (integer_pk and len(pk) == 1)):
        return True
    return False


def proven_unique(table: dict[str, Any], columns: list[str]) -> bool:
    """Uniqueness of the non-NULL values of exactly these columns, from declarations."""
    if columns == table["primaryKey"]:
        return True
    return any(sorted(k) == sorted(columns) for k in table["uniqueKeys"])


# --- Profile --------------------------------------------------------------------------

def _typed(value: Any) -> Any:
    if isinstance(value, bytes):
        return f"<{len(value)} bytes>"
    return value


def _shorten(value: Any, limit: int) -> Any:
    if isinstance(value, str) and len(value) > limit:
        return value[:limit] + " …[shortened]"
    return value


def profile_table(conn: Any, table: dict[str, Any], limits: Limits) -> dict[str, Any]:
    run = TimedQuery(conn, limits.query_seconds)
    q = quote_ident(table["name"])
    out: dict[str, Any] = {"table": table["name"], "columns": {}, "inconclusive": []}
    try:
        out["rowCount"] = run(f"SELECT COUNT(*) FROM {q}")[0][0]
    except QueryTimeout:
        out["rowCount"] = None
        out["inconclusive"].append("rowCount")
        return out
    n = out["rowCount"]
    sampled = n > limits.full_count_row_limit and not table["withoutRowid"]
    if sampled:
        k = max(limits.sample_every_k_min, n // limits.sample_target_rows)
        source, method = active().sample(q, k, table)
        out["sample"] = {"method": method, "every": k}
    else:
        source = q
    out["sampled"] = sampled
    for col in table["columns"]:
        c = active().exact(quote_ident(col["name"]), col)
        info: dict[str, Any] = {"sampled": sampled}
        try:
            sql = [q.format(column=c, table=source, top=limits.top_values) for q in active().column_profile_sql()]
            pop, nulls, distinct = run(sql[0])[0]
            info.update({"populationSize": pop, "nullCount": nulls, "distinctCount": distinct})
            if col.get("nativeType") == "binary":
                # binary values have no order or readable frequent values (PostgreSQL has no
                # MIN or MAX for bytea)
                info["minValue"] = info["maxValue"] = None
                info["frequentValues"] = []
            else:
                mn, mx = run(sql[1])[0]
                info["minValue"], info["maxValue"] = _typed(mn), _typed(mx)
                top = run(sql[2])
                info["frequentValues"] = [[_typed(v), cnt] for v, cnt in top]
            if col.get("nativeType") == "temporal":
                info["temporalType"] = f"declared {col['sqlType']} type; values as ISO 8601 text"
            # stored formats are read off text values; a server's date, time and number types
            # are typed values, not text (their values arrive as ISO text, see engines._value)
            if col["affinity"] in ("TEXT", "NUMERIC", "BLOB") and pop - nulls > 0 \
                    and col.get("nativeType", "text") == "text":
                rows = run(sql[3])
                vals = [r[0] for r in rows]
                if all(isinstance(v, str) for v in vals):  # stored as text
                    date_format, number_text = stored_pattern([v.strip() for v in vals])
                    if date_format:
                        info["format"] = f"{date_format}; in the first {len(vals)} non-NULL values"
                    if number_text:
                        info["storedAs"] = f"{number_text}; in the first {len(vals)} non-NULL values"
                    if not date_format and not number_text and distinct <= SHAPE_DISTINCT_LIMIT:
                        # counted over all distinct values, so that every dialect measures the same
                        # (the first values above come in the engine's row order)
                        try:
                            shapes = value_shapes(run(f"SELECT {c}, COUNT(*) FROM {source} "
                                                      f"WHERE {c} IS NOT NULL GROUP BY {c}"))
                        except QueryTimeout:
                            shapes = None
                        if shapes:
                            info["shapes"] = shapes
                    if distinct > 1:
                        # the same value in several spellings: fewer distinct values remain once ASCII
                        # case and surrounding spaces are ignored. Not measured in time: left out.
                        try:
                            info["foldedDistinctCount"] = run(sql[4])[0][0]
                        except QueryTimeout:
                            pass
            if col.get("collation") and pop - nulls > 0:
                # MySQL compares with the column's collation: =, IN, GROUP BY and DISTINCT treat
                # stored spellings that differ only in case or accents as one value
                plain = quote_ident(col["name"])
                try:
                    info["collationDistinctCount"] = run(f"SELECT COUNT(DISTINCT {plain}) FROM {source} "
                                                         f"WHERE {plain} IS NOT NULL")[0][0]
                    info["collation"] = col["collation"]
                except QueryTimeout:
                    pass
        except QueryTimeout:
            info["inconclusive"] = True
            out["inconclusive"].append(col["name"])
        out["columns"][col["name"]] = info
    try:
        if isinstance(conn, Engine):
            names, fetched = conn.rows(f"SELECT * FROM {q} LIMIT {limits.sample_rows}", limits.sample_rows)
        else:
            cur = conn.execute(f"SELECT * FROM {q} LIMIT {limits.sample_rows}")
            names, fetched = [d[0] for d in cur.description], cur.fetchall()
        out["sampleRows"] = [{k: _shorten(_typed(v), limits.value_chars) for k, v in zip(names, r)}
                             for r in fetched]
    except Exception:  # sqlite3.Error, or a server's error
        out["sampleRows"] = []
    return out


def column_uniqueness(conn: Any, table: dict[str, Any], column: str,
                      limits: Limits) -> dict[str, Any]:
    """Full count of uniqueness and NULLs for a join target. Never sampled: a sample can
    hide duplicates. A found duplicate is a definitive counterexample."""
    col = next((c for c in table["columns"] if c["name"] == column), None)
    if proven_unique(table, [column]):
        result: dict[str, Any] = {"unique": True, "basis": "declared"}
        if col is not None and col["provenNotNull"]:
            result["nullCount"] = 0
            return result
    else:
        result = {}
    run = TimedQuery(conn, limits.query_seconds)
    q, c = quote_ident(table["name"]), quote_ident(column)
    try:
        if "unique" not in result:
            # the duplicate with the most rows, then the smallest: the same example in every run
            dup = run(f"SELECT {c}, COUNT(*) FROM {q} WHERE {c} IS NOT NULL GROUP BY {c} HAVING COUNT(*) > 1 "
                      f"ORDER BY COUNT(*) DESC, MIN({active().order_key(c, col)}) LIMIT 1")
            result.update({"unique": not dup, "basis": "full-count"})
            if dup:
                result["counterexample"] = {"kind": "duplicate", "value": _typed(dup[0][0]), "count": dup[0][1]}
        result["nullCount"] = run(f"SELECT COUNT(*) - COUNT({c}) FROM {q}")[0][0]
    except QueryTimeout:
        result.setdefault("unique", None)
        result["basis"] = result.get("basis", "inconclusive")
        result["inconclusive"] = True
    return result
