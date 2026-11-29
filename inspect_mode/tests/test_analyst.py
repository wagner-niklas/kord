"""Offline checks of the review loop: a scripted model on a real BIRD train database, no API call.

  .venv/bin/python -m unittest inspect_mode.tests.test_analyst"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from inspect_mode import analyst
from inspect_mode.analyst import (BIRD_INSTRUCTIONS, BIRD_OUTPUT, TEMPLATE, Source, analyse, cell, run_sqlite, usage_of,
                                        same_sql, turn_text)
from evaluation.fixed_prompt import extract_sql

COOKBOOK = Source("train").database_path("cookbook")
# These checks run on a real BIRD train database and BIRD's prompt template, both fetched by init.sh.
NEEDS_BIRD = unittest.skipUnless(COOKBOOK.is_file() and TEMPLATE.is_file(), "BIRD data not fetched (init.sh)")


def scripted(*replies, finish="end_turn"):
    """A model that returns the given replies in order and records what it was sent."""
    sent, queue = [], list(replies)

    def complete(messages):
        sent.append([dict(m) for m in messages])
        return {"reply": queue.pop(0), "finishReason": finish, "promptTokens": 10, "completionTokens": 2}
    return complete, sent


def execute(database, sql, seconds):
    return run_sqlite(COOKBOOK, sql, seconds)


def sql(body):
    return f"Reasoning.\n```sql\n{body}\n```"


def loop(*replies, finish="end_turn", candidates=3):
    complete, sent = scripted(*replies, finish=finish)
    return analyse("cookbook-1", "cookbook", "PROMPT", complete, execute, extract_sql, candidates), sent


@NEEDS_BIRD
class Display(unittest.TestCase):
    def test_bird_sentences_are_word_for_word(self):
        template = TEMPLATE.read_text(encoding="utf-8")
        for line in BIRD_INSTRUCTIONS.split("\n"):
            self.assertIn(line, template)
        self.assertIn(BIRD_OUTPUT, template)

    def test_values_are_shown_faithfully(self):
        self.assertEqual(cell(None), "NULL")
        self.assertEqual(cell(""), "''")
        self.assertEqual(cell("  "), "'  '")
        self.assertEqual(cell(0.1), "0.1")
        self.assertEqual(cell("a\nb"), "a\\nb")
        self.assertEqual(cell("x" * 150), "x" * 100 + "…")

    def test_turn_texts(self):
        ex = run_sqlite(COOKBOOK, "SELECT recipe_id, title FROM Recipe", 30)
        text = turn_text(ex, 2)
        self.assertTrue(text.startswith("Query Result:\nColumns: recipe_id | title\nRows: "))
        self.assertIn(" (first 20 shown)", text)
        self.assertIn("write the corrected query (2 corrections left).", text)
        self.assertTrue(text.endswith(BIRD_OUTPUT))
        self.assertIn("(1 correction left)", turn_text(ex, 1))
        self.assertIn("No corrections left: repeat the query you submit", turn_text(ex, 0))
        error = run_sqlite(COOKBOOK, "SELECT nope FROM Recipe", 30)
        self.assertIn("Query Result:\nError: OperationalError: no such column: nope", turn_text(error, 2))
        self.assertNotIn("deep breath", text)

    def test_same_sql_ignores_spacing_case_and_semicolon(self):
        self.assertTrue(same_sql("SELECT  title\nFROM Recipe;", "select title from recipe"))
        self.assertFalse(same_sql("SELECT title FROM Recipe", "SELECT title FROM Recipe LIMIT 1"))


@NEEDS_BIRD
class Loop(unittest.TestCase):
    def test_repeat_submits(self):
        t, sent = loop(sql("SELECT title FROM Recipe WHERE recipe_id = 214"),
                       sql("select title from Recipe where recipe_id = 214;"))
        self.assertEqual((t["stopReason"], t["finalIndex"], len(t["calls"])), ("submitted", 1, 2))
        self.assertEqual(sent[0], [{"role": "user", "content": "PROMPT"}])   # turn 1 is BIRD's prompt alone

    def test_correct_then_repeat(self):
        t, sent = loop(sql("SELECT title FROM Recipe WHERE recipe_id = 214"),
                       sql("SELECT title FROM Recipe WHERE recipe_id = 215"),
                       sql("SELECT title FROM Recipe WHERE recipe_id = 215"))
        self.assertEqual((t["stopReason"], t["finalIndex"]), ("submitted", 2))
        self.assertEqual(t["firstSql"], "SELECT title FROM Recipe WHERE recipe_id = 214")
        self.assertEqual(t["finalSql"], "SELECT title FROM Recipe WHERE recipe_id = 215")
        self.assertEqual(len(sent[-1]), 5)                                  # prompt + 2 replies + 2 results

    def test_an_earlier_query_can_be_submitted(self):
        t, _ = loop(sql("SELECT 1"), sql("SELECT 2"), sql("SELECT 1"))
        self.assertEqual((t["stopReason"], t["finalIndex"]), ("submitted", 1))

    def test_budget_ends_with_a_repeat(self):
        t, _ = loop(sql("SELECT 1"), sql("SELECT 2"), sql("SELECT 3"), sql("SELECT 2"))
        self.assertEqual((t["stopReason"], t["finalIndex"], len(t["calls"])), ("submitted", 2, 4))
        self.assertIn("No corrections left", t["turns"][-1])

    def test_new_query_after_the_budget_or_no_query_keeps_the_last(self):
        t, _ = loop(sql("SELECT 1"), sql("SELECT 2"), sql("SELECT 3"), sql("SELECT 4"))
        self.assertEqual((t["stopReason"], t["finalIndex"]), ("invalid-reply", 3))
        t, _ = loop(sql("SELECT 1"), "I am done.")
        self.assertEqual((t["stopReason"], t["finalIndex"]), ("invalid-reply", 1))

    def test_no_sql_in_the_first_reply(self):
        t, _ = loop("I cannot answer this.")
        self.assertEqual((t["stopReason"], t["finalIndex"], t["finalSql"]), ("no-sql", None, ""))

    def test_cut_off_reply_gets_a_technical_repeat_and_is_kept(self):
        t, sent = loop("```sql\nSELECT 1", sql("SELECT 1"), sql("SELECT 1"), finish="stop")
        self.assertEqual((t["stopReason"], len(t["calls"]), len(t["technicalRepeats"])), ("submitted", 2, 1))
        self.assertEqual(sent[0], sent[1])                                  # the same call, repeated

    def test_technical_repeats_stop_after_five_calls(self):
        t, _ = loop(*["```sql\nSELECT 1"] * 5, finish="stop")
        self.assertEqual((t["stopReason"], len(t["technicalRepeats"])), ("no-sql", 4))


@NEEDS_BIRD
class EndToEnd(unittest.TestCase):
    """run and score on three train questions with a model that answers 'SELECT 1' and repeats it."""

    def test_run_and_score_without_gold_in_the_loop(self):
        seen = []

        class FakeChat:
            model, sampling, api = "fake-model", {}, "fake"

            def __init__(self, env, endpoint="eval", model=""):
                pass

            def __call__(self, messages):
                seen.append(messages[-1]["content"])
                return {"reply": sql("SELECT 1"), "finishReason": "end_turn", "promptTokens": 5, "completionTokens": 1}

        with tempfile.TemporaryDirectory() as work, patch.object(analyst, "WORK", Path(work)), \
                patch.object(analyst, "Chat", FakeChat):
            args = analyst.argparse.Namespace(source="train", condition="bundle", hints="with", run_id="t", limit=3,
                                              candidates=3, workers=2, endpoint="bundle", model="")
            self.assertEqual(analyst.run(args), 0)
            golds = [r["SQL"] for r in Source("train").rows(3).values()]
            self.assertFalse(any(g in text for g in golds for text in seen))     # gold never reaches the model
            self.assertTrue(any("Database Documentation:" in text for text in seen))
            self.assertEqual(analyst.score(analyst.argparse.Namespace(run_id="t")), 0)
            scores = json.loads((Path(work) / "t" / "scores.json").read_text())
            self.assertEqual((scores["ran"], scores["submittedFirst"], scores["wrongToRight"]), (3, 3, 0))
            self.assertEqual(analyst.run(args), 0)                              # a second start changes nothing


class Safeguards(unittest.TestCase):
    """Checks that need no BIRD data."""

    def test_case_of_quoted_literals_and_identifiers_matters(self):
        self.assertTrue(same_sql("SELECT  'ABC'\nFROM t;", "select 'ABC' from T"))
        self.assertFalse(same_sql("SELECT 'ABC'", "SELECT 'abc'"))
        self.assertFalse(same_sql('SELECT "Name" FROM t', 'SELECT "name" FROM t'))
        self.assertFalse(same_sql("SELECT 'a  b'", "SELECT 'a b'"))

    def test_sqlite_runs_only_reads(self):
        import sqlite3
        with tempfile.TemporaryDirectory() as d:
            db = Path(d) / "a.sqlite"
            conn = sqlite3.connect(db)
            conn.execute("CREATE TABLE t (x)")
            conn.execute("INSERT INTO t VALUES (1)")
            conn.commit()
            conn.close()
            self.assertEqual(run_sqlite(db, "SELECT x FROM t", 5)["rows"], [(1,)])
            for sql in (f"VACUUM INTO '{d}/copy.sqlite'", f"ATTACH '{d}/b.sqlite' AS b", "PRAGMA table_info(t)"):
                self.assertEqual(run_sqlite(db, sql, 5)["status"], "error", sql)
            self.assertFalse((Path(d) / "copy.sqlite").exists())

    def test_usage_counts_repeated_cut_off_attempts(self):
        t = {"calls": [{"promptTokens": 10, "completionTokens": 1}, {"promptTokens": 10, "completionTokens": 1}],
             "technicalRepeats": [{"turn": 1, "promptTokens": 100, "completionTokens": 5}]}
        calls, usage, _ = usage_of(t, None)
        self.assertEqual((calls, usage["promptTokens"], usage["completionTokens"]), (3, 120, 7))


if __name__ == "__main__":
    unittest.main()
