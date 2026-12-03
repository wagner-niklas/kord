"""Recovery of hidden declared foreign keys on a small database."""
import sqlite3
import tempfile
import unittest
from pathlib import Path

from evaluation.fk_recovery import evaluate, frozen_limits


class FkRecoveryTest(unittest.TestCase):
    def test_declared_key_is_hidden_and_recovered(self):
        with tempfile.TemporaryDirectory() as directory:
            db = Path(directory) / "shop.sqlite"
            conn = sqlite3.connect(db)
            conn.executescript("""
                CREATE TABLE customer (customer_id INTEGER PRIMARY KEY, name TEXT);
                CREATE TABLE orders (order_id INTEGER PRIMARY KEY, customer_id INTEGER
                                     REFERENCES customer(customer_id), amount REAL);
            """)
            conn.executemany("INSERT INTO customer VALUES (?, ?)", [(i, f"c{i}") for i in range(1, 51)])
            conn.executemany("INSERT INTO orders VALUES (?, ?, ?)", [(i, 1 + i % 50, i * 1.5) for i in range(1, 201)])
            conn.commit()
            conn.close()
            r = evaluate(db, frozen_limits())
        self.assertEqual(r["declaredUnary"], 1)
        self.assertEqual(r["eligible"], 1)
        self.assertEqual(r["recovered"], 1)
        self.assertEqual(r["otherProposals"], [])


if __name__ == "__main__":
    unittest.main()
