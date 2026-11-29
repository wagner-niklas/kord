"""SQL dialects and database engines: SQLite files, MySQL and PostgreSQL servers.

A Dialect holds the SQL text the builder writes: identifier quoting, casts, the column profile
statements and the few constructs that differ between SQLite, MySQL and PostgreSQL. The SQLite
dialect returns exactly the text the builder used before dialects existed, so SQLite bundles do
not change. The dialect of the database being built is active for the whole build of that
database (activate()); quote_ident and the other builders of SQL text read it from there, so a
statement is always written in the dialect of the engine that runs it.

An Engine is one database opened read-only: a SQLite file, or a namespace (MySQL database,
PostgreSQL schema) on a server, optionally restricted to the tables of one BIRD database when
several share a namespace (BIRD's Mini-Dev dumps keep all 11 databases in one). It runs one
statement under a time limit, reads the catalog into the structure the builder uses and
describes itself for the snapshot. Server values are returned in the forms SQLite returns:
integers and floats instead of decimals, ISO text instead of date and time objects."""
from __future__ import annotations

import contextlib
import contextvars
import datetime as _dt
import decimal
import hashlib
import json
import re
import sqlite3
import time
from pathlib import Path
from typing import Any, Iterator
from urllib.parse import unquote, urlsplit


class QueryTimeout(Exception):
    """A statement did not finish in time; its result is unknown."""


class QueryFailed(QueryTimeout):
    """A server rejected a statement that SQLite would run (e.g. comparing a text column with a
    number in PostgreSQL). Its result is unknown, as after a timeout."""


# --- dialects ---------------------------------------------------------------------------------

class Dialect:
    key = "sqlite"
    name = "SQLite"

    def quote(self, name: str) -> str:
        return '"' + name.replace('"', '""') + '"'

    def cast_text(self, expr: str) -> str:
        return f"CAST({expr} AS TEXT)"

    def cast_real(self, expr: str) -> str:
        return f"CAST({expr} AS REAL)"

    def cast_integer(self, expr: str) -> str:
        return f"CAST({expr} AS INTEGER)"

    def count_true(self, condition: str) -> str:
        """Number of rows for which a condition holds (NULL counts as false), as a float."""
        return f"TOTAL({condition})"

    def distinct_from(self, a: str, b: str) -> str:
        """a and b differ, NULL being a value of its own."""
        return f"{a} IS NOT {b}"

    def literal(self, text: str) -> str:
        """A string literal that the dialect reads back as exactly `text`. SQLite and PostgreSQL
        (standard_conforming_strings) only double the quote; MySQL also reads a backslash as an
        escape, so it is doubled there."""
        return "'" + text.replace("'", "''") + "'"

    def glob(self, expr: str, pattern: str) -> str:
        """expr matches a GLOB pattern made of literal characters and [..] classes."""
        return f"{expr} GLOB {self.literal(pattern)}"

    def greatest(self, a: str, b: str) -> str:
        return f"MAX({a}, {b})"

    def derived(self, select: str) -> str:
        """A subquery used as a table."""
        return f"({select})"

    def exact(self, expr: str, column: dict[str, Any] | None = None) -> str:
        """expr compared, grouped and counted by its stored characters. SQLite and PostgreSQL
        compare text that way already; MySQL's default collation ignores case and accents."""
        return expr

    def order_key(self, expr: str, column: dict[str, Any] | None = None) -> str:
        """expr as an ORDER BY key that sorts text by its stored characters (code points), so
        that an example picked as "the first" is the same value in every dialect."""
        return expr

    def sample_source(self, table: str, every: int, table_info: dict[str, Any]) -> tuple[str, str]:
        """(a subquery that holds about every k-th row of a large table, method), deterministic;
        used as a table by profiling and by the join measurement."""
        return f"(SELECT * FROM {table} WHERE rowid % {every} = 0)", f"every {every}-th rowid"

    def sample(self, table: str, every: int, table_info: dict[str, Any]) -> tuple[str, str]:
        """(population SQL, method) for profiling about every k-th row of a large table: the
        sample as a derived table (named where the dialect needs a name)."""
        return self.sample_source(table, every, table_info)

    def column_profile_sql(self) -> tuple[str, ...]:
        return (
            "SELECT COUNT(*), COUNT(*)-COUNT({column}), COUNT(DISTINCT {column}) FROM {table}",
            "SELECT MIN({column}), MAX({column}) FROM {table} WHERE {column} IS NOT NULL",
            "SELECT {column}, COUNT(*) AS n FROM {table} WHERE {column} IS NOT NULL GROUP BY {column} ORDER BY n DESC, {column} LIMIT {top}",
            "SELECT {column} FROM {table} WHERE {column} IS NOT NULL LIMIT 1000",
            "SELECT COUNT(DISTINCT LOWER(TRIM({column}))) FROM {table} WHERE {column} IS NOT NULL",
        )

    # how the dialect treats numbers written as text (decide.stored_numbers, numeric_text_conversion)
    def number_test(self, expr: str) -> str:
        """expr is a number, or a text that the dialect's numeric cast reads in full as one number."""
        return f"ssq_is_number({expr})"

    def text_number(self, expr: str, column: dict[str, Any] | None) -> str:
        """expr is stored as text and reads in full as a number."""
        return f"typeof({expr}) = 'text' AND ssq_is_number({expr})"

    def numeric_text(self, expr: str) -> str:
        """expr, a text, is one plain decimal number: an optional sign, digits and at most one
        decimal point (`12`, `-0.5`, `.5`), the same in every dialect (_PLAIN_NUMBER_REGEX), in pure
        SQL so that the published SQL runs anywhere. SQLite has no regular expressions: only
        digits, point and sign; a digit; no sign after the first character; one point at most."""
        t = f"TRIM({expr})"
        return (f"({t} NOT GLOB '*[^0-9.+-]*' AND {t} GLOB '*[0-9]*' AND SUBSTR({t}, 2) NOT GLOB '*[+-]*' "
                f"AND {t} NOT GLOB '*.*.*')")

    text_comparison = "does not compare those by size against a number"
    cast_rejects = ("CAST(... AS REAL) does not reject them (SQLite reads a value without a leading number "
                    "as 0)")
    numeric_cast_label = "CAST(... AS REAL)"

    @property
    def template_suffix(self) -> str:
        return self.key

    def catalog_locator(self, table: str) -> str:
        """Where a table's CREATE statement was read (locator of its schema passage)."""
        return f"sqlite_master#{table}"


