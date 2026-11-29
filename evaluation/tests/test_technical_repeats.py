"""Regression checks for preserving attempts and bounding offline repeats."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from evaluation.technical_repeats import cut_off, prune


class TechnicalRepeatTest(unittest.TestCase):
    def test_formatting_rule_keeps_length_and_complete_sql(self):
        self.assertFalse(cut_off({"finishReason": "length", "reply": "```sql\nSELECT"}))
        self.assertFalse(cut_off({"finishReason": "stop", "reply": "```sql\nSELECT 1\n```"}))
        self.assertTrue(cut_off({"finishReason": "stop", "reply": "SELECT 1"}))

    def test_identical_replies_still_respect_call_cap_and_preserve_usage(self):
        with tempfile.TemporaryDirectory() as directory:
            run = Path(directory)
            (run / "answers").mkdir()
            answer = run / "answers/task.json"
            data = {"task": "task", "reply": "unfinished", "finishReason": "stop",
                    "promptTokens": 100, "completionTokens": 5}
            for attempt in range(5):
                answer.write_text(json.dumps(data))
                (run / "scores.json").write_text("{}")
                self.assertEqual(prune(run), int(attempt < 4))
                self.assertEqual((run / "scores.json").exists(), attempt == 4)
            log = json.loads((run / "technical-repeats.json").read_text())
            self.assertEqual(len(log), 4)
            for entry in log:
                self.assertEqual(json.loads((run / entry["answerFile"]).read_text()), data)

    def test_interruption_after_journal_recovers_without_counting_another_attempt(self):
        with tempfile.TemporaryDirectory() as directory:
            run = Path(directory)
            (run / "answers").mkdir()
            answer = run / "answers/task.json"
            answer.write_text(json.dumps({"task": "task", "reply": "", "finishReason": "stop"}))
            original = Path.unlink
            def fail_once(path, *args, **kwargs):
                if path == answer:
                    raise OSError("interrupted")
                return original(path, *args, **kwargs)
            with patch.object(Path, "unlink", fail_once):
                with self.assertRaises(OSError):
                    prune(run)
            self.assertEqual(prune(run), 1)
            self.assertEqual(len(json.loads((run / "technical-repeats.json").read_text())), 1)
