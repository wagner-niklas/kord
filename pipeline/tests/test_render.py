"""Unit tests for the deterministic parts of rendering and measurement. They need no model
and no benchmark data: a small in-memory SQLite database stands in for a real one.

  .venv/bin/python -m unittest pipeline.tests.test_render -v
"""
from __future__ import annotations

import json
import sqlite3
import unittest
from pathlib import Path
from types import SimpleNamespace

from pipeline.config import DEFAULT_POLICIES, PROFILE_DIR, Limits
from pipeline.inventory import COLUMN_PROFILE_SQL, column_profile_template, quote_ident
from pipeline.joins import fill_measurement_template, measurement_sql, measurement_template
from pipeline.render import Renderer, _decimal_text, _md_escape, _num, _short, check_templates, policy_findings, policy_meaning


def renderer(decided: list | None = None, profiles: dict | None = None, tables: list | None = None) -> Renderer:
    """A Renderer with only what the tested methods read."""
    r = Renderer.__new__(Renderer)
    r.ctx = SimpleNamespace(cfg=SimpleNamespace(limits=Limits(), policies=DEFAULT_POLICIES),
                            profiles=profiles or {}, struct={"tables": tables or []})
    r.decided = decided or []
    return r


class DecimalTest(unittest.TestCase):
    def test_canonical_decimal_text(self) -> None:
        self.assertEqual([_decimal_text(x) for x in ("140", "2", "0.95", "1.50", "1e3", "-0.5", "abc")],
                         ["140.0", "2.0", "0.95", "1.5", "1000.0", "-0.5", "abc"])

    def test_real_values_keep_every_digit(self) -> None:
        self.assertEqual(_num(120166.58), {"@value": "120166.58", "@type": "xsd:decimal"})
        self.assertEqual(_num(42.0210642478255)["@value"], "42.0210642478255")
        self.assertEqual((_num(float("inf")), _num(5), _num("x")), ("inf", 5, "x"))


class CellTest(unittest.TestCase):
    def test_a_cell_never_breaks_and_long_text_is_cut(self) -> None:
        self.assertEqual(_md_escape("a|b\r\nc\rd\ne"), "a\\|b c d e")
        self.assertEqual(_short("x" * 50), "x" * 40 + "…")
        self.assertEqual((_short(None), _short(7), _short("ok")), ("", "7", "ok"))

    def test_counterexample_is_readable_in_text_and_header(self) -> None:
        example = {"kind": "orphan", "value": [15]}
        self.assertEqual(Renderer.counterexample_text(example), "Example of a value without a match: `15`.")
        self.assertEqual(Renderer.counterexample_text(example, markdown=False), "Example of a value without a match: 15.")


class TemplateTest(unittest.TestCase):
    def test_published_templates_are_the_queries_that_run(self) -> None:
        check_templates(Limits().top_values)          # raises on a drift between vocab.jsonld and code

    def test_relationship_template_reproduces_the_measurement(self) -> None:
        filled = fill_measurement_template(measurement_template(), "order lines", "orders", "order id", "id")
        self.assertEqual(filled, measurement_sql("order lines", "orders", [("order id", "id")]))

    def test_column_template_runs_and_counts(self) -> None:
        conn = sqlite3.connect(":memory:")
        self.addCleanup(conn.close)
        conn.executescript("CREATE TABLE t (c TEXT); INSERT INTO t VALUES ('a'), ('A '), ('b'), (NULL), ('a');")
        sql = [q.format(column=quote_ident("c"), table=quote_ident("t"), top=10) for q in COLUMN_PROFILE_SQL]
        self.assertEqual(conn.execute(sql[0]).fetchone(), (5, 1, 3))           # rows, NULLs, distinct
        self.assertEqual(conn.execute(sql[1]).fetchone(), ("A ", "b"))         # minimum, maximum
        self.assertEqual(conn.execute(sql[2]).fetchall()[0], ("a", 2))         # most frequent value
        self.assertEqual(conn.execute(sql[4]).fetchone(), (2,))                # 'a' and 'A ' fold together
        self.assertIn("LIMIT 10", column_profile_template(10))


class RelationshipTextTest(unittest.TestCase):
    MEASURED = dict(sourceRowCount=8, nullKeyRowCount=1, orphanRowCount=0, matchedSourceRowCount=7, targetRowCount=8,
                    targetDistinctKeyCount=8, targetNullKeyRowCount=0, sourceDistinctKeyCount=3, matchedDistinctKeyCount=3)

    def test_titles_name_columns_and_composite_keys(self) -> None:
        self.assertEqual(Renderer.relationship_title({"sourceTable": "a", "targetTable": "b", "pairs": [["x", "y"]]}),
                         "a.x → b.y")
        self.assertEqual(Renderer.relationship_title({"sourceTable": "a", "targetTable": "b",
                                                      "pairs": [["x", "x"], ["r", "r"]]}), "a (x, r) → b (x, r)")

    def test_join_facts_for_a_self_reference(self) -> None:
        lines = Renderer.join_facts({"sourceTable": "e", "targetTable": "e", "pairs": [["boss", "id"]]}, self.MEASURED)
        self.assertEqual(lines[0], "- `e` has 8 rows; 1 with NULL in `boss` matches nothing.")
        self.assertIn("at most one referenced row", lines[2])

    def test_join_facts_warn_when_the_target_key_repeats(self) -> None:
        m = {**self.MEASURED, "nullKeyRowCount": 0, "orphanRowCount": 2, "matchedSourceRowCount": 6, "targetDistinctKeyCount": 5}
        lines = Renderer.join_facts({"sourceTable": "a", "targetTable": "b", "pairs": [["x", "y"]]}, m)
        self.assertIn("2 do not, so an inner join drops them", lines[1])
        self.assertIn("can multiply rows", lines[2])

    def test_policy_texts(self) -> None:
        required, optional = DEFAULT_POLICIES
        self.assertTrue(policy_meaning(required).endswith("so an inner join keeps every row."))
        self.assertIn("at least 95% of the keys", policy_meaning(optional))
        self.assertEqual(policy_findings(["row-coverage-below-policy", "unknown-code"]),
                         "too few referring rows find a match (`row-coverage-below-policy`); unknown-code (`unknown-code`)")