class MySQLDialect(Dialect):
    key = "mysql"
    name = "MySQL"

    def quote(self, name: str) -> str:
        return "`" + name.replace("`", "``") + "`"

    def literal(self, text: str) -> str:
        return "'" + text.replace("\\", "\\\\").replace("'", "''") + "'"

    def cast_text(self, expr: str) -> str:
        """Text of the value, compared by its characters (see exact)."""
        return f"CAST({expr} AS CHAR CHARACTER SET utf8mb4) COLLATE utf8mb4_0900_bin"

    def exact(self, expr: str, column: dict[str, Any] | None = None) -> str:
        """The default collation utf8mb4_0900_ai_ci treats 'Paris', 'paris' and 'Pàris' as one
        value; a text column is profiled and checked under utf8mb4_0900_bin instead, which
        compares the stored characters and, unlike utf8mb4_bin (a PAD SPACE collation), also
        trailing spaces, so that every stored spelling counts apart, as in SQLite."""
        if column is not None and column.get("nativeType") != "text":
            return expr
        return f"{expr} COLLATE utf8mb4_0900_bin"

    def order_key(self, expr: str, column: dict[str, Any] | None = None) -> str:
        return self.exact(expr, column)

    def cast_real(self, expr: str) -> str:
        return f"CAST({expr} AS DOUBLE)"

    def cast_integer(self, expr: str) -> str:
        return f"CAST({expr} AS SIGNED)"

    def count_true(self, condition: str) -> str:
        return f"COALESCE(SUM(CASE WHEN {condition} THEN 1 ELSE 0 END), 0)"

    def distinct_from(self, a: str, b: str) -> str:
        return f"NOT ({a} <=> {b})"

    def glob(self, expr: str, pattern: str) -> str:
        return f"REGEXP_LIKE({expr}, {self.literal(_glob_to_regex(pattern))}, 'c')"

    def greatest(self, a: str, b: str) -> str:
        return f"GREATEST({a}, {b})"

    def derived(self, select: str) -> str:
        return f"({select}) AS kord_derived"

    def sample_source(self, table: str, every: int, table_info: dict[str, Any]) -> tuple[str, str]:
        key = table_info.get("primaryKey") or []
        column = next((c for c in table_info.get("columns", []) if key and c["name"] == key[0]), None)
        if len(key) == 1 and column and column.get("nativeType") == "integer":
            # every k-th key, as SQLite takes every k-th rowid: one indexed condition, no sort
            return (f"(SELECT * FROM {table} WHERE MOD({self.quote(key[0])}, {every}) = 0)",
                    f"every {every}-th value of the integer primary key")
        names = key or [c["name"] for c in table_info.get("columns", [])]
        hashed = f"CRC32(CONCAT_WS('|', {', '.join(self.quote(c) for c in names)}))"
        return (f"(SELECT * FROM {table} WHERE MOD({hashed}, {every}) = 0)",
                f"rows whose CRC-32 of the {'primary key' if key else 'row'} is divisible by {every}")

    def sample(self, table: str, every: int, table_info: dict[str, Any]) -> tuple[str, str]:
        sql, method = self.sample_source(table, every, table_info)
        return f"{sql} AS kord_sample", method

    def number_test(self, expr: str) -> str:
        return f"({expr} REGEXP '{_NUMBER_REGEX}')"

    def text_number(self, expr: str, column: dict[str, Any] | None) -> str:
        if column is not None and column.get("nativeType") != "text":
            return "FALSE"
        return f"({expr} REGEXP '{_NUMBER_REGEX}')"

    def numeric_text(self, expr: str) -> str:
        return f"({expr} REGEXP '{_PLAIN_NUMBER_REGEX}')"

    text_comparison = ("compares them with a number after converting the text to a number, so the direct "
                       "comparison and the numeric cast agree on these values")
    cast_rejects = ("CAST(... AS DOUBLE) does not reject them (MySQL reads a value without a leading number "
                    "as 0, with a warning)")
    numeric_cast_label = "CAST(... AS DOUBLE)"

    def catalog_locator(self, table: str) -> str:
        return f"SHOW CREATE TABLE#{table}"


