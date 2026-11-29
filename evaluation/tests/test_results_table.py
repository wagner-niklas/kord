"""Regression checks for table rounding and historical no-SQL usage."""
import json
import tempfile
import unittest
from pathlib import Path

from evaluation.results_table import stats


class ResultsTableTest(unittest.TestCase):
    def test_accuracy_uses_integer_counts(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'scores.json'
            path.write_text(json.dumps({'correct': 754, 'tasks': 1534,
                                        'executionAccuracy': 0.4915, 'results': {}}))
            self.assertEqual(f"{stats(path, 'mistral-small-4')['ex']:.1f}", '49.2')

    def test_saved_answers_restore_missing_usage_with_score_only_fallback(self):
        with tempfile.TemporaryDirectory() as directory:
            run = Path(directory)
            (run / 'answers').mkdir()
            (run / 'answers/a.json').write_text(json.dumps({'promptTokens': 100, 'completionTokens': 9}))
            path = run / 'scores.json'
            path.write_text(json.dumps({'correct': 1, 'tasks': 2, 'executionAccuracy': 0.5,
                                        'results': {'a': {'outcome': 'no-sql'},
                                                    'b': {'outcome': 'correct', 'promptTokens': 40,
                                                          'completionTokens': 2}}}))
            result = stats(path, 'mistral-small-4')
            self.assertEqual(result['prompt'], 70)
            self.assertEqual(result['outcome'], {'a': 'no-sql', 'b': 'correct'})


class InspectionTableTest(unittest.TestCase):
    def test_paired_tests_of_inspect_mode(self):
        from unittest.mock import patch
        from evaluation import results_table as rt
        with tempfile.TemporaryDirectory() as directory, patch.object(rt, 'WORK_DIR', Path(directory)):
            results = {'a': {'first': 'wrong', 'final': 'correct', 'calls': 3, 'costUSD': 0.5, 'promptTokens': 300},
                       'b': {'first': 'correct', 'final': 'correct', 'calls': 2, 'costUSD': 0.25, 'promptTokens': 200}}
            for dialect in rt.DIALECTS:
                path = rt.inspection_path('bundle', dialect, 'opus-5.5')
                path.parent.mkdir(parents=True)
                path.write_text(json.dumps({'results': results}))
            inspected = {d: rt.inspection_stats(rt.inspection_path('bundle', d, 'opus-5.5')) for d in rt.DIALECTS}
            self.assertEqual(rt.row('Inspect mode', 'Schema + KORD bundle', 'Claude Opus 5.5', 'with', inspected),
                             '| Inspect mode | Schema + KORD bundle | Claude Opus 5.5 | with | 100.0 | 100.0 | 100.0 '
                             '| **100.00** | n/a | 2.50 | 250 |')
            single = {d: {'ex': 50.0, 'outcome': {'a': 'wrong', 'b': 'correct'}} for d in rt.DIALECTS}
            lines = rt.inspection_tests({('bundle', 'opus-5.5', 'with'): single}, {('bundle', 'opus-5.5'): inspected})
            self.assertTrue(any('Inspect mode vs its first query | Mini-Dev SQLite | +50.0 | 1 | 0 |' in l for l in lines))
            self.assertTrue(any('Inspect mode vs single call | Mini-Dev SQLite | +50.0 | 1 | 0 |' in l for l in lines))


class UnfinishedInspectionTest(unittest.TestCase):
    def test_a_run_with_unrun_questions_is_left_out(self):
        from evaluation import results_table as rt
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'scores.json'
            path.write_text(json.dumps({'results': {'a': {'first': 'correct', 'final': 'correct', 'calls': 2, 'costUSD': 0.1,
                                                          'promptTokens': 10},
                                                    'b': {'first': 'not-run', 'final': 'not-run'}}}))
            self.assertIsNone(rt.inspection_stats(path))