class FrequentValueTest(unittest.TestCase):
    @staticmethod
    def info(values: list, distinct: int, rows: int, nulls: int = 0, **extra) -> dict:
        return {"frequentValues": values, "distinctCount": distinct, "populationSize": rows, "nullCount": nulls, **extra}

    def test_complete_list_up_to_ten_values(self) -> None:
        shown, complete = renderer().frequent_values(self.info([["b", 5], ["a", 3]], 2, 8))
        self.assertEqual((shown, complete), ([["b", 5], ["a", 3]], True))

    def test_identifiers_and_rare_values_are_not_listed(self) -> None:
        unique = [[f"id{i}", 1] for i in range(10)]
        self.assertEqual(renderer().frequent_values(self.info(unique, 100, 100))[0], [])
        many = [[f"v{i}", 2] for i in range(10)]
        self.assertEqual(renderer().frequent_values(self.info(many, 30, 60), key_column=True)[0], [])
        self.assertEqual(renderer().frequent_values(self.info([["v", 3]] + many[1:], 900, 1000))[0], [])

    def test_spelling_examples_of_a_long_tail_text_column(self) -> None:
        values = [["SUBWAY", 287], ["DUNKIN", 161], ["7-ELEVEN", 82], ["X", 1]] + [[f"v{i}", 1] for i in range(6)]
        shown, complete = renderer().frequent_values(self.info(values, 23341, 31642))
        self.assertEqual((shown, complete), ([["SUBWAY", 287], ["DUNKIN", 161], ["7-ELEVEN", 82]], False))

    def test_code_coverage_names_undocumented_values(self) -> None:
        r = renderer(profiles={"t": {"columns": {"c": self.info([[0, 70], [100, 5]], 2, 75)}}})
        self.assertEqual(r.code_coverage("t", "c", ["100"]),
                         ("The column stores 2 distinct values; 1 of them has no documented code here: `0` (70 rows).", False))
        self.assertTrue(r.code_coverage("t", "c", ["0", "100"])[1])


class RuleGrainTest(unittest.TestCase):
    def test_grain_from_keys(self) -> None:
        tables = [{"name": "Recipe", "primaryKey": ["id"]}, {"name": "Nutrition", "primaryKey": ["recipe_id"]},
                  {"name": "registration", "primaryKey": ["course_id", "student_id"]}, {"name": "student", "primaryKey": ["id"]}]
        recipe = {"kind": "concept", "id": "concepts/recipe", "table": "Recipe", "label": "recipe"}
        student = {"kind": "concept", "id": "concepts/student", "table": "student", "label": "student"}
        full = {"sourceRowCount": 10, "nullKeyRowCount": 0, "orphanRowCount": 0, "targetRowCount": 5,
                "targetDistinctKeyCount": 5}
        rels = [{"kind": "relationship", "sourceTable": "Nutrition", "targetTable": "Recipe", "pairs": [["recipe_id", "id"]],
                 "lifecycle": "accepted", "measurement": full},
                {"kind": "relationship", "sourceTable": "registration", "targetTable": "student", "pairs": [["student_id", "id"]],
                 "lifecycle": "accepted", "measurement": full}]
        r = renderer(decided=[recipe, student, *rels], tables=tables)
        self.assertIs(r.rule_grain({"columns": ["Nutrition.sodium"]})[0], recipe)          # whole key refers to Recipe
        self.assertIs(r.rule_grain({"columns": ["registration.grade"], "groupBy": ["registration.student_id"]})[0], student)
        self.assertIsNone(r.rule_grain({"columns": ["registration.grade"]})[0])           # rows of no concept
        self.assertIsNone(r.rule_grain({"columns": ["Recipe.a", "Nutrition.b"]})[0])      # several tables

    def test_grain_needs_an_established_relationship(self) -> None:
        tables = [{"name": "Recipe", "primaryKey": ["id"]}, {"name": "Nutrition", "primaryKey": ["recipe_id"]}]
        recipe = {"kind": "concept", "id": "concepts/recipe", "table": "Recipe", "label": "recipe"}
        full = {"sourceRowCount": 10, "nullKeyRowCount": 0, "orphanRowCount": 0, "targetRowCount": 5,
                "targetDistinctKeyCount": 5}
        weakened = {"candidate": ("lifecycle", "candidate"), "orphan": ("orphanRowCount", 1),
                    "NULL key": ("nullKeyRowCount", 1), "repeated target": ("targetDistinctKeyCount", 4),
                    "sampled": ("sampled", True), "inconclusive": ("inconclusive", True)}
        for case, (field, value) in weakened.items():
            rel = {"kind": "relationship", "sourceTable": "Nutrition", "targetTable": "Recipe",
                   "pairs": [["recipe_id", "id"]], "lifecycle": "accepted", "measurement": dict(full)}
            if field == "lifecycle":
                rel["lifecycle"] = value
            else:
                rel["measurement"][field] = value
            r = renderer(decided=[recipe, rel], tables=tables)
            with self.subTest(case):
                self.assertIsNone(r.rule_grain({"columns": ["Nutrition.sodium"]})[0])
                self.assertIsNone(r.rule_grain({"columns": ["Nutrition.sodium"], "groupBy": ["Nutrition.recipe_id"]})[0])