class PostgreSQLDialect(Dialect):
    key = "postgresql"
    name = "PostgreSQL"

    def order_key(self, expr: str, column: dict[str, Any] | None = None) -> str:
        if column is not None and column.get("nativeType") != "text":
            return expr
        return f'{expr} COLLATE "C"'

    def cast_real(self, expr: str) -> str:
        return f"CAST({expr} AS DOUBLE PRECISION)"

    def cast_integer(self, expr: str) -> str:
        return f"CAST({expr} AS BIGINT)"

    def count_true(self, condition: str) -> str:
        return f"COALESCE(SUM(CASE WHEN {condition} THEN 1 ELSE 0 END), 0)"

    def distinct_from(self, a: str, b: str) -> str:
        return f"{a} IS DISTINCT FROM {b}"

    def glob(self, expr: str, pattern: str) -> str:
        return f"{expr} ~ {self.literal(_glob_to_regex(pattern))}"

    def greatest(self, a: str, b: str) -> str:
        return f"GREATEST({a}, {b})"

    def derived(self, select: str) -> str:
        return f"({select}) AS kord_derived"

    def sample_source(self, table: str, every: int, table_info: dict[str, Any]) -> tuple[str, str]:
        share = 100.0 / every
        return (f"(SELECT * FROM {table} TABLESAMPLE BERNOULLI ({share:.6g}) REPEATABLE (0))",
                f"Bernoulli sample of {share:.6g} % of the rows (seed 0)")

    def sample(self, table: str, every: int, table_info: dict[str, Any]) -> tuple[str, str]:
        sql, method = self.sample_source(table, every, table_info)
        return f"{sql} AS kord_sample", method

    def number_test(self, expr: str) -> str:
        return f"(CAST({expr} AS TEXT) ~ '{_NUMBER_REGEX}')"

    def text_number(self, expr: str, column: dict[str, Any] | None) -> str:
        if column is not None and column.get("nativeType") != "text":
            return "FALSE"
        return f"({expr} ~ '{_NUMBER_REGEX}')"

    def numeric_text(self, expr: str) -> str:
        return f"({expr} ~ '{_PLAIN_NUMBER_REGEX}')"

    text_comparison = ("does not compare a text column with a number at all (the comparison is an error), so "
                       "every comparison by size needs the numeric cast")
    cast_rejects = ("CAST(... AS DOUBLE PRECISION) rejects them: the cast fails with an error on a value that "
                    "is not a number")
    numeric_cast_label = "CAST(... AS DOUBLE PRECISION)"

    def catalog_locator(self, table: str) -> str:
        """The statement is assembled from information_schema.columns and pg_constraint."""
        return f"information_schema.columns#{table}"


# the numbers CAST(... AS REAL) reads in full (decide._NUMBER_TEXT), as a POSIX regular expression
_NUMBER_REGEX = r"^[[:space:]]*[-+]?([0-9]+([.][0-9]*)?|[.][0-9]+)([eE][-+]?[0-9]+)?[[:space:]]*$"


# a plain decimal number as the rule executor reads text (Dialect.numeric_text): no exponent
_PLAIN_NUMBER_REGEX = r"^[[:space:]]*[-+]?([0-9]+([.][0-9]*)?|[.][0-9]+)[[:space:]]*$"


