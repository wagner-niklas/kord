"""A server dialect build takes the model answers of its SQLite twin (pipeline/twin.py): names
in the server's spelling, per-column answers whatever the cut into calls, unit answers only for
the same items, Critic verdicts only for the same dossier. No server and no model are needed."""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from pipeline import twin


def ctx_with(test: unittest.TestCase, twin_states: dict[str, dict]) -> tuple[SimpleNamespace, object]:
    tmp = tempfile.TemporaryDirectory()
    test.addCleanup(tmp.cleanup)
    work = Path(tmp.name)
    states = work / "twin-run" / "db" / "states"
    states.mkdir(parents=True)
    for state, output in twin_states.items():
        (states / f"{state}.json").write_text(json.dumps({"fingerprint": "x", "output": output}))
    struct = {"tables": [{"name": "employees", "columns": [{"name": "employeenumber"}, {"name": "reportsto"},
                                                         {"name": "jobtitle"}]},
                         {"name": "offices", "columns": [{"name": "officecode"}, {"name": "city"}]}]}
    ctx = SimpleNamespace(cfg=SimpleNamespace(twin_run="twin-run"), db_name="db", struct=struct,
                          twin_outputs={})
    return ctx, mock.patch.object(twin, "WORK_DIR", work)


class Answers(unittest.TestCase):
    def test_a_unit_answer_is_taken_for_the_same_items_in_the_server_spelling(self):
        ctx, patch = ctx_with(self, {"Concepts": {
            "answers": {"database": {"concepts": [{"label": "employee", "columns": [
                {"column": "employees.reportsTo", "role": "reference"}, {"column": "offices.officeCode", "role": "identifier"}]}]}},
            "asked": {"database": ["employees", "offices"]}}})
        with patch:
            taken = twin.answer(ctx, "Concepts", "database", ["offices", "employees"])
            self.assertEqual([b["column"] for b in taken["concepts"][0]["columns"]],
                             ["employees.reportsto", "offices.officecode"])
            self.assertIsNone(twin.answer(ctx, "Concepts", "database", ["employees"]))   # other items: the model

    def test_the_twins_not_shared_decisions_take_the_server_spelling(self):
        ctx, patch = ctx_with(self, {"Concepts": {
            "answers": {"database": {"concepts": [], "not_shared": [
                {"columns": ["employees.jobTitle", "offices.city"], "reason": "different things"}]}},
            "asked": {"database": ["employees", "offices"]}}})
        with patch:
            taken = twin.answer(ctx, "Concepts", "database", ["offices", "employees"])
        self.assertEqual(taken["not_shared"][0]["columns"], ["employees.jobtitle", "offices.city"])

    def test_the_twins_structure_decisions_take_the_server_spelling(self):
        ctx, patch = ctx_with(self, {"ConceptualModel": {
            "answers": {"database": {"decisions": [
                {"candidate": "parallel:Employees,Offices", "decision": "different", "from_table": "Employees",
                 "to_table": None, "reason": "x"}]}},
            "asked": {"database": ["parallel:Employees,Offices"]}}})
        with patch:
            taken = twin.answer(ctx, "ConceptualModel", "database", ["parallel:employees,offices"])
        self.assertEqual((taken["decisions"][0]["candidate"], taken["decisions"][0]["from_table"]),
                         ("parallel:employees,offices", "employees"))

    def test_a_server_without_a_table_takes_the_answer_without_that_table(self):
        ctx, patch = ctx_with(self, {"Concepts": {
            "answers": {"database": {"concepts": [
                {"label": "office", "columns": [{"column": "offices.officeCode", "role": "identifier"},
                                                {"column": "element.office", "role": "reference"}]},
                {"label": "element", "columns": [{"column": "element.id", "role": "identifier"}]}]}},
            "asked": {"database": ["element", "employees", "offices"]}}})
        with patch:
            taken = twin.answer(ctx, "Concepts", "database", ["employees", "offices"])
        self.assertEqual([(c["label"], [b["column"] for b in c["columns"]]) for c in taken["concepts"]],
                         [("office", ["offices.officecode"])])

    def test_per_column_answers_are_taken_whatever_the_cut_into_calls(self):
        ctx, patch = ctx_with(self, {"Dictionaries": {"answers": {
            "employees#1": {"table": "employees", "columns": [{"column": "jobTitle", "entries": [{"stored_value": "VP"}]}]},
            "employees#2": {"table": "employees", "columns": [{"column": "reportsTo", "entries": []}]}}}})
        with patch:
            taken = twin.answer(ctx, "Dictionaries", "employees", ["reportsto", "jobtitle"], "employees")
            self.assertEqual([c["column"] for c in taken["columns"]], ["reportsto", "jobtitle"])
            self.assertEqual(taken["columns"][1]["entries"], [{"stored_value": "VP"}])          # values unchanged
            self.assertIsNone(twin.answer(ctx, "Dictionaries", "employees", ["employeenumber"], "employees"))

    def test_names_in_backticks_take_the_server_spelling_but_quotes_stay_verbatim(self):
        ctx, patch = ctx_with(self, {"Gaps": {
            "answers": {"database": {"gaps": [{"question": "Who is `employees.reportsTo` in `Offices`? Is `jobTitle` coded?",
                                               "quote": "the `reportsTo` field", "affected": ["employees.reportsTo"]}]}},
            "asked": {"database": ["limit:5", "employees", "offices"]}}})
        with patch:
            gap = twin.answer(ctx, "Gaps", "database", ["limit:5", "employees", "offices"])["gaps"][0]
        self.assertEqual(gap["question"], "Who is `employees.reportsto` in `offices`? Is `jobtitle` coded?")
        self.assertEqual(gap["quote"], "the `reportsTo` field")
        self.assertEqual(gap["affected"], ["employees.reportsto"])

    def test_a_sqlite_build_has_no_twin(self):
        ctx = SimpleNamespace(cfg=SimpleNamespace(twin_run=""), db_name="db", twin_outputs={})
        self.assertIsNone(twin.states_dir(ctx))