class MergeParallelRulesTest(unittest.TestCase):
    """The same documented rule on tables of the same structure becomes one rule."""
    TABLES = [{"name": n, "primaryKey": ["id"], "columns": [{"name": "id", "sqlType": "INTEGER"},
                                                           {"name": "Profit", "sqlType": "REAL"}]}
              for n in ("central", "east", "west")] + \
             [{"name": "other", "primaryKey": ["id"], "columns": [{"name": "id", "sqlType": "INTEGER"},
                                                                 {"name": "Profit", "sqlType": "TEXT"}]}]
    PASSAGES = {f"p-{n}": "deficiency: if the value is negative" for n in ("central", "east", "west", "other")}

    def rule(self, table: str, rid: str, **changes: object) -> dict:
        r = {"kind": "rule", "id": rid, "label": "negative profit", "formula": "if the value is negative",
             "operator": "comparison", "columns": [f"{table}.Profit"], "groupBy": [], "conditions": [],
             "operands": [{"position": 1, "role": "value", "column": f"{table}.Profit"}],
             "bounds": [{"comparison": "<", "value": "0", "inclusive": False, "label": None}],
             "quote": "if the value is negative", "passage": f"p-{table}", "unit": f"{table}.Profit",
             "lifecycle": "candidate", "evidenceBasis": "documented", "extractionMethod": "model-extraction",
             "quoteIntegrity": "passed"}
        r.update(changes)
        return r

    def merge(self, records: list) -> list:
        from pipeline.decide import merge_parallel_rules
        return merge_parallel_rules(records, self.TABLES, self.PASSAGES)

    def test_wording_differs_structure_agrees(self) -> None:
        # east and west share the wording (the majority); central words it differently
        out = self.merge([self.rule("west", "rules/negative-profit-2", bounds=[
                              {"comparison": "<", "value": "0.0", "inclusive": False, "label": None}]),
                          self.rule("central", "rules/deficiency", label="deficiency", quote="deficiency: if the value is negative",
                                    operands=[{"position": 1, "role": "profit", "column": "central.Profit"}]),
                          self.rule("east", "rules/negative-profit")])
        self.assertEqual(len(out), 1)
        r = out[0]
        self.assertEqual((r["id"], r["label"], r["quote"]), ("rules/negative-profit", "negative profit", "if the value is negative"))
        self.assertEqual(r["appliesToEachTable"], ["central", "east", "west"])            # schema order
        self.assertEqual(r["operands"][0]["columns"], ["central.Profit", "east.Profit", "west.Profit"])
        self.assertEqual(r["passages"], ["p-central", "p-east", "p-west"])
        self.assertEqual(sorted(r["mergedFrom"]), ["rules/deficiency", "rules/negative-profit", "rules/negative-profit-2"])

    def test_no_merge_where_structure_source_or_table_differs(self) -> None:
        cases = {
            "other bound": [self.rule("central", "a"), self.rule("east", "b", bounds=[
                {"comparison": "<=", "value": "0", "inclusive": True, "label": None}])],
            "other passage text": [self.rule("central", "a"), self.rule("east", "b", passage="p-x")],
            "table of another structure": [self.rule("central", "a"), self.rule("other", "b")],
            "two rules of one table": [self.rule("central", "a"), self.rule("central", "b")],
            "another check axis": [self.rule("central", "a"), self.rule("east", "b", dataCrossCheck="failed")],
        }
        self.PASSAGES = {**self.PASSAGES, "p-x": "something else"}
        for case, records in cases.items():
            with self.subTest(case):
                self.assertEqual(len(self.merge(records)), 2)

    def test_merged_rule_is_a_candidate_if_any_member_is_and_keeps_every_note(self) -> None:
        out = self.merge([self.rule("central", "a", lifecycle="accepted", dataCrossCheck=None, criticNotes=["n1"]),
                          self.rule("east", "b", lifecycle="candidate", dataCrossCheck=None)])
        self.assertEqual((out[0]["lifecycle"], out[0]["criticNotes"]), ("candidate", ["central: n1"]))


class NamedColumnsTest(unittest.TestCase):
    def test_a_documented_formula_binds_the_columns_it_names(self) -> None:
        from pipeline.decide import bind_named_columns
        tables = [{"name": "customers", "columns": [{"name": c} for c in ("id", "addressLine1", "addressLine2", "Sales")]},
                  {"name": "offices", "columns": [{"name": "addressLine1"}]}]
        rules = [{"kind": "rule", "operator": "documented-only", "unit": "customers.addressLine2",
                  "formula": "ADDRESSLINE1 + addressLine2 = entire address; the id is ignored",
                  "columns": ["customers.addressLine2"]},
                 {"kind": "rule", "operator": "comparison", "unit": "customers.Sales", "formula": "Sales > 0",
                  "columns": ["customers.Sales"]}]
        out = bind_named_columns(rules, tables)
        self.assertEqual(out[0]["columns"], ["customers.addressLine2", "customers.addressLine1"])   # not id, not offices
        self.assertEqual(out[1]["columns"], ["customers.Sales"])            # a rule with operands keeps its binding