def _glob_to_regex(pattern: str) -> str:
    """The GLOB patterns of the builder use literal characters and bracket classes only. The
    result is a regular expression, not yet a string literal (Dialect.literal quotes it)."""
    out, i = ["^"], 0
    while i < len(pattern):
        ch = pattern[i]
        if ch == "[":
            end = pattern.index("]", i + 1)
            out.append(pattern[i:end + 1])
            i = end + 1
            continue
        if ch == "*":
            out.append(".*")
        elif ch == "?":
            out.append(".")
        else:
            out.append(re.escape(ch) if not ch.isalnum() else ch)
        i += 1
    return "".join(out) + "$"


SQLITE, MYSQL, POSTGRESQL = Dialect(), MySQLDialect(), PostgreSQLDialect()
DIALECTS = {d.key: d for d in (SQLITE, MYSQL, POSTGRESQL)}
_ACTIVE: contextvars.ContextVar[Dialect] = contextvars.ContextVar("kord_dialect", default=SQLITE)


def active() -> Dialect:
    return _ACTIVE.get()


@contextlib.contextmanager
def activate(dialect: Dialect) -> Iterator[Dialect]:
    token = _ACTIVE.set(dialect)
    try:
        yield dialect
    finally:
        _ACTIVE.reset(token)


# --- engines ------------------------------------------------------------------------------------

def _value(value: Any) -> Any:
    """A server value in the form SQLite returns it."""
    if isinstance(value, decimal.Decimal):
        # exact: an integral decimal becomes an int, another one a float only if the float reads
        # back as the same decimal; otherwise the decimal stays (and is written as its text)
        if value == value.to_integral_value():
            return int(value)
        as_float = float(value)
        return as_float if decimal.Decimal(repr(as_float)) == value else value
    if isinstance(value, _dt.datetime):
        return value.isoformat(sep=" ")
    if isinstance(value, (_dt.date, _dt.time)):
        return value.isoformat()
    if isinstance(value, _dt.timedelta):
        return str(value)
    if isinstance(value, memoryview):
        return bytes(value)
    if isinstance(value, bool):
        return int(value)
    return value


def _server_sql(sql: str, params: tuple) -> str:
    """Placeholders '?' outside literals become '%s'; with parameters, '%' is doubled."""
    if not params:
        return sql
    out, quote = [], None
    for ch in sql:
        if quote:
            out.append("%%" if ch == "%" else ch)
            if ch == quote:
                quote = None
            continue
        if ch in "'\"`":
            quote = ch
            out.append(ch)
        elif ch == "?":
            out.append("%s")
        elif ch == "%":
            out.append("%%")
        else:
            out.append(ch)
    return "".join(out)


class Engine:
    dialect: Dialect = SQLITE

    def timed(self, sql: str, params: tuple, seconds: float) -> list[tuple]:
        raise NotImplementedError

    def rows(self, sql: str, n: int) -> tuple[list[str], list[tuple]]:
        """Column names and the first n rows, without a time limit (for LIMIT queries)."""
        raise NotImplementedError

    def structure(self) -> dict[str, Any]:
        raise NotImplementedError

    def snapshot(self) -> dict[str, Any]:
        raise NotImplementedError

    def identity(self) -> str:
        """Content hash of the database, for the Snapshot state's fingerprint."""
        raise NotImplementedError

    def column(self, table: str, column: str) -> dict[str, Any] | None:
        """The catalog entry of a column (with nativeType for a server), None if unknown."""
        return None

    def close(self) -> None:
        raise NotImplementedError


class SQLiteEngine(Engine):
    dialect = SQLITE

    def __init__(self, path: Path):
        self.path = path
        self.conn = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
        self.conn.execute("PRAGMA query_only = ON")

    def create_function(self, *args: Any, **kwargs: Any) -> None:
        self.conn.create_function(*args, **kwargs)

    def timed(self, sql: str, params: tuple, seconds: float) -> list[tuple]:
        deadline = time.monotonic() + seconds
        self.conn.set_progress_handler(lambda: 1 if time.monotonic() > deadline else 0, 10_000)
        try:
            return self.conn.execute(sql, params).fetchall()
        except sqlite3.OperationalError as exc:
            if "interrupted" in str(exc):
                raise QueryTimeout(sql[:120]) from None
            raise
        finally:
            self.conn.set_progress_handler(None, 0)

    def rows(self, sql: str, n: int) -> tuple[list[str], list[tuple]]:
        cur = self.conn.execute(sql)
        return [d[0] for d in cur.description], cur.fetchmany(n)

    def structure(self) -> dict[str, Any]:
        from pipeline.inventory import sqlite_structure
        return sqlite_structure(self.conn)

    def snapshot(self) -> dict[str, Any]:
        from pipeline.config import sha256_file
        return {"path": str(self.path), "file": self.path.name, "sha256": sha256_file(self.path),
                "bytes": self.path.stat().st_size, "sqliteVersion": sqlite3.sqlite_version}

    def identity(self) -> str:
        from pipeline.config import sha256_file
        return sha256_file(self.path)

    def close(self) -> None:
        self.conn.close()


