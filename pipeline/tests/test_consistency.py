"""Consistency checks: what a summary or a structured rule states
must not contradict the measured data, the rule's own bounds or its verified quote."""
from __future__ import annotations

import sqlite3
import unittest
from pathlib import Path

from pipeline import decide
from pipeline.config import is_os_metadata
from pipeline.tests.test_render import renderer


def rule(**fields):
    return {"kind": "rule", "id": "rules/r", "operator": "range-classification", "formula": "f",
            "columns": ["t.c"], "operands": [{"position": 1, "role": "value", "column": "t.c"}],
            "bounds": [], "conditions": [], "unresolvedConditions": [], "quote": "q", "quoteIntegrity": "passed",
            **fields}


def bound(comparison, value, label=None, inclusive=None):
    return {"label": label, "comparison": comparison, "value": value, "inclusive": inclusive}


class JoinSummaryTest(unittest.TestCase):
    MEASURED = dict(sourceRowCount=1458, nullKeyRowCount=0, orphanRowCount=0, matchedSourceRowCount=1458,
                    sourceDistinctKeyCount=285, matchedDistinctKeyCount=285, targetRowCount=299,
                    targetDistinctKeyCount=285, targetNullKeyRowCount=11)
    REL = {"sourceTable": "orders", "targetTable": "customers", "pairs": [["customer_ref", "customer_ref"]]}

    def test_full_coverage_with_a_repeated_target_key_is_not_exactly_one(self) -> None:
        # every row matches, but 288 non-NULL target keys hold 285 values
        text = renderer().predicate_text({**self.REL, "measurement": self.MEASURED})
        self.assertNotIn("exactly one", text)
        self.assertIn("at least one", text)
        self.assertIn("can multiply rows", text)

    def test_a_unique_target_key_with_full_coverage_is_exactly_one(self) -> None:
        m = {**self.MEASURED, "targetRowCount": 285, "targetNullKeyRowCount": 0}
        text = renderer().predicate_text({**self.REL, "measurement": m})
        self.assertIn("exactly one", text)
        self.assertNotIn("multiply", text)


class RangeTest(unittest.TestCase):
    def test_a_lower_bound_above_the_upper_bound_is_taken_back(self) -> None:
        # a range written as "1-00": the model kept "00"
        r = decide.check_ranges(rule(bounds=[bound("from", "1"), bound("to", "00")]))
        self.assertEqual(r["bounds"], [])
        self.assertIn("lower bound above its upper bound", r["openQuestions"][0])

    def test_overlapping_labelled_ranges_are_kept_and_named(self) -> None:
        bounds = [bound("from", "1", "Slow"), bound("to", "33", "Slow"), bound("from", "34", "Balanced"),
                  bound("to", "66", "Balanced"), bound("from", "66", "Fast"), bound("to", "100", "Fast")]
        r = decide.check_ranges(rule(bounds=bounds))
        self.assertEqual(len(r["bounds"]), 6)
        self.assertEqual(len(r["openQuestions"]), 1)
        self.assertIn("Balanced (to 66) and Fast (from 66) both include 66", r["openQuestions"][0])

    def test_equal_bounds_with_an_exclusive_end_are_empty(self) -> None:
        # N > 8 AND N < 8, and the half-open variants
        for lo, hi in ((bound(">", "8"), bound("<", "8")), (bound(">=", "8"), bound("<", "8")),
                       (bound("from", "8", inclusive=False), bound("to", "8"))):
            r = decide.check_ranges(rule(bounds=[lo, hi]))
            self.assertEqual(r["bounds"], [], (lo, hi))
            self.assertIn("leave no value between them", r["openQuestions"][0])

    def test_equal_closed_bounds_are_a_single_value(self) -> None:
        for lo, hi in ((bound(">=", "8"), bound("<=", "8")), (bound("from", "8"), bound("to", "8"))):
            r = rule(bounds=[lo, hi])
            self.assertIs(decide.check_ranges(r), r)

    def test_adjacent_ranges_and_exclusive_ends_raise_nothing(self) -> None:
        r = rule(bounds=[bound("from", "1", "A"), bound("to", "33", "A"), bound("from", "34", "B"), bound("to", "66", "B")])
        self.assertIs(decide.check_ranges(r), r)
        r = rule(bounds=[bound(">=", "0", "A"), bound("<", "10", "A"), bound(">=", "10", "B"), bound("<=", "20", "B")])
        self.assertIs(decide.check_ranges(r), r)