class RuleTitleTest(unittest.TestCase):
    def test_variants_of_one_rule_in_one_table_get_their_columns(self) -> None:
        k12 = {"kind": "rule", "id": "rules/rate", "label": "eligible free rate",
               "columns": ["frpm.Enrollment (K-12)", "frpm.Free Meal Count (K-12)"]}
        ages = {"kind": "rule", "id": "rules/rate-2", "label": "eligible free rate",
                "columns": ["frpm.Enrollment (Ages 5-17)", "frpm.Free Meal Count (Ages 5-17)"]}
        other = {"kind": "rule", "id": "rules/rate-3", "label": "eligible free rate", "columns": ["schools.Rate"]}
        r = renderer(decided=[k12, ages, other])
        titles = [r.rule_title(x) for x in (k12, ages, other)]
        self.assertEqual(titles, ["eligible free rate (Enrollment (K-12), Free Meal Count (K-12))",
                                  "eligible free rate (Enrollment (Ages 5-17), Free Meal Count (Ages 5-17))",
                                  "eligible free rate (schools)"])
        self.assertEqual(len(set(titles)), 3)


class TruncatedAnswerTest(unittest.TestCase):
    def test_an_answer_cut_at_the_output_limit_is_named_as_such(self) -> None:
        import tempfile
        from pathlib import Path
        from pipeline.config import Budget, Limits
        from pipeline.llm import AnswerTruncated, LLMClient, LLMError
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        cfg = SimpleNamespace(work_dir=Path(directory.name), llm_mode="live", model="m", limits=Limits(),
                              budget=Budget(), base_url="http://x/v1", api_key="k")
        client = LLMClient(cfg)
        for finish, expected in (("length", AnswerTruncated), ("stop", LLMError)):
            client._call_endpoint = lambda request, max_output, f=finish: ('{"concepts": [{"label": "sch', 10, f)
            with self.assertRaises(expected) as caught:
                client.ask("concepts", {"database_name": "d", "tables": [], "columns": [], "relationships": [], "shared_property_candidates": "(none)"})
            self.assertEqual(type(caught.exception), expected)
        self.assertIn("finish reason stop", str(caught.exception))


class CutAnswerRecoveryTest(unittest.TestCase):
    def test_a_concept_proposed_by_two_table_groups_is_published_once(self) -> None:
        from pipeline.llm_states import _add_concept

        def concept(unit: str, *columns: str, label: str = "Player", table: str | None = "Player") -> dict:
            return {"kind": "concept", "label": label, "definition": f"from {unit}", "table": table, "unit": unit,
                    "columns": list(columns), "bindings": [{"column": c, "role": "reference", "records": "x"}
                                                           for c in columns]}
        out = {"records": []}
        _add_concept(out, concept("database-1", "Match.home_player_1"))
        _add_concept(out, concept("database-2", "Match.home_player_1", "Player_Attributes.player_api_id",
                                  label="player"))
        _add_concept(out, concept("database-2", "Match.home_team_api_id", label="team", table="Team"))
        self.assertEqual([(r["label"], r["table"]) for r in out["records"]], [("Player", "Player"), ("team", "Team")])
        first = out["records"][0]
        self.assertEqual(first["definition"], "from database-1")                  # the first answer's wording
        self.assertEqual(first["columns"], ["Match.home_player_1", "Player_Attributes.player_api_id"])
        self.assertEqual(first["alsoProposedIn"], ["database-2"])

    def test_a_critic_chunk_whose_answer_is_cut_is_halved(self) -> None:
        from pipeline.config import Limits
        from pipeline.llm import AnswerTruncated
        from pipeline.llm_states import critic

        class Model:
            sizes: list[int] = []

            def ask(self, prompt, fields, **kwargs):
                records = fields["records"]
                self.sizes.append(len(records))
                if len(records) > 1:
                    raise AnswerTruncated("answer cut at the output limit (0 characters received)")
                return {"verdicts": [{"record_id": records[0]["id"], "verdict": "ok"}]}

        ctx = SimpleNamespace(cfg=SimpleNamespace(limits=Limits()), db_name="d", passages=[], profiles={},
                              struct={"tables": []}, llm=Model(), llm_errors=[], feedback={})
        decided = [{"id": f"tables/t#claim-{i}", "kind": "table-claim", "lifecycle": "candidate",
                    "evidenceBasis": "documented", "extractionMethod": "model-extraction", "text": f"claim {i}"}
                   for i in range(4)]
        out = critic(ctx, decided)
        self.assertEqual(out["coverage"]["completed"], 4)
        self.assertEqual(out["coverage"]["missing"], [])
        self.assertTrue(all(e["truncated"] for e in ctx.llm_errors))


class ReviewAndCodesTest(unittest.TestCase):
    def test_a_statement_without_critic_verdict_is_published_as_candidate(self) -> None:
        from pipeline.decide import mark_unreviewed
        decided = [{"id": "values/t-col-c#code-a", "kind": "dictionary-entry", "lifecycle": "accepted",
                    "evidenceBasis": "documented"},
                   {"id": "rules/r", "kind": "rule", "lifecycle": "candidate", "evidenceBasis": "documented"},
                   {"id": "values/t-col-c#code-b", "kind": "dictionary-entry", "lifecycle": "accepted",
                    "evidenceBasis": "documented"}]
        mark_unreviewed(decided, ["values/t-col-c#code-a", "rules/r"])
        self.assertEqual([r["lifecycle"] for r in decided], ["candidate", "candidate", "accepted"])
        self.assertIn("no verdict", Renderer.rationale(decided[0]))
        self.assertNotIn("criticNotes", decided[2])

    def test_documented_codes_stand_in_the_column_row(self) -> None:
        entries = [{"kind": "dictionary-entry", "table": "bond", "column": "bond_type", "code": code, "meaning": meaning,
                    "lifecycle": "accepted", "page": "values/bond-col-bond-type"}
                   for code, meaning in (("-", "single"), ("=", "double"), ("#", "triple"))]
        entries[2]["lifecycle"] = "candidate"
        renderer = SimpleNamespace(decided=entries, value_text=Renderer.value_text, CODES_IN_ROW=2)
        self.assertEqual(Renderer.code_summaries(renderer, "bond"), {"bond_type":
            "documented codes: `-` = single; `=` = double; … 1 more ([all 3 codes](../values/bond-col-bond-type.md))"})
        renderer.CODES_IN_ROW = 12
        self.assertIn("`#` = triple (candidate) ([codes with quotes]", Renderer.code_summaries(renderer, "bond")["bond_type"])


