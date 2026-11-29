"""SQL dialects (pipeline/engines.py): the SQLite dialect writes the builder's SQL as before
dialects existed; MySQL and PostgreSQL write the same statements in their syntax. No server is
needed: these tests check the SQL text and the value conversion."""
from __future__ import annotations

import datetime as dt
import decimal
import sqlite3
import unittest

from pipeline import engines
from pipeline.engines import MYSQL, POSTGRESQL, SQLITE, activate, active
from pipeline.inventory import column_profile_template, quote_ident
from pipeline.joins import measurement_sql


class DialectText(unittest.TestCase):
    def test_sqlite_writes_the_text_the_builder_wrote_before(self):
        self.assertIs(active(), SQLITE)
        self.assertEqual(quote_ident('a"b'), '"a""b"')
        self.assertEqual(SQLITE.cast_text("x"), "CAST(x AS TEXT)")
        self.assertEqual(SQLITE.cast_real("x"), "CAST(x AS REAL)")
        self.assertEqual(SQLITE.cast_integer("v"), "CAST(v AS INTEGER)")
        self.assertEqual(SQLITE.count_true("c > 1"), "TOTAL(c > 1)")
        self.assertEqual(SQLITE.distinct_from("(a)", "(b)"), "(a) IS NOT (b)")
        self.assertEqual(SQLITE.glob("x", "[0-9][']"), "x GLOB '[0-9]['']'")
        self.assertEqual(SQLITE.greatest("1", "ABS(x)"), "MAX(1, ABS(x))")
        self.assertEqual(SQLITE.derived("SELECT 1"), "(SELECT 1)")
        self.assertEqual(SQLITE.exact('"c"', {"nativeType": "text"}), '"c"')
        self.assertEqual(SQLITE.sample('"t"', 7, {}), ('(SELECT * FROM "t" WHERE rowid % 7 = 0)', "every 7-th rowid"))
        self.assertEqual(SQLITE.text_number('"c"', None), """typeof("c") = 'text' AND ssq_is_number("c")""")
        self.assertEqual(SQLITE.catalog_locator("t"), "sqlite_master#t")
        sql = measurement_sql("s", "t", [("a", "b")])
        self.assertIn('(SELECT COUNT(*) FROM (SELECT DISTINCT "a" FROM "s" s WHERE s."a" IS NOT NULL)) AS sourceDistinctKeyCount', sql)

    def test_the_active_dialect_writes_the_statements(self):
        with activate(MYSQL):
            self.assertEqual(quote_ident("a`b"), "`a``b`")
            self.assertIn("`a`", measurement_sql("s", "t", [("a", "b")]))
            self.assertIn(") AS kord_derived) AS sourceDistinctKeyCount", measurement_sql("s", "t", [("a", "b")]))
            self.assertEqual(active().exact("`c`", {"nativeType": "text"}), "`c` COLLATE utf8mb4_0900_bin")
            self.assertEqual(active().exact("`n`", {"nativeType": "integer"}), "`n`")
            self.assertEqual(active().cast_text("`n`"), "CAST(`n` AS CHAR CHARACTER SET utf8mb4) COLLATE utf8mb4_0900_bin")
        with activate(POSTGRESQL):
            self.assertEqual(active().exact('"c"', {"nativeType": "text"}), '"c"')
            self.assertEqual(quote_ident("Order Date"), '"Order Date"')
            self.assertEqual(active().cast_real("x"), "CAST(x AS DOUBLE PRECISION)")
        self.assertIs(active(), SQLITE)

    def test_column_profile_statements_agree_across_dialects(self):
        texts = {}
        for dialect in (SQLITE, MYSQL, POSTGRESQL):
            with activate(dialect):
                texts[dialect.key] = column_profile_template(10)
        self.assertEqual(len(set(texts.values())), 1)

    def test_glob_patterns_become_anchored_regular_expressions(self):
        self.assertEqual(engines._glob_to_regex("[0-9][0-9][.][0-9]"), "^[0-9][0-9][.][0-9]$")
        self.assertEqual(engines._glob_to_regex("A-1/x"), "^A\\-1/x$")
        self.assertEqual(engines._glob_to_regex("it's"), "^it's$")

    def test_every_dialect_samples_a_large_table_without_rowid_on_servers(self):
        from pipeline.joins import measurement_sql
        int_key = {"primaryKey": ["id"], "columns": [{"name": "id", "nativeType": "integer"}]}
        text_key = {"primaryKey": ["code"], "columns": [{"name": "code", "nativeType": "text"}]}
        self.assertEqual(SQLITE.sample_source('"t"', 5, {})[0], '(SELECT * FROM "t" WHERE rowid % 5 = 0)')
        self.assertEqual(MYSQL.sample_source("`t`", 5, int_key)[0], "(SELECT * FROM `t` WHERE MOD(`id`, 5) = 0)")
        self.assertIn("CRC32(CONCAT_WS('|', `code`))", MYSQL.sample_source("`t`", 5, text_key)[0])
        self.assertIn("TABLESAMPLE BERNOULLI (20) REPEATABLE (0)", POSTGRESQL.sample_source('"t"', 5, {})[0])
        for dialect in (MYSQL, POSTGRESQL):
            with activate(dialect):
                sample = dialect.sample_source(quote_ident("s"), 5, int_key)[0]
                sql = measurement_sql("s", "t", [("a", "b")], sample)
                self.assertNotIn("rowid", sql)
                self.assertIn(f"FROM {sample} s", sql)

    def test_examples_are_ordered_by_stored_characters_in_every_dialect(self):
        text, number = {"nativeType": "text"}, {"nativeType": "integer"}
        self.assertEqual(SQLITE.order_key('"c"', text), '"c"')
        self.assertEqual(MYSQL.order_key("`c`", text), "`c` COLLATE utf8mb4_0900_bin")
        self.assertEqual(MYSQL.order_key("`n`", number), "`n`")
        self.assertEqual(POSTGRESQL.order_key('"c"', text), '"c" COLLATE "C"')
        self.assertEqual(POSTGRESQL.order_key('"n"', number), '"n"')

    def test_a_regular_expression_reaches_each_server_unchanged(self):
        # MySQL reads a backslash in a string literal as an escape ('\.' would arrive as '.',
        # a wildcard); PostgreSQL (standard_conforming_strings) and SQLite keep it
        regex = engines._glob_to_regex("9.9's")
        self.assertEqual(regex, "^9\\.9's$")
        self.assertEqual(MYSQL.glob("x", "9.9's"), "REGEXP_LIKE(x, '^9\\\\.9''s$', 'c')")
        self.assertEqual(POSTGRESQL.glob("x", "9.9's"), "x ~ '^9\\.9''s$'")
        self.assertEqual(MYSQL.literal("a\\b'c"), "'a\\\\b''c'")
        self.assertEqual(SQLITE.literal("a\\b'c"), "'a\\b''c'")

    def test_a_plain_number_reads_the_same_in_every_dialect(self):
        import re
        import sqlite3
        posix = engines._PLAIN_NUMBER_REGEX.replace("[[:space:]]", r"\s")
        conn = sqlite3.connect(":memory:")
        for text in ("12", " 12.5 ", "-.5", "+3", "5.", "<20.5", "-", "+", ".", "2+", "1-2", "1.2.3", "1e5", "", "1,000"):
            sqlite = conn.execute(f"SELECT {SQLITE.numeric_text('?1')}", (text,)).fetchone()[0]
            self.assertEqual(bool(sqlite), bool(re.fullmatch(posix, text)), text)

    def test_number_regex_reads_what_the_sqlite_check_reads(self):
        import re
        from pipeline.decide import _is_number
        posix = engines._NUMBER_REGEX.replace("[[:space:]]", r"\s")
        for text in ("12", " 12.5 ", "-.5", "+3e4", "1.", "1,000", "12a", "", "e5", "1e"):
            self.assertEqual(bool(re.fullmatch(posix, text)), bool(_is_number(text)), text)