class CriticAbsenceTest(unittest.TestCase):
    LONG_NOTE = ("The passage for Marker-B does not state a normal range; it only gives the column name. The rule binds "
              "the threshold 'N < 8' to Marker-B without any supporting evidence.")

    def test_a_single_unqualified_absence_claim_is_refuted_by_the_stated_bound(self) -> None:
        for note in ("The passage does not state a normal range.", "The passage for Marker-B states no threshold."):
            r = decide.check_critic_absence(rule(bounds=[bound("<", "8")], quote="Normal range: N < 8",
                                                 columns=["Lab.Marker-B"], criticNotes=[note]))
            self.assertNotIn("criticNotes", r, note)
            self.assertEqual(r["criticNotesContradicted"][0]["note"], note)

    def test_a_longer_note_stays_and_gets_the_checked_quote_beside_it(self) -> None:
        # the note says more than the absence, so it is not taken back
        r = decide.check_critic_absence(rule(bounds=[bound("<", "8")], quote="Normal range: N < 8",
                                             columns=["Lab.Marker-B"], criticNotes=[self.LONG_NOTE]))
        self.assertEqual(r["criticNotes"], [self.LONG_NOTE])
        self.assertNotIn("criticNotesContradicted", r)
        self.assertIn("it states value < 8 in these words: “Normal range: N < 8”", r["criticChecks"][0])

    def test_the_opposite_comparison_does_not_state_the_bound(self) -> None:
        # the number matches, the direction does not
        note = "The passage does not state a normal range below 8; it states N > 8."
        r = rule(bounds=[bound("<", "8")], quote="Normal range: N > 8", criticNotes=[note])
        self.assertIs(decide.check_critic_absence(r), r)
        r = rule(bounds=[bound("<", "8")], quote="Normal range: N > 8", criticNotes=["The passage does not state a range."])
        self.assertIs(decide.check_critic_absence(r), r)

    def test_a_narrowed_claim_stays(self) -> None:
        # the bound is stated for children, the note is about adults
        quote = "For children N < 8. The adult threshold is not documented."
        for note in ("The passage does not give a normal range for adults.",
                     "The passage for adults does not give a normal range.",
                     "The passage does not give a normal range for the marker in adults."):
            r = rule(bounds=[bound("<", "8")], quote=quote, columns=["Lab.Marker"], criticNotes=[note])
            self.assertIs(decide.check_critic_absence(r), r, note)

    def test_other_objections_stay(self) -> None:
        other = "The passage does not state whether the bound is inclusive."
        r = rule(bounds=[bound("<", "8")], quote="Normal range: N < 8", criticNotes=[other])
        self.assertIs(decide.check_critic_absence(r), r)

    def test_the_note_stays_when_the_quote_lacks_a_bound(self) -> None:
        r = rule(bounds=[bound("<", "9")], quote="Normal range: N < 8", columns=["Lab.Marker-B"],
                 criticNotes=[self.LONG_NOTE])
        self.assertIs(decide.check_critic_absence(r), r)


class QuoteStatesTest(unittest.TestCase):
    def test_comparisons_and_written_ranges(self) -> None:
        states = decide.quote_states
        self.assertTrue(states("Normal range: N < 8", bound("<", "8.0")))
        self.assertFalse(states("Normal range: N <= 8", bound("<", "8")))
        self.assertTrue(states("Normal range: N <= 8", bound("<=", "8")))
        self.assertFalse(states("Normal range: N > 8", bound("<", "8")))
        self.assertTrue(states("Normal range: 34-66", bound("from", "34")))
        self.assertTrue(states("Normal range: 34-66", bound("to", "66")))
        self.assertTrue(states("between 34 and 66", bound("to", "66")))
        self.assertFalse(states("value 66 only", bound("to", "66")))
        self.assertFalse(states("Normal range: N < 18", bound("<", "8")))