class SemanticLayerTest(unittest.TestCase):
    def setUp(self) -> None:
        def rel(source: str, column: str, target: str, rows: int, keys: int) -> dict:
            return {"kind": "relationship", "id": f"mappings/{source}-{column}-to-{target}", "sourceTable": source,
                    "targetTable": target, "pairs": [[column, "id"]], "lifecycle": "accepted", "source": "declared",
                    "measurement": {"sourceRowCount": rows, "nullKeyRowCount": 0, "sourceDistinctKeyCount": keys}}
        driver = {"kind": "concept", "id": "concepts/driver", "label": "driver", "table": "drivers",
                  "definition": "A driver.", "lifecycle": "candidate",
                  "bindings": [{"column": "drivers.surname", "role": "label", "records": "family name of the driver"},
                               {"column": "results.driverId", "role": "reference",
                                "records": "driver who achieved the race result."}]}
        self.decided = [driver, rel("results", "driverId", "drivers", 100, 20), rel("results", "raceId", "races", 100, 50),
                        rel("results", "constructorId", "constructors", 100, 10), rel("races", "circuitId", "circuits", 50, 5)]
        self.r = SimpleNamespace(decided=self.decided, t_slug={t: t for t in ("drivers", "results", "races",
                                 "constructors", "circuits")}, value_text=Renderer.value_text, ROLE_WORDS=Renderer.ROLE_WORDS)
        self.r.concept_title = lambda c: c["label"]
        self.r.relationship_meaning = lambda rel: Renderer.relationship_meaning(self.r, rel)
        self.r.words = Renderer.words
        self.r.original_spelling = {}
        self.r.name_words = lambda name: Renderer.name_words(self.r, name)
        self.r.predicate = lambda rel: Renderer.predicate(self.r, rel)

    def test_a_relationship_takes_its_meaning_from_the_reference_binding(self) -> None:
        concept, text = Renderer.relationship_meaning(self.r, self.decided[1])
        self.assertEqual((concept["id"], text), ("concepts/driver", "driver who achieved the race result"))
        self.assertIsNone(Renderer.relationship_meaning(self.r, self.decided[2]))      # no concept for races
        self.assertEqual(Renderer.meaning_suffix(self.r, self.decided[1]),
                         ": *driver* (inverse *results*), the `drivers` row is the driver who achieved the race "
                         "result ([driver](../concepts/driver.md))")

    def test_a_relationship_is_a_predicate_named_by_its_concept_or_its_column(self) -> None:
        self.assertEqual(Renderer.words("home_team_api_id"), "home team api id")
        self.assertEqual(Renderer.words("lapTimes"), "lap times")
        p = Renderer.predicate(self.r, self.decided[2])                       # results.raceId, no concept
        self.assertEqual((p["label"], p["inverse"], p["basis"]), ("race", "results", "column-name"))
        # PostgreSQL folds `reportsTo` to `reportsto`; the SQLite twin's spelling keeps the words
        self.r.original_spelling = {"reportsto": "reportsTo"}
        self.assertEqual(self.r.name_words("reportsto"), "reports to")
        self.r.original_spelling = {}
        self.decided[0]["bindings"][1].update({"roleName": "driver", "inverseName": "race results"})
        p = Renderer.predicate(self.r, self.decided[1])
        self.assertEqual((p["label"], p["inverse"], p["basis"], p["object"]["id"]),
                         ("driver", "race results", "concept-binding", "concepts/driver"))

    def test_a_table_page_shows_the_concept_roles_of_its_columns(self) -> None:
        entities, roles = Renderer.concept_roles(self.r, "results")
        self.assertEqual(entities, [])
        self.assertEqual(roles, {"driverId": ["refers to concept [driver](../concepts/driver.md): "
                                              "driver who achieved the race result (candidate); "
                                              "a driver is named by `drivers.surname`"]})
        entities, roles = Renderer.concept_roles(self.r, "drivers")
        self.assertEqual([e["id"] for e in entities], ["concepts/driver"])
        self.assertIn("surname", roles)

    def test_tables_reached_through_a_linking_table_are_listed_with_the_fan_out(self) -> None:
        self.assertEqual(Renderer.paths_through(self.r, "drivers"), [
            "- through [`results`](../tables/results.md) to [`constructors`](../tables/constructors.md), "
            "[`races`](../tables/races.md); `results` rows per `drivers` row that has any "
            "(`results.driverId`: 5.0 on average)."])
        self.assertEqual(Renderer.paths_through(self.r, "circuits"), [])   # races refers to nothing else