def _native(data_type: str) -> str:
    t = data_type.lower()
    if any(x in t for x in ("char", "text", "enum", "set", "json", "uuid")):
        return "text"
    if "int" in t or t in ("serial", "bigserial"):
        return "integer"
    if any(x in t for x in ("double", "real", "float", "numeric", "decimal")):
        return "real"
    if any(x in t for x in ("date", "time", "year")):
        return "temporal"
    if any(x in t for x in ("blob", "bytea", "binary")):
        return "binary"
    if "bool" in t:
        return "integer"
    return "text"


def reader(database: str) -> str:
    """The server user that may read one BIRD database's tables and nothing else
    (scripts/server_state.py grant). MySQL user names have at most 32 characters."""
    name = f"kord_r_{database.lower()}"
    if len(name) > 32:
        raise ValueError(f"user name {name} is longer than 32 characters")
    return name


class ServerEngine(Engine):
    """One namespace of a MySQL or PostgreSQL server, opened by a user that may only read. With
    `user`, the connection uses that user name (and the URL's password): the reader of one BIRD
    database, whose grants confine every statement to that database's tables."""

    def __init__(self, url: str, namespace: str, tables: list[str] | None = None, label: str = "",
                 user: str | None = None, deterministic: bool = False):
        parts = urlsplit(url)
        if user:
            netloc = f"{user}:{parts.password or ''}@{parts.hostname}:{parts.port}"
            url = parts._replace(netloc=netloc).geturl()
            parts = urlsplit(url)
        self.user = unquote(parts.username or "")
        self.scheme = parts.scheme
        self.dialect = MYSQL if parts.scheme == "mysql" else POSTGRESQL
        self.namespace, self.wanted, self.label = namespace, tables, label
        self.address = f"{parts.scheme}://{parts.hostname}:{parts.port}"
        if self.dialect is MYSQL:
            import pymysql
            self.conn = pymysql.connect(host=parts.hostname, port=parts.port, user=unquote(parts.username or ""),
                                        password=unquote(parts.password or ""), database=namespace,
                                        charset="utf8mb4", autocommit=True)
            self.version = self._one("SELECT VERSION()")
        else:
            import psycopg
            self.conn = psycopg.connect(url, autocommit=True)
            self.conn.execute(f"SET search_path TO {POSTGRESQL.quote(namespace)}")
            self.conn.execute("SET TIME ZONE 'UTC'")
            if deterministic:
                # the builder: a statement without ORDER BY returns its rows in one fixed order
                # (no parallel workers, no scan that joins another scan midway), so a rebuild
                # measures and renders the same; the agent and the scoring keep the defaults
                self.conn.execute("SET max_parallel_workers_per_gather = 0")
                self.conn.execute("SET synchronize_seqscans = off")
            self.version = self._one("SHOW server_version")
        self._tables = self._table_names()

    def _one(self, sql: str, params: tuple = ()) -> Any:
        rows = self._fetch(sql, params)
        return rows[0][0] if rows else None

    def _fetch(self, sql: str, params: tuple = ()) -> list[tuple]:
        cur = self.conn.cursor()
        try:
            cur.execute(sql, params or None)
            return [tuple(_value(v) for v in r) for r in cur.fetchall()]
        finally:
            cur.close()

    def _table_names(self) -> list[str]:
        if self.dialect is MYSQL:
            names = [r[0] for r in self._fetch(
                "SELECT table_name FROM information_schema.tables WHERE table_schema = %s AND table_type = 'BASE TABLE'",
                (self.namespace,))]
        else:
            names = [r[0] for r in self._fetch(
                "SELECT table_name FROM information_schema.tables WHERE table_schema = %s AND table_type = 'BASE TABLE'",
                (self.namespace,))]
        if self.wanted is not None:
            wanted = {w.lower() for w in self.wanted}
            names = [n for n in names if n.lower() in wanted]
        return sorted(names)

    @property
    def missing_tables(self) -> list[str]:
        """Tables of the BIRD database (its description files) that the server does not have."""
        if self.wanted is None:
            return []
        have = {t.lower() for t in self._tables}
        return sorted(w for w in self.wanted if w.lower() not in have)

    def timed(self, sql: str, params: tuple, seconds: float) -> list[tuple]:
        return self._timed(sql, params, seconds, None)[1]

    def timed_raw(self, sql: str, seconds: float) -> list[tuple]:
        """Rows exactly as the driver returns them (decimals stay decimals): for scoring, which
        compares results as BIRD's evaluation does, without any conversion."""
        return self._timed(sql, (), seconds, None, raw=True)[1]

    def execution_seconds(self, sql: str, seconds: float) -> tuple[float, list[tuple]]:
        """(seconds from sending the statement to having all its rows, the rows as the driver
        returns them), for R-VES: setting the time limit and opening the cursor are not timed."""
        import time as _time
        ms = max(1, int(seconds * 1000))
        cur = self.conn.cursor()
        try:
            cur.execute(f"SET SESSION MAX_EXECUTION_TIME = {ms}" if self.dialect is MYSQL
                        else f"SET statement_timeout = {ms}")
            start = _time.perf_counter()
            try:
                cur.execute(sql)
                rows = cur.fetchall() if cur.description else []
            except Exception as exc:
                text = str(exc)
                if ("maximum statement execution time exceeded" in text or "canceling statement due to statement timeout" in text
                        or type(exc).__name__ == "QueryCanceled"):
                    raise QueryTimeout(sql[:120]) from None
                raise QueryFailed(f"{type(exc).__name__}: {text.splitlines()[0][:200]}") from None
            return _time.perf_counter() - start, [tuple(r) for r in rows]
        finally:
            cur.close()

    def rows_timed(self, sql: str, n: int, seconds: float) -> tuple[list[str], list[tuple]]:
        """Column names and at most n rows of one statement, under the time limit (the agent's
        sql tool). n = 0 runs it and reads nothing."""
        return self._timed(sql, (), seconds, n)

    def _timed(self, sql: str, params: tuple, seconds: float, n: int | None,
               raw: bool = False) -> tuple[list[str], list[tuple]]:
        ms = max(1, int(seconds * 1000))
        cur = self.conn.cursor()
        try:
            if self.dialect is MYSQL:
                cur.execute(f"SET SESSION MAX_EXECUTION_TIME = {ms}")
            else:
                cur.execute(f"SET statement_timeout = {ms}")
            try:
                cur.execute(_server_sql(sql, params), params or None)
                names = [d[0] for d in cur.description] if cur.description else []
                if n == 0 or not cur.description:
                    return names, []
                fetched = cur.fetchall() if n is None else cur.fetchmany(n)
                if raw:
                    return names, [tuple(r) for r in fetched]
                return names, [tuple(_value(v) for v in r) for r in fetched]
            except Exception as exc:
                text = str(exc)
                if ("maximum statement execution time exceeded" in text or "canceling statement due to statement timeout" in text
                        or type(exc).__name__ == "QueryCanceled"):
                    raise QueryTimeout(sql[:120]) from None
                raise QueryFailed(f"{type(exc).__name__}: {text.splitlines()[0][:200]}") from None
        finally:
            cur.close()

    def rows(self, sql: str, n: int) -> tuple[list[str], list[tuple]]:
        cur = self.conn.cursor()
        try:
            cur.execute(sql)
            names = [d[0] for d in cur.description]
            return names, [tuple(_value(v) for v in r) for r in cur.fetchmany(n)]
        finally:
            cur.close()

    # -- catalog ------------------------------------------------------------------------------
    def column(self, table: str, column: str) -> dict[str, Any] | None:
        if not hasattr(self, "_struct"):
            self.structure()
        t = next((x for x in self._struct["tables"] if x["name"] == table), None)
        return next((c for c in t["columns"] if c["name"] == column), None) if t else None

    def structure(self) -> dict[str, Any]:
        if hasattr(self, "_struct"):
            return json.loads(json.dumps(self._struct))  # a copy: callers extend it
        tables = [self._table(name) for name in self._tables]
        by_name = {t["name"].lower(): t for t in tables}
        for t in tables:
            for fk in t["foreignKeys"]:
                target = by_name.get(fk["targetTable"].lower())
                fk["targetResolved"] = target is not None
                if target:
                    fk["targetTable"] = target["name"]
        if self.dialect is MYSQL:
            views = [r[0] for r in self._fetch(
                "SELECT table_name FROM information_schema.views WHERE table_schema = %s ORDER BY table_name",
                (self.namespace,))]
        else:
            views = [r[0] for r in self._fetch(
                "SELECT table_name FROM information_schema.views WHERE table_schema = %s ORDER BY table_name",
                (self.namespace,))]
        if self.wanted is not None:
            views = []  # a shared namespace: its views belong to no single database
        self._struct = {"tables": tables, "views": views}
        return json.loads(json.dumps(self._struct))

    def _columns(self, table: str) -> list[dict[str, Any]]:
        if self.dialect is MYSQL:
            rows = self._fetch(
                "SELECT column_name, ordinal_position, column_type, data_type, is_nullable, column_default, collation_name "
                "FROM information_schema.columns WHERE table_schema = %s AND table_name = %s ORDER BY ordinal_position",
                (self.namespace, table))
        else:
            rows = self._fetch(
                "SELECT column_name, ordinal_position, "
                "CASE WHEN character_maximum_length IS NOT NULL THEN data_type || '(' || character_maximum_length || ')' "
                "ELSE data_type END, data_type, is_nullable, column_default, NULL "
                "FROM information_schema.columns WHERE table_schema = %s AND table_name = %s ORDER BY ordinal_position",
                (self.namespace, table))
        from pipeline.inventory import affinity
        out = []
        for name, pos, sql_type, data_type, nullable, default, collation in rows:
            native = _native(data_type)
            # a binary type (PostgreSQL bytea) has BLOB affinity whatever its name says
            col = {"name": name, "position": int(pos), "sqlType": sql_type,
                   "affinity": "BLOB" if native == "binary" else affinity(sql_type),
                   "nativeType": native, "declaredNotNull": nullable == "NO", "default": default,
                   "pkPosition": None}
            if collation:
                col["collation"] = collation   # MySQL: how = compares this column's values
            out.append(col)
        return out

    def _keys(self, table: str) -> tuple[list[str], list[list[str]], list[dict[str, Any]]]:
        """(primary key, other unique keys, foreign keys) in key-column order."""
        if self.dialect is MYSQL:
            stats = self._fetch(
                "SELECT index_name, non_unique, column_name FROM information_schema.statistics "
                "WHERE table_schema = %s AND table_name = %s ORDER BY index_name, seq_in_index",
                (self.namespace, table))
            indexes: dict[str, list[str]] = {}
            unique: set[str] = set()
            for iname, non_unique, col in stats:
                indexes.setdefault(iname, []).append(col)
                if not int(non_unique):
                    unique.add(iname)
            pk = indexes.get("PRIMARY", [])
            uniques = [cols for name, cols in indexes.items() if name in unique and name != "PRIMARY"]
            fk_rows = self._fetch(
                "SELECT constraint_name, column_name, referenced_table_name, referenced_column_name "
                "FROM information_schema.key_column_usage WHERE table_schema = %s AND table_name = %s "
                "AND referenced_table_name IS NOT NULL ORDER BY constraint_name, ordinal_position",
                (self.namespace, table))
        else:
            rel = f"{POSTGRESQL.quote(self.namespace)}.{POSTGRESQL.quote(table)}"
            cons = self._fetch(
                "SELECT c.conname, c.contype, "
                "ARRAY(SELECT a.attname FROM unnest(c.conkey) WITH ORDINALITY k(n, i) "
                "      JOIN pg_attribute a ON a.attrelid = c.conrelid AND a.attnum = k.n ORDER BY k.i) "
                "FROM pg_constraint c WHERE c.conrelid = %s::regclass AND c.contype IN ('p', 'u') ORDER BY c.conname",
                (rel,))
            pk = next((list(cols) for _, kind, cols in cons if kind == "p"), [])
            uniques = [list(cols) for _, kind, cols in cons if kind == "u"]
            uniques += [list(r[0]) for r in self._fetch(
                "SELECT ARRAY(SELECT a.attname FROM unnest(i.indkey) WITH ORDINALITY k(n, o) "
                "             JOIN pg_attribute a ON a.attrelid = i.indrelid AND a.attnum = k.n ORDER BY k.o) "
                "FROM pg_index i WHERE i.indrelid = %s::regclass AND i.indisunique AND NOT i.indisprimary "
                "AND i.indpred IS NULL AND NOT EXISTS (SELECT 1 FROM pg_constraint c WHERE c.conindid = i.indexrelid)",
                (rel,))]
            fk_rows = []
            for name, cols, target, target_cols in self._fetch(
                    "SELECT c.conname, "
                    "ARRAY(SELECT a.attname FROM unnest(c.conkey) WITH ORDINALITY k(n, i) "
                    "      JOIN pg_attribute a ON a.attrelid = c.conrelid AND a.attnum = k.n ORDER BY k.i), "
                    "cl.relname, "
                    "ARRAY(SELECT a.attname FROM unnest(c.confkey) WITH ORDINALITY k(n, i) "
                    "      JOIN pg_attribute a ON a.attrelid = c.confrelid AND a.attnum = k.n ORDER BY k.i) "
                    "FROM pg_constraint c JOIN pg_class cl ON cl.oid = c.confrelid "
                    "WHERE c.conrelid = %s::regclass AND c.contype = 'f' ORDER BY c.conname", (rel,)):
                fk_rows += [(name, s, target, d) for s, d in zip(cols, target_cols)]
        fks: dict[str, dict[str, Any]] = {}
        for name, col, target, target_col in fk_rows:
            fk = fks.setdefault(name, {"targetTable": target, "sourceColumns": [], "targetColumns": []})
            fk["sourceColumns"].append(col)
            fk["targetColumns"].append(target_col)
        return pk, [u for u in uniques if u and u != pk], list(fks.values())

    def _ddl(self, table: str, columns: list[dict[str, Any]], pk: list[str], fks: list[dict[str, Any]]) -> str:
        if self.dialect is MYSQL:
            return self._fetch(f"SHOW CREATE TABLE {MYSQL.quote(table)}")[0][1]
        q = POSTGRESQL.quote
        lines = [f"    {q(c['name'])} {c['sqlType']}" + (" NOT NULL" if c["declaredNotNull"] else "")
                 + (f" DEFAULT {c['default']}" if c["default"] is not None else "") for c in columns]
        if pk:
            lines.append(f"    PRIMARY KEY ({', '.join(q(c) for c in pk)})")
        for fk in fks:
            lines.append(f"    FOREIGN KEY ({', '.join(q(c) for c in fk['sourceColumns'])}) REFERENCES "
                         f"{q(fk['targetTable'])} ({', '.join(q(c) for c in fk['targetColumns'])})")
        return f"CREATE TABLE {q(table)} (\n" + ",\n".join(lines) + "\n)"

    def _table(self, name: str) -> dict[str, Any]:
        cols = self._columns(name)
        pk, uniques, fks = self._keys(name)
        for i, c in enumerate(pk, 1):
            col = next(x for x in cols if x["name"] == c)
            col["pkPosition"] = i
        for c in cols:  # a primary key column of MySQL and PostgreSQL is NOT NULL
            c["provenNotNull"] = c["declaredNotNull"] or c["name"] in pk
        return {"name": name, "ddl": self._ddl(name, cols, pk, fks), "withoutRowid": False, "columns": cols,
                "primaryKey": pk, "integerPrimaryKey": False, "uniqueKeys": uniques, "foreignKeys": fks}

    # -- snapshot -----------------------------------------------------------------------------
    def _checksums(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        for t in self._tables:
            if self.dialect is MYSQL:
                out[t] = {"rows": self._one(f"SELECT COUNT(*) FROM {MYSQL.quote(t)}"),
                          "checksum": str(self._fetch(f"CHECKSUM TABLE {MYSQL.quote(t)}")[0][1])}
            else:
                q = POSTGRESQL.quote(t)
                out[t] = {"rows": self._one(f"SELECT COUNT(*) FROM {q}"), "checksum": self._pg_checksum(q)}
        return out

    def _pg_checksum(self, table: str) -> str:
        """MD5 over the MD5 of every row, in sorted order: the value of
        md5(string_agg(md5(row::text), '' ORDER BY 1)), computed by streaming the sorted row hashes
        through a server-side cursor, because one string over all rows exceeds PostgreSQL's 1 GB
        limit at about 33 million rows."""
        digest = hashlib.md5()
        with self.conn.transaction():
            with self.conn.cursor(name="kord_checksum") as cur:
                cur.itersize = 100_000
                cur.execute(f"SELECT md5(x::text) AS h FROM {table} x ORDER BY h")
                for (h,) in cur:
                    digest.update(h.encode())
        return digest.hexdigest()

    def identity(self) -> str:
        """SHA-256 over the engine, its version, the namespace, the schema of the database's tables
        (columns with type, nullability, default and collation; keys; foreign keys; the CREATE
        statement) and the row count and checksum of every table: a change to data or schema
        changes it."""
        if not hasattr(self, "_identity"):
            self._identity_parts = {"engine": self.dialect.name, "version": self.version, "namespace": self.namespace,
                                    "schema": self.structure(), "tables": self._checksums()}
            self._identity = hashlib.sha256(json.dumps(self._identity_parts, sort_keys=True).encode()).hexdigest()
        return self._identity

    def snapshot(self) -> dict[str, Any]:
        sha = self.identity()
        return {"path": f"{self.address}/{self.namespace}", "file": None, "sha256": sha, "bytes": None,
                "engine": self.dialect.name, "engineVersion": self.version, "namespace": self.namespace,
                "tables": self._identity_parts["tables"], "missingTables": self.missing_tables,
                "label": self.label}   # the schema is in Structure; the hash covers both

    def close(self) -> None:
        self.conn.close()