class OperandValueTest(unittest.TestCase):
    def setUp(self) -> None:
        self.conn = sqlite3.connect(":memory:")
        self.conn.executescript(
            "CREATE TABLE t (cls TEXT, crp TEXT, n INTEGER);"
            "INSERT INTO t VALUES ('Safe','-',1),('Normal','+-',40),('Risky','<0.3',70),('Safe','0.5',2),('Safe','+',3);"
            "CREATE TABLE lab (val TEXT);"
            "INSERT INTO lab VALUES ('41.9'),('10.1'),('4.3'),('185'),('5.56'),(NULL);")
        self.measure = lambda table, column, probes=(): decide.stored_numbers(self.conn, table, column, 10, probes=probes)

    def test_numeric_bounds_on_a_class_column_lose_their_binding(self) -> None:
        bounds = [bound("from", "1", "Safe"), bound("to", "33", "Safe"), bound("from", "34", "Normal"),
                  bound("to", "66", "Normal"), bound("from", "67", "Risky"), bound("to", "100", "Risky")]
        r = decide.check_operand_values(rule(bounds=bounds, columns=["t.cls"],
                                             operands=[{"position": 1, "role": "value", "column": "t.cls"}]), self.measure)
        self.assertEqual(r["operands"], [])
        self.assertEqual(r["columns"], ["t.cls"])        # still the column the passage documents
        self.assertIn("stores no number", r["openQuestions"][0])
        self.assertIn("labels Normal, Risky, Safe", r["openQuestions"][0])

    def test_symbolic_values_beside_numbers_are_named(self) -> None:
        # symbolic normal values beside a numeric bound
        r = decide.check_operand_values(rule(operator="comparison", bounds=[bound("<", "1.0", inclusive=False)],
                                             columns=["t.crp"], quote="Normal range: N= -, +-, or N < 1.0",
                                             operands=[{"position": 1, "role": "value", "column": "t.crp"}]), self.measure)
        self.assertEqual(len(r["operands"]), 1)
        self.assertIn("4 of 5 non-NULL values", r["openQuestions"][0])
        self.assertIn("CAST(... AS REAL) does not reject them", r["openQuestions"][0])
        self.assertIn("`+-`, `-`", r["openQuestions"][1])
        self.assertNotIn("`+`,", r["openQuestions"][1])     # stored, but not named in the quote

    def test_numbers_stored_as_text_need_their_numeric_value(self) -> None:
        # every value is a number, written as text
        r = decide.check_operand_values(rule(operator="comparison", bounds=[bound("<", "8", inclusive=False)],
                                             columns=["lab.val"], quote="Normal range: N < 8",
                                             operands=[{"position": 1, "role": "value", "column": "lab.val"}]), self.measure)
        self.assertNotIn("openQuestions", r)
        self.assertEqual(len(r["operands"]), 1)
        text = r["requiredConversions"][0]
        self.assertIn("stores 5 of its 5 non-NULL values as numbers written as text", text)
        self.assertIn("`val < 8` holds for 5, `CAST(val AS REAL) < 8` for 2", text)
        self.assertIn("the stored `10.1` being one that differs", text)
        self.assertIn("CAST(`lab.val` AS REAL), which reads every stored value in full", text)

    def test_a_cast_reads_only_whole_numbers(self) -> None:
        self.assertEqual([decide._is_number(v) for v in ("8", " 8.5 ", "1e3", "<0.3", "1_000", "+-", "8 mg")],
                         [1, 1, 1, 0, 0, 0, 0])

    def test_a_numeric_column_raises_nothing(self) -> None:
        r = rule(bounds=[bound("<", "50")], columns=["t.n"], operands=[{"position": 1, "role": "value", "column": "t.n"}])
        self.assertIs(decide.check_operand_values(r, self.measure), r)


