"""Offline tests of the BIRD test run: BIRD's schema-text format and the question block."""
from __future__ import annotations

import sqlite3
import tempfile
import unittest
from pathlib import Path

from evaluation import bird_test, fixed_prompt_dev

TEMPLATE = "Engine: {engine}\nSchema:\n{schema}relevant relationships or constraints.\n\nQuestion:\n{question_block}\n\nEnd"


class SchemaTextTest(unittest.TestCase):
    def test_bird_format(self):
        with tempfile.TemporaryDirectory() as tmp:
            db, desc = Path(tmp) / "pets.sqlite", Path(tmp) / "database_description"
            desc.mkdir()
            conn = sqlite3.connect(db)
            conn.executescript("""
                CREATE TABLE owner (id INTEGER PRIMARY KEY, name TEXT);
                CREATE TABLE pet (id INTEGER, owner_id INTEGER, kind TEXT, note TEXT,
                                  PRIMARY KEY (id), FOREIGN KEY (owner_id) REFERENCES owner (id));
                INSERT INTO owner VALUES (1, 'Ann'), (2, 'Bob');
                INSERT INTO pet VALUES (1, 1, 'cat', NULL), (2, 1, 'cat', NULL), (3, 2, 'dog', 'a  long   note');
            """)
            conn.close()
            (desc / "pet.csv").write_text("original_column_name,column_name,column_description,data_format,value_description\n"
                                          "id,,the pet id,integer,\nkind,kind of animal,,text,\n", encoding="utf-8")
            text = bird_test.schema_text(db, desc)
        self.assertIn("CREATE TABLE `pet` (\n    `id` INTEGER, -- the pet id; example: [1, 2]\n", text)
        self.assertIn("    `kind` TEXT, -- kind of animal; example: ['cat', 'dog']\n", text)   # column_name as fallback
        self.assertIn("    `note` TEXT, -- example: ['a long note']\n", text)                 # NULLs skipped, spaces collapsed
        self.assertIn("    PRIMARY KEY (`id`),\n    FOREIGN KEY (`owner_id`) REFERENCES `owner` (`id`)\n);", text)
        self.assertIn("    `name` TEXT, -- example: ['Ann', 'Bob']\n    PRIMARY KEY (`id`)\n);", text)

    def test_question_block(self):
        for render in (bird_test.render, fixed_prompt_dev.render):
            self.assertIn("Question:\nhint\nHow many?\n", render(TEMPLATE, "S\n", "How many?", "hint"))
            self.assertIn("Question:\nHow many?\n", render(TEMPLATE, "S\n", "How many?", ""))
            self.assertIn("Engine: SQLite", render(TEMPLATE, "S\n", "q", ""))


if __name__ == "__main__":
    unittest.main()