class CriticVerdicts(unittest.TestCase):
    def test_a_verdict_is_taken_for_the_same_dossier_without_case_or_declared_schema(self):
        sqlite = {"id": "tables/employees#col-reportsto", "kind": "column-claim", "target": "employees.reportsTo",
                  "declaredSchema": {"columns": ["reportsTo INTEGER"]}, "text": "the manager"}
        server = {**sqlite, "target": "employees.reportsto", "declaredSchema": {"columns": ["reportsto bigint"]}}
        self.assertEqual(twin.critic_key(sqlite), twin.critic_key(server))
        self.assertNotEqual(twin.critic_key(sqlite), twin.critic_key({**server, "text": "the office"}))
        facts = {"id": "rules/profit", "columnFacts": {"products.MSRP": {}, "products.buyPrice": {"unit": "USD"}}}
        folded = {"id": "rules/profit", "columnFacts": {"products.msrp": {}, "products.buyprice": {"unit": "USD"}}}
        self.assertEqual(twin.critic_key(facts), twin.critic_key(folded))      # key order ignores case
        ctx, patch = ctx_with(self, {"Critic": {"answers": {"chunk-1": {"verdicts": [
            {"record_id": sqlite["id"], "verdict": "problem", "problem": "x"},     # invalid first
            {"record_id": sqlite["id"], "verdict": "ok"}]}},
            "asked": {"chunk-1": [twin.critic_key(sqlite)]}}})
        with patch:
            found = twin.critic_verdicts(ctx, lambda v: v["verdict"] == "ok")
        self.assertEqual(found[twin.critic_key(server)]["verdict"], "ok")


if __name__ == "__main__":
    unittest.main()