class AggregationCheckTest(unittest.TestCase):
    def setUp(self) -> None:
        from pipeline.inventory import TimedQuery
        conn = sqlite3.connect(":memory:")
        conn.executescript("""
            CREATE TABLE standings (driver INTEGER, race INTEGER, points REAL, position INTEGER);
            INSERT INTO standings VALUES (1, 1, 10, 1), (1, 2, 18, 1), (1, 3, 25, 2),
                                         (2, 1, 8, 2), (2, 2, 18, 2), (2, 3, 33, 1);
            CREATE TABLE school (free INTEGER, enrolled INTEGER, share REAL, pct REAL);
            INSERT INTO school VALUES (5, 10, 0.5, 50.0), (1, 3, 0.3333, 33.33), (0, 0, NULL, NULL), (2, 8, 0.9, 90.0);
        """)
        self.run = TimedQuery(conn, 10)

    def check(self, table: str, column: str, **claim) -> dict:
        from pipeline.llm_states import aggregation_check
        return aggregation_check(self.run, table, column, {"aggregation": "non-additive", **claim})

    def test_a_running_total_must_not_decrease_per_entity(self) -> None:
        c = self.check("standings", "points", aggregation="semi-additive", over="race", per=["driver"], cumulative=True)
        self.assertEqual((c["result"], c["validValueCount"], c["populationSize"]), ("passed", 4, 4))
        c = self.check("standings", "position", aggregation="semi-additive", over="race", per=["driver"], cumulative=True)
        self.assertEqual((c["validValueCount"], c["populationSize"]), (3, 4))           # driver 2 drops from 2 to 1

    def test_a_rank_is_unique_within_its_group(self) -> None:
        c = self.check("standings", "position", rankWithin=["race"])
        self.assertEqual((c["result"], c["validValueCount"], c["populationSize"]), ("passed", 6, 6))
        c = self.check("standings", "position", rankWithin=["driver"])
        self.assertEqual(c["result"], "failed")                                        # driver 1 is first twice

    def test_a_ratio_is_recomputed_from_its_parts(self) -> None:
        c = self.check("school", "share", ratioOf=["free", "enrolled"])
        self.assertEqual((c["validValueCount"], c["populationSize"]), (2, 3))           # 0.9 is not 2/8; 0/0 untested
        c = self.check("school", "pct", ratioOf=["free", "enrolled"])                   # percent scale
        self.assertEqual((c["validValueCount"], c["populationSize"]), (2, 3))
        self.assertEqual(c["result"], "not-possible")                                   # between the two thresholds

    def test_the_scale_of_a_ratio_is_measured_not_assumed(self) -> None:
        from pipeline.inventory import TimedQuery
        db = sqlite3.connect(":memory:")
        db.executescript("""CREATE TABLE r (n INTEGER, d INTEGER, frac REAL, pct REAL, mixed REAL);
            INSERT INTO r VALUES (1, 4, 0.25, 25.0, 0.25), (3, 4, 0.75, 75.0, 75.0), (0, 5, 0.0, 0.0, 0.0),
                                 (1, 2, 0.5, 50.0, 0.5), (2, 5, 0.4, 40.0, 40.0);""")
        from pipeline.llm_states import aggregation_check
        run = TimedQuery(db, 10)
        check = lambda col: aggregation_check(run, "r", col, {"aggregation": "non-additive", "ratioOf": ["n", "d"]})  # noqa: E731
        self.assertEqual((check("frac")["result"], check("frac").get("scale")), ("passed", 1))
        self.assertEqual((check("pct")["result"], check("pct").get("scale")), ("passed", 100))
        mixed = check("mixed")
        self.assertNotEqual(mixed["result"], "passed")          # two scales: no single formula is confirmed
        self.assertNotIn("scale", mixed)
        # 99 fractions and one percentage of the same share
        db.execute("CREATE TABLE many (n INTEGER, d INTEGER, x REAL)")
        db.executemany("INSERT INTO many VALUES (?, ?, ?)", [(1, 4, 0.25)] * 99 + [(1, 4, 25.0)])
        rare = aggregation_check(run, "many", "x", {"aggregation": "non-additive", "ratioOf": ["n", "d"]})
        self.assertEqual((rare["result"], rare.get("scale"), rare["validValueCount"]), ("not-possible", None, 99))

    def test_one_state_per_entity_and_point_and_no_check_for_additive(self) -> None:
        c = self.check("standings", "points", aggregation="semi-additive", over="race", per=["driver"], cumulative=False)
        self.assertEqual(c["result"], "passed")
        self.assertEqual(self.check("standings", "points", aggregation="additive")["result"], "not-possible")


class AggregationParityTest(unittest.TestCase):
    """Only `aggregation` changed in the frontmatter, the body unchanged."""
    labels = {"tables/uy#col-num": "university_year.num_students", "tables/uy#col-year": "university_year.year",
              "tables/uy#col-uni": "university_year.university_id", "tables/s#col-f": "frpm.free",
              "tables/s#col-e": "frpm.enrolled"}

    def claim(self, **fields) -> dict:
        from pipeline.llm_states import aggregation_text
        plain = {"aggregation": fields["aggregation"], "over": fields.get("over"), "per": fields.get("per", []),
                 "cumulative": fields.get("cumulative"), "rankWithin": [], "ratioOf": fields.get("ratioOf"),
                 "ratioScale": fields.get("ratioScale")}
        node = {"@id": "tables/uy#col-num-aggregation", "aggregation": fields["aggregation"],
                "statement": aggregation_text(plain, "A state of the university.")}
        iri = {v.split(".", 1)[1]: k for k, v in self.labels.items()}
        if fields.get("over"):
            node["aggregatedOver"] = iri[fields["over"]]
        if fields.get("per"):
            node["aggregatedPer"] = [iri[c] for c in fields["per"]]
        if fields.get("cumulative") is not None:
            node["cumulative"] = fields["cumulative"]
        if fields.get("ratioOf"):
            node["ratioNumerator"], node["ratioDenominator"] = (iri[c] for c in fields["ratioOf"])
        if fields.get("ratioScale"):
            node["ratioScale"] = fields["ratioScale"]
        return node

    def test_every_structured_field_must_match_the_statement(self) -> None:
        from pipeline.validate import aggregation_mismatch
        good = self.claim(aggregation="semi-additive", over="year", per=["university_id"], cumulative=False)
        self.assertIsNone(aggregation_mismatch(good, self.labels))
        for change in ({"aggregation": "additive"}, {"cumulative": True}, {"aggregatedPer": []},
                       {"aggregatedOver": "tables/uy#col-uni"}):
            self.assertIsNotNone(aggregation_mismatch({**good, **change}, self.labels), change)
        ratio = self.claim(aggregation="non-additive", ratioOf=["free", "enrolled"], ratioScale=100)
        self.assertIsNone(aggregation_mismatch(ratio, self.labels))
        self.assertIn("100 * SUM(`free`) / SUM(`enrolled`)", ratio["statement"])
        for change in ({"ratioScale": 1}, {"ratioNumerator": "tables/s#col-e"}):
            self.assertIsNotNone(aggregation_mismatch({**ratio, **change}, self.labels), change)