class ServerValues(unittest.TestCase):
    def test_server_values_take_the_forms_sqlite_returns(self):
        self.assertEqual(engines._value(decimal.Decimal("13.3204")), 13.3204)
        exact = decimal.Decimal("0.1234567890123456789")
        self.assertIs(engines._value(exact), exact)            # no float holds it
        self.assertEqual(engines._value(decimal.Decimal("2.50")), 2.5)
        self.assertEqual(engines._value(decimal.Decimal("42")), 42)
        self.assertEqual(engines._value(dt.date(2013, 1, 3)), "2013-01-03")
        self.assertEqual(engines._value(dt.datetime(2013, 1, 3, 4, 5, 6)), "2013-01-03 04:05:06")
        self.assertEqual(engines._value(memoryview(b"ab")), b"ab")
        self.assertEqual(engines._value(True), 1)

    def test_placeholders_and_percent_signs_reach_the_server_drivers_intact(self):
        self.assertEqual(engines._server_sql("SELECT 1 WHERE x = ?", ()), "SELECT 1 WHERE x = ?")
        self.assertEqual(engines._server_sql("SELECT a % 2 FROM t WHERE b = ? AND c LIKE 'a?%'", ("v",)),
                         "SELECT a %% 2 FROM t WHERE b = %s AND c LIKE 'a?%%'")

    def test_the_sqlite_engine_reads_like_the_builder_did(self):
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "d.sqlite"
            conn = sqlite3.connect(path)
            conn.execute("CREATE TABLE t (id INTEGER PRIMARY KEY, name TEXT)")
            conn.execute("INSERT INTO t VALUES (1, 'a')")
            conn.commit()
            conn.close()
            engine = engines.SQLiteEngine(path)
            try:
                self.assertEqual(engine.timed("SELECT COUNT(*) FROM t WHERE name = ?", ("a",), 5), [(1,)])
                self.assertEqual(engine.structure()["tables"][0]["primaryKey"], ["id"])
                snap = engine.snapshot()
                self.assertEqual(list(snap), ["path", "file", "sha256", "bytes", "sqliteVersion"])
                self.assertEqual(snap["sha256"], engine.identity())
            finally:
                engine.close()



class Loading(unittest.TestCase):
    def test_mysql_dump_rows_are_counted_outside_strings(self):
        import importlib.util
        from pathlib import Path
        spec = importlib.util.spec_from_file_location("verify_dump", Path(__file__).resolve().parents[2] / "scripts" / "verify_dump.py")
        verify = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(verify)
        self.assertEqual(verify.mysql_rows(b"(1,'a'),(2,'b (c)'),(3,'it\\'s ),(')"), 3)
        self.assertEqual(verify.mysql_rows(b'(1,"x"),(2,NULL);'), 2)

    def test_mysql_compares_stored_text_without_padding(self):
        self.assertIn("utf8mb4_0900_bin", MYSQL.exact("`c`", {"nativeType": "text"}))   # NO PAD: 'x' <> 'x '
        self.assertNotIn("utf8mb4_bin ", MYSQL.cast_text("`c`") + " ")


if __name__ == "__main__":
    unittest.main()