class DuplicateRelationshipTest(unittest.TestCase):
    def test_identical_records_are_kept_once_and_different_ones_refused(self) -> None:
        rel = {"kind": "relationship", "id": "mappings/a-b", "sourceTable": "a"}
        self.assertEqual(decide.drop_duplicate_relationships([rel, dict(rel), {"kind": "rule", "id": "x"}]),
                         [rel, {"kind": "rule", "id": "x"}])
        with self.assertRaises(ValueError):
            decide.drop_duplicate_relationships([rel, {**rel, "sourceTable": "c"}])


class CodeSummaryTest(unittest.TestCase):
    def test_a_disputed_meaning_is_marked_in_the_table_row(self) -> None:
        entries = [{"kind": "dictionary-entry", "table": "items", "column": "isCopy", "code": c, "meaning": m,
                    "lifecycle": "accepted", "page": "values/cards-col-isreprint", **extra}
                   for c, m, extra in ((0, "has not", {}), (1, "has not been", {"criticNotes": ["contradictory"]}))]
        line = renderer(entries).code_summaries("items")["isCopy"]
        self.assertIn("`1` = has not been (meaning disputed, see the values page)", line)
        self.assertNotIn("has not (meaning", line)


class NamingColumnTest(unittest.TestCase):
    def test_names_and_lookup_values_name_an_instance(self) -> None:
        for column, table, label in (("DisplayName", "users", "user"), ("name", "circuits", "circuit"),
                                     ("forename", "drivers", "driver"), ("f_name", "student", "student"),
                                     ("team_long_name", "Team", "team"), ("customerName", "customers", "customer"),
                                     ("Customer Names", "Customers", "customer"), ("power_name", "superpower", "superpower"),
                                     ("criteria_name", "ranking_criteria", "ranking criterion"),
                                     ("colour", "colour", "colour"), ("Sales Team", "Sales Team", "sales team"),
                                     ("State", "Regions", "state"), ("Title", "posts", "post")):
            self.assertTrue(decide.names_instance(column, table, label), column)

    def test_other_attributes_and_other_entities_names_do_not(self) -> None:
        for column, table, label in (("Location", "users", "user"), ("AboutMe", "users", "user"),
                                     ("AccountId", "users", "user"), ("WebsiteUrl", "users", "user"),
                                     ("OwnerDisplayName", "posts", "post"), ("LastEditorDisplayName", "posts", "post"),
                                     ("label", "molecule", "molecule"), ("Region", "Regions", "state"),
                                     ("City Name", "Store Locations", "store location"), ("driverRef", "drivers", "driver")):
            self.assertFalse(decide.names_instance(column, table, label), column)

    def test_the_concept_keeps_its_names_and_references(self) -> None:
        concept = {"kind": "concept", "label": "user", "table": "users",
                   "columns": ["users.DisplayName", "users.Location", "badges.UserId"],
                   "bindings": [{"column": "users.DisplayName", "role": "label", "records": "display name of the user"},
                                {"column": "users.Location", "role": "label", "records": "location of the user"},
                                {"column": "badges.UserId", "role": "reference", "records": "user who received the badge"}]}
        out = decide.drop_non_naming_labels([concept])[0]
        self.assertEqual([b["column"] for b in out["bindings"]], ["users.DisplayName", "badges.UserId"])
        self.assertEqual(out["columns"], ["users.DisplayName", "badges.UserId"])
        self.assertEqual(out["notNamingColumns"], [{"column": "users.Location", "records": "location of the user"}])

    def test_a_property_concept_is_left_as_it_is(self) -> None:
        prop = {"kind": "concept", "label": "email", "columns": ["a.email", "b.mail"],
                "bindings": [{"column": "a.email", "role": "label"}, {"column": "b.mail", "role": "label"}]}
        self.assertEqual(decide.drop_non_naming_labels([dict(prop)])[0], prop)