class NamingColumnsTest(unittest.TestCase):
    def test_the_column_that_names_an_entity_is_found_from_schema_and_profile(self) -> None:
        from pipeline.decide import add_naming_columns, naming_columns

        def table(name, cols, pk):
            return {"name": name, "primaryKey": pk, "foreignKeys": [],
                    "columns": [{"name": c, "affinity": a} for c, a, _ in cols]}
        tables = [table("Recipe", [("recipe_id", "INTEGER", 9), ("title", "TEXT", 9), ("yield_unit", "TEXT", 2)], ["recipe_id"]),
                  table("customers", [("customerNumber", "INTEGER", 9), ("customerName", "TEXT", 9),
                                      ("contactFirstName", "TEXT", 8), ("contactLastName", "TEXT", 8)], ["customerNumber"]),
                  table("prof", [("prof_id", "INTEGER", 9), ("first_name", "TEXT", 9), ("last_name", "TEXT", 9)], ["prof_id"]),
                  table("orders", [("orderNumber", "INTEGER", 9), ("status", "TEXT", 2)], ["orderNumber"]),
                  table("genre", [("genre_name", "TEXT", 9)], ["genre_name"])]
        profiles = {t["name"]: {"columns": {c["name"]: {"populationSize": 10, "nullCount": 0, "distinctCount": d}
                                            for c, (_, _, d) in zip(t["columns"], cols)}}
                    for t, cols in zip(tables, [[("", "", 9), ("", "", 9), ("", "", 2)],
                                                [("", "", 9), ("", "", 9), ("", "", 8), ("", "", 8)],
                                                [("", "", 9), ("", "", 9), ("", "", 9)], [("", "", 9), ("", "", 2)],
                                                [("", "", 9)]])}
        ctx = SimpleNamespace(struct={"tables": tables}, profiles=profiles, outputs={"JoinMeasure": {"relationships": []}})
        pick = lambda t, label: [b["column"] for b in naming_columns(ctx, t, label)]  # noqa: E731
        self.assertEqual(pick("Recipe", "recipe"), ["Recipe.title"])
        self.assertEqual(pick("customers", "customer"), ["customers.customerName"])   # the entity's own name
        self.assertEqual(pick("prof", "professor"), ["prof.first_name", "prof.last_name"])
        self.assertEqual(pick("orders", "order"), [])                                  # nothing reads like a name
        self.assertEqual(pick("genre", "genre"), [])                                   # a key is no name column
        concept = {"kind": "concept", "table": "Recipe", "label": "recipe", "columns": ["Quantity.recipe_id"],
                   "bindings": [{"column": "Quantity.recipe_id", "role": "reference", "records": "recipe"}]}
        named = {**concept, "bindings": [*concept["bindings"], {"column": "Recipe.title", "role": "label", "records": "x"}]}
        add_naming_columns([concept, named], ctx)
        self.assertEqual(concept["columns"], ["Quantity.recipe_id", "Recipe.title"])
        self.assertIn("derived from the column name", concept["bindings"][-1]["records"])
        self.assertEqual(len(named["bindings"]), 2)                                      # the model's own stays alone


class QuotaTest(unittest.TestCase):
    def test_an_exhausted_quota_stops_the_run_and_hides_the_account(self) -> None:
        import io, tempfile, urllib.error, unittest.mock
        from pathlib import Path
        from pipeline.config import Budget, Limits
        from pipeline.llm import LLMClient, LLMConfigError, QuotaExhausted
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        cfg = SimpleNamespace(work_dir=Path(directory.name), llm_mode="live", model="m", limits=Limits(),
                              budget=Budget(), base_url="http://x/v1", api_key="k")
        client = LLMClient(cfg)
        body = b'{"error": "Daily request quota exceeded for user someone@example.org"}'
        error = urllib.error.HTTPError("http://x/v1", 429, "Too Many Requests", {}, io.BytesIO(body))
        with unittest.mock.patch("urllib.request.urlopen", side_effect=error), \
                unittest.mock.patch("time.sleep") as slept:
            with self.assertRaises(QuotaExhausted) as caught:
                client._call_endpoint({"model": "m", "system": "s", "user": "u"}, 100)
        self.assertIsInstance(caught.exception, LLMConfigError)          # build.run stops on it
        self.assertNotIn("example.org", str(caught.exception))
        slept.assert_not_called()                                         # no pointless retries


