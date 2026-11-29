"""Offline tests of the fixed-prompt runner: BIRD's prompt stays as it is, the documentation goes
between schema and question, and the cache prefix ends before the question."""
from __future__ import annotations

import unittest

from evaluation import fixed_prompt as fp
from pipeline.config import ConfigError

PROMPT = ("Task Overview:\nT\n\nDatabase Engine:\nSQLite\n\nDatabase Schema:\nCREATE TABLE t (a INT);\n"
          "This schema describes the database's structure, including tables, columns, primary keys, foreign keys, "
          "and any relevant relationships or constraints.\n\nQuestion:\nHow many?\n\nInstructions:\n- only SQL")


class FixedPromptTest(unittest.TestCase):
    def test_documentation_is_inserted_between_schema_and_question(self):
        out = fp.with_documentation(PROMPT, "DOC")
        self.assertEqual(out.replace("\n\nDatabase Documentation:\nDOC", "", 1), PROMPT)
        self.assertLess(out.index("DOC"), out.index("Question:"))
        self.assertEqual(fp.with_documentation(PROMPT, ""), PROMPT)

    def test_cache_prefix_ends_before_the_question(self):
        prefix, rest = fp.split_prompt(fp.with_documentation(PROMPT, "DOC"))
        self.assertTrue(prefix.endswith("DOC") and rest.startswith("\n\nQuestion:\n"))
        with self.assertRaises(ConfigError):
            fp.split_prompt("no question block")

    def test_last_sql_block_is_the_answer(self):
        self.assertEqual(fp.extract_sql("a\n```sql\nSELECT 1\n```\nb\n```sql\nSELECT 2;\n```"), "SELECT 2;")
        self.assertEqual(fp.extract_sql("```\nSELECT 3\n```"), "SELECT 3")
        self.assertEqual(fp.extract_sql("no code"), "")

    def test_bundle_only_replaces_the_schema_section(self):
        out = fp.insert(PROMPT, "DOC", "bundle-only")
        self.assertEqual(out, PROMPT[:PROMPT.index("Database Schema:")] + "Database Documentation:\nDOC"
                         + PROMPT[PROMPT.index("constraints.") + len("constraints."):])
        self.assertNotIn("CREATE TABLE", out)
        self.assertEqual(fp.split_prompt(out)[0][-3:], "DOC")                      # the cache prefix ends with the bundle
        self.assertEqual(fp.insert(PROMPT, "DOC", "bundle"), fp.with_documentation(PROMPT, "DOC"))
        with self.assertRaises(ConfigError):
            fp.insert(PROMPT, "", "bundle-only")                                    # nothing in place of the schema
        with self.assertRaises(ConfigError):
            fp.insert(PROMPT.replace("Database Schema:\n", ""), "DOC", "bundle-only")

    def test_without_hint_removes_only_the_evidence_line(self):
        hinted = PROMPT.replace("Question:\nHow many?", "Question:\nadult refers to age >= 18\nHow many?")
        out = fp.without_hint(hinted, "How many?", " adult refers to age >= 18 ")
        self.assertEqual(out, PROMPT)
        self.assertEqual(fp.split_prompt(out)[0], fp.split_prompt(hinted)[0])   # the cache prefix is unchanged
        self.assertEqual(fp.without_hint(PROMPT, "How many?", ""), PROMPT)        # no evidence: nothing to remove
        with self.assertRaises(ConfigError):                                      # evidence not where BIRD puts it
            fp.without_hint(PROMPT, "How many?", "adult refers to age >= 18")