class OsMetadataTest(unittest.TestCase):
    def test_finder_files_are_not_content(self) -> None:
        self.assertTrue(is_os_metadata(Path("b/.DS_Store")))
        self.assertTrue(is_os_metadata(Path("b/._index.md")))
        self.assertFalse(is_os_metadata(Path("b/index.md")))


class ReviewFixesTest(unittest.TestCase):
    """The fixes of publication 2026-11-23b (docs/DECISIONS-2026-11-23.md §7)."""

    def test_formula_defines_only_its_left_hand_side(self):
        from pipeline.llm_states import _defines
        self.assertFalse(_defines("total price = Amount x Price", "transactions_1k.Price"))
        self.assertFalse(_defines("addressLine1 + addressLine2 = entire address", "customers.addressLine2"))
        self.assertTrue(_defines("pct_international_student = a / b", "university_year.pct_international_students"))
        self.assertTrue(_defines("student_staff_ratio = a / b", "university_year.student_staff_ratio"))

    def test_concept_names_words_and_things(self):
        from pipeline.llm_states import naming_issue
        self.assertIsNone(naming_issue("payment", "A payment is an amount that a customer paid on a date."))
        self.assertIn("table or column name", naming_issue("game_platform", "A release of a game on a platform."))
        self.assertIn("describes a table row", naming_issue("payment", "A single row records one payment."))
        self.assertIn("describes a table row", naming_issue("vote", "Each row records a vote on a post."))

    def test_a_remark_on_missing_documentation_is_no_description(self):
        from pipeline.llm_states import NOT_A_DESCRIPTION
        self.assertTrue(NOT_A_DESCRIPTION.search("The documented description is not useful, so the meaning is unclear."))
        self.assertTrue(NOT_A_DESCRIPTION.search("No documented description is available; its meaning is not stated."))
        self.assertFalse(NOT_A_DESCRIPTION.search("The altitude of the circuit in metres."))

    def test_code_conversion_with_a_code_list_is_dropped(self):
        conversion = rule(id="rules/c", operator="lookup-scale", operands=[{"position": 1, "column": "t.c"}])
        entry = {"kind": "dictionary-entry", "table": "t", "column": "c", "code": "0"}
        self.assertEqual(decide.drop_code_conversions([conversion, entry]), [entry])
        self.assertEqual(decide.drop_code_conversions([conversion]), [conversion])

    def test_same_computation_from_two_passages_is_one_rule(self):
        sql = 'CASE WHEN "s" >= 1 AND "s" <= 33 THEN \'Slow\' END'
        weak = rule(id="rules/speed", passage="p#s", quote="between 1-00", executionState="executable",
                    sqlExpression=sql, executionKind="class", lifecycle="accepted",
                    bounds=[bound("from", "1"), bound("to", "33")], formula="Slow: 1-33")
        strong = rule(id="rules/speed-class", passage="p#sc", quote="Slow: 1-33", executionState="executable",
                      sqlExpression=sql, executionKind="class", lifecycle="candidate",
                      bounds=[bound("from", "1"), bound("to", "33")], formula="Slow: 1-33")
        merged = decide.merge_duplicate_rules([weak, strong])
        self.assertEqual(len(merged), 1)
        self.assertEqual(merged[0]["passage"], "p#sc")
        self.assertEqual(merged[0]["alsoDocumentedIn"], [{"passage": "p#s", "quote": "between 1-00"}])
        self.assertEqual(merged[0]["lifecycle"], "candidate")

    def test_generic_notes_are_not_repeated(self):
        from pipeline.render import Renderer, _own_note
        self.assertEqual(_own_note("Model proposal without a source passage; not reviewed by the Critic."), "")
        self.assertEqual(_own_note("Model proposal without a source passage. 3 values were not found."),
                         "3 values were not found.")
        self.assertEqual(Renderer.rationale({"supportNote": "Model proposal without a source passage.",
                                             "criticNotes": ["x"]}), "Critic: x")


if __name__ == "__main__":
    unittest.main()