class NavigationTest(unittest.TestCase):
    def test_broken_files_and_anchors_are_found(self) -> None:
        import tempfile
        from pathlib import Path
        from pipeline.validate import broken_links
        root = Path(tempfile.mkdtemp())
        (root / "references").mkdir(); (root / "tables").mkdir()
        (root / "references" / "database-description.md").write_text("# Files\n\n## customers-country\n\ntext\n")
        (root / "index.md").write_text("## Policies\n\n- [t](tables/customers.md)\n")
        (root / "tables" / "customers.md").write_text(
            "[ok](../references/database-description.md#customers-country) "
            "[bad anchor](../references/database-description.md#customers-city) "
            "[missing](../tables/orders.md) [own section](../index.md#policies) "
            "[outside](../../elsewhere.md) [web](https://example.org/x.md)\n"
            "```\n[in code](nowhere.md)\n```\n")
        self.assertEqual(sorted(broken_links(root)), [
            "tables/customers.md: ../../elsewhere.md",
            "tables/customers.md: ../references/database-description.md#customers-city",
            "tables/customers.md: ../tables/orders.md"])

    def test_titles_are_unique_per_page_type(self) -> None:
        from pipeline.validate import duplicate_titles
        records = [{"@id": "tables/student", "type": "table", "title": "student", "page": "tables/student.md"},
                   {"@id": "concepts/student", "type": "concept", "title": "student", "page": "concepts/student.md"},
                   {"@id": "rules/rate", "type": "rule", "title": "eligible free rate (frpm)", "page": "rules/rate.md"},
                   {"@id": "rules/rate-2", "type": "rule", "title": "eligible free rate (frpm)", "page": "rules/rate-2.md"}]
        self.assertEqual(duplicate_titles(records), {"rule: eligible free rate (frpm)": ["rules/rate", "rules/rate-2"]})


class StrictYamlTest(unittest.TestCase):
    def test_repeated_keys_are_reported_at_any_depth(self) -> None:
        from pipeline.validate import _StrictLoader
        loader = _StrictLoader("operator: comparison\nbound:\n- {comparison: <=, comparison: <}\noperator: row-sum\n")
        data = loader.get_single_data()
        self.assertEqual(data["operator"], "row-sum")                    # what PyYAML would silently keep
        self.assertEqual(sorted(loader.duplicates), ["comparison (line 4)", "operator (line 5)"])


class BoundParityTest(unittest.TestCase):
    def test_a_bound_matches_its_text_as_a_number(self) -> None:
        from pipeline.validate import _same_bound
        # a range written as "1-00": the text keeps "00", the header holds 0
        self.assertTrue(_same_bound("value to 00", "value to ", "0", ""))
        self.assertTrue(_same_bound("Fast to 100 (inclusive)", "Fast to ", "100", " (inclusive)"))
        self.assertFalse(_same_bound("value to 00", "value to ", "100", ""))
        self.assertFalse(_same_bound("value to 0 (exclusive)", "value to ", "0", ""))
        self.assertFalse(_same_bound("value to 0", "value to ", "0", " (inclusive)"))
        self.assertFalse(_same_bound("Slow to 0", "value to ", "0", ""))
        self.assertFalse(_same_bound("value to n/a", "value to ", "0", ""))


class ConformanceTest(unittest.TestCase):
    """YAML 1.2 (YAML-LD, OKF v0.3 §4) and the OKF reserved files (docs/DECISIONS-2026-11-23.md)."""

    def test_strings_that_yaml_1_2_reads_as_numbers_are_quoted(self) -> None:
        import yaml
        from pipeline.render import _HeaderDumper
        from pipeline.validate import yaml12_divergences
        head = yaml.dump({"code": "08", "zip": "0028", "cds": "01100170109835", "version": "0.3", "word": "Little"},
                         Dumper=_HeaderDumper, sort_keys=False)
        self.assertEqual(yaml12_divergences(head), [])
        self.assertIn("code: '08'", head)
        self.assertIn("word: Little", head)
        self.assertEqual(yaml12_divergences("code: 08\nflag: yes\nok: '08'\n"), ["08", "yes"])

    def test_okf_reserved_files(self) -> None:
        import tempfile
        from pipeline.validate import okf_problems
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "tables").mkdir()
            (root / "tables/a.md").write_text("---\ntype: table\ntitle: a\n---\n\n# a\n")
            (root / "index.md").write_text("---\nokf_version: '0.3'\n---\n# x\n")
            (root / "log.md").write_text("# Bundle change log\n\n## 2026-11-23\n\n- **Build** run `r`.\n")
            self.assertEqual(okf_problems(root), [])
            (root / "log.md").write_text("# Bundle change log\n\n## Build run r\n")
            (root / "index.md").write_text("# x\n")
            (root / "tables/b.md").write_text("# no header\n")
            problems = " | ".join(okf_problems(root))
            for expected in ("no ISO 8601 date", "names no okf_version", "tables/b.md has no header"):
                self.assertIn(expected, problems)


class VocabularyTest(unittest.TestCase):
    def test_every_context_term_of_the_vocabulary_is_defined(self) -> None:
        context = json.loads((PROFILE_DIR / "context.jsonld").read_text())["@context"]
        graph = {e["@id"] for e in json.loads((PROFILE_DIR / "vocab.jsonld").read_text())["@graph"]}
        own = {v if isinstance(v, str) else v.get("@id") for k, v in context.items() if not k.startswith("@")}
        missing = sorted(t for t in own if isinstance(t, str) and t.startswith("kord:") and t not in graph)
        self.assertEqual(missing, [])


if __name__ == "__main__":
    unittest.main()
