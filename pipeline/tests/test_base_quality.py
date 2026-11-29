"""The quality fixes of 2026-11-20: references that HoPF's spanning selection drops, foreign
keys that BIRD's server dumps leave out, date and binary datatypes, native date columns, and
relationships without a concept; an endpoint that times out behind its proxy. No server and no
model are needed."""
from __future__ import annotations

import sqlite3
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from pipeline import fk_discovery, joins, sources
from pipeline.config import Limits
from pipeline.engines import SQLiteEngine
from pipeline.inventory import date_like, xsd_datatype


class NamedReferences(unittest.TestCase):
    def test_a_column_names_a_table_when_only_a_key_word_or_number_follows(self):
        named = fk_discovery.names_table
        for column, table, referenced in [("home_player_1", "Player", "player_api_id"), ("raceid", "races", "raceid"),
                                          ("ExcerptPostId", "posts", "Id"), ("league_id", "League", "id"),
                                          ("player_fifa_api_id", "Player", "player_fifa_api_id"),
                                          ("categoryId", "categories", "id"), ("box_no", "boxes", "no")]:
            self.assertTrue(named(column, table, referenced), column)
        for column, table, referenced in [("home_player_X1", "Player", "id"), ("PostHistoryTypeId", "posts", "Id"),
                                          ("team_fifa_api_id", "Player_Attributes", "id"), ("id", "Player", "id"),
                                          ("supervisor", "employee", "employee_id")]:
            self.assertFalse(named(column, table, referenced), column)

    def test_parallel_references_are_found_once_the_schema_is_connected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "d.sqlite"
            conn = sqlite3.connect(path)
            conn.executescript(
                "CREATE TABLE player(id INTEGER PRIMARY KEY, name TEXT);"
                "CREATE TABLE match(id INTEGER PRIMARY KEY, home_player_1 INTEGER, home_player_2 INTEGER,"
                " home_player_x1 INTEGER, league INTEGER);")
            conn.executemany("INSERT INTO player VALUES (?, ?)", [(i, f"p{i}") for i in range(100, 160)])
            conn.executemany("INSERT INTO match VALUES (?, ?, ?, ?, ?)",
                             [(i, 100 + i % 60, 100 + (i * 7) % 60, 1 + i % 9, 1) for i in range(1, 400)])
            conn.commit()
            conn.close()
            engine = SQLiteEngine(path)
            try:
                struct = engine.structure()
                found = fk_discovery.discover(engine, struct, joins.declared_relationships(struct), Limits())
            finally:
                engine.close()
        chosen = {(fk["dependent"][1], fk["referenced"][1]) for fk in found["foreignKeys"]}
        self.assertIn(("home_player_1", "id"), chosen)
        self.assertIn(("home_player_2", "id"), chosen)
        self.assertNotIn(("home_player_x1", "id"), chosen)   # a coordinate, not a player

    def test_hopf_choices_stay_when_a_name_names_another_table(self):
        def ind(dep, ref, score):
            return {"dependent": dep, "referenced": ref, "score": score, "key": f"{dep[0]}.{dep[1]} ⊆ {ref[0]}.{ref[1]}"}
        subtype = ind(("emailaddress", "businessentityid"), ("person", "businessentityid"), 0.9)
        root = ind(("emailaddress", "businessentityid"), ("businessentity", "businessentityid"), 0.8)
        pks = {("person", "businessentityid"), ("businessentity", "businessentityid")}
        fks, reasons = fk_discovery.named_references([subtype, root], [subtype], pks, set())
        self.assertEqual(fks, [subtype])
        self.assertEqual(reasons, {})


class OriginalSchema(unittest.TestCase):
    def test_foreign_keys_the_server_leaves_out_come_from_the_original_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "d.sqlite"
            conn = sqlite3.connect(path)
            conn.executescript("CREATE TABLE Employee(employee_id INTEGER PRIMARY KEY, supervisor INTEGER "
                               "REFERENCES Employee(employee_id));"
                               "CREATE TABLE Inspection(id INTEGER PRIMARY KEY, employee_id INTEGER "
                               "REFERENCES Employee(employee_id));")
            conn.close()
            # the server: lower-case names, one foreign key kept
            struct = {"tables": [
                {"name": "employee", "primaryKey": ["employee_id"], "uniqueKeys": [], "foreignKeys": [],
                 "columns": [{"name": "employee_id", "provenNotNull": True}, {"name": "supervisor", "provenNotNull": False}]},
                {"name": "inspection", "primaryKey": ["id"], "uniqueKeys": [],
                 "foreignKeys": [{"targetTable": "employee", "sourceColumns": ["employee_id"],
                                  "targetColumns": ["employee_id"], "targetResolved": True}],
                 "columns": [{"name": "id", "provenNotNull": True}, {"name": "employee_id", "provenNotNull": False}]}]}
            original = sources.original_schema(path, "sha", struct, {"employee": "employee", "inspection": "inspection"})
        self.assertEqual([p["id"] for p in original["passages"]],
                         ["references/original-schema#employee", "references/original-schema#inspection"])
        declared = joins.declared_relationships(struct)
        rels = joins.original_relationships(original, struct, declared)
        self.assertEqual([(r["id"], r["source"], r["pairs"]) for r in rels],
                         [("mappings/employee-supervisor-to-employee", "original-schema", [("supervisor", "employee_id")])])
        self.assertIsNone(joins.unpublished_reason(rels[0], {}))   # stated by the original schema


class OriginalKeys(unittest.TestCase):
    def test_keys_the_server_leaves_out_come_from_the_original_file_where_the_data_hold_them(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "d.sqlite"
            conn = sqlite3.connect(path)
            conn.executescript("CREATE TABLE schools(CDSCode TEXT PRIMARY KEY, name TEXT);"
                               "CREATE TABLE frpm(CDSCode TEXT PRIMARY KEY);"
                               "CREATE TABLE cards(id INTEGER PRIMARY KEY, uuid TEXT UNIQUE, code TEXT UNIQUE);")
            conn.close()
            # PostgreSQL: lower-case names, no primary key on schools, no unique keys on cards
            struct = {"tables": [
                {"name": "schools", "primaryKey": [], "uniqueKeys": [], "foreignKeys": [],
                 "columns": [{"name": "cdscode", "provenNotNull": False}, {"name": "name", "provenNotNull": False}]},
                {"name": "frpm", "primaryKey": [], "uniqueKeys": [["cdscode"]], "foreignKeys": [],
                 "columns": [{"name": "cdscode", "provenNotNull": False}]},
                {"name": "cards", "primaryKey": ["id"], "uniqueKeys": [], "foreignKeys": [],
                 "columns": [{"name": "id", "provenNotNull": True}, {"name": "uuid", "provenNotNull": False},
                             {"name": "code", "provenNotNull": False}]}]}
            checked = []

            def holds(table, columns, primary):
                checked.append((table, columns, primary))
                return columns != ["code"]          # the server's data repeat a code
            added = sources.original_keys(path, struct, holds)
        self.assertEqual(added, [{"table": "schools", "kind": "primaryKey", "columns": ["cdscode"]},
                                 {"table": "frpm", "kind": "primaryKey", "columns": ["cdscode"],
                                  "declaredByServerAs": "unique key"},
                                 {"table": "cards", "kind": "uniqueKey", "columns": ["uuid"]}])
        self.assertEqual(struct["tables"][0]["primaryKey"], ["cdscode"])
        self.assertTrue(struct["tables"][0]["columns"][0]["provenNotNull"])
        self.assertEqual((struct["tables"][1]["primaryKey"], struct["tables"][1]["uniqueKeys"]), (["cdscode"], []))
        self.assertEqual(struct["tables"][2]["uniqueKeys"], [["uuid"]])
        self.assertIn(("schools", ["cdscode"], True), checked)


class Datatypes(unittest.TestCase):
    def test_declared_date_and_binary_types_name_their_datatype(self):
        cases = {("DATE", "NUMERIC"): "xsd:date", ("DATETIME", "NUMERIC"): "xsd:dateTime",
                 ("timestamp with time zone", "NUMERIC"): "xsd:dateTime", ("date", "NUMERIC"): "xsd:date",
                 ("bytea", "BLOB"): "xsd:base64Binary", ("REAL", "REAL"): "xsd:double",
                 ("varchar(256)", "TEXT"): "xsd:string", ("datetext", "TEXT"): "xsd:string"}
        for (sql_type, affinity), datatype in cases.items():
            self.assertEqual(xsd_datatype({"sqlType": sql_type, "affinity": affinity}), datatype, sql_type)

    def test_a_native_date_column_counts_as_a_date(self):
        self.assertTrue(date_like({"temporalType": "declared date type; values as ISO 8601 text"}))
        self.assertTrue(date_like({"format": "YYYY-MM-DD"}))
        self.assertFalse(date_like({"minValue": 1}))


class DialectNeutralNames(unittest.TestCase):
    def test_an_expanded_name_that_only_splits_the_column_name_is_no_alias(self):
        from pipeline.sources import alias_adds_word, trivial_description
        self.assertFalse(alias_adds_word("userid", "User Id"))      # PostgreSQL folds `UserId`
        self.assertFalse(alias_adds_word("UserId", "User Id"))
        self.assertTrue(alias_adds_word("CreaionDate", "Creation Date"))
        self.assertTrue(alias_adds_word("cds", "California Department Schools"))
        self.assertTrue(trivial_description("user id", "userid", ""))
        self.assertFalse(trivial_description("the user who posted", "userid", ""))


    def test_join_discovery_scores_folded_names_by_their_original_spelling(self):
        # 2026-11-21: PostgreSQL's `transactionid` and `gasstationid` share no case boundary, so
        # their name similarity was 0.60 against 0.28 for SQLite's TransactionID/GasStationID
        def scores(tmp, names, spelling=None):
            path = Path(tmp) / f"d{len(list(Path(tmp).iterdir()))}.sqlite"   # file names ignore case on macOS
            conn = sqlite3.connect(path)
            conn.executescript(
                f"CREATE TABLE {names[0]}({names[1]} INTEGER PRIMARY KEY, Name TEXT);"
                f"CREATE TABLE {names[2]}({names[3]} INTEGER PRIMARY KEY, {names[1]} INTEGER);")
            conn.executemany(f"INSERT INTO {names[0]} VALUES (?, ?)", [(i, f"s{i}") for i in range(1, 200)])
            conn.executemany(f"INSERT INTO {names[2]} VALUES (?, ?)", [(i, 1 + i % 150) for i in range(1, 160)])
            conn.commit()
            conn.close()
            engine = SQLiteEngine(path)
            try:
                struct = engine.structure()
                found = fk_discovery.discover(engine, struct, [], Limits(), spelling)
            finally:
                engine.close()
            return sorted((i["key"].lower(), i["nameSimilarity"]) for i in found["audit"]["inclusionDependencies"])
        camel = ("GasStations", "GasStationID", "Transactions", "TransactionID")
        folded = tuple(n.lower() for n in camel)
        spelling = {"gasstations": "GasStations", "gasstations.gasstationid": "GasStationID", "gasstations.name": "Name",
                    "transactions": "Transactions", "transactions.transactionid": "TransactionID",
                    "transactions.gasstationid": "GasStationID"}
        with tempfile.TemporaryDirectory() as tmp:
            original = scores(tmp, camel)
            self.assertNotEqual(scores(tmp, folded), original)
            self.assertEqual(scores(tmp, folded, spelling), original)

    def test_descriptions_of_folded_columns_are_judged_by_the_original_spelling(self):
        with tempfile.TemporaryDirectory() as tmp:
            desc = Path(tmp) / "database_description"
            desc.mkdir()
            (desc / "posts.csv").write_text("original_column_name,column_name,column_description\n"
                                            "OwnerUserId,,owner user\n")
            struct = {"tables": [{"name": "posts", "columns": [{"name": "owneruserid"}]}]}
            guard = SimpleNamespace(read_bytes=lambda p: Path(p).read_bytes(), listdir=lambda d: sorted(Path(d).iterdir()))
            folded = sources.bird_sources(guard, Path(tmp), struct)["columns"]["posts.owneruserid"]
            spelled = sources.bird_sources(guard, Path(tmp), struct,
                                           {"posts.owneruserid": "OwnerUserId"})["columns"]["posts.owneruserid"]
        self.assertFalse(folded["trivial"])     # `owneruserid` is one word
        self.assertTrue(spelled["trivial"])     # "owner user" only repeats OwnerUserId


class DescriptionFiles(unittest.TestCase):
    def test_a_value_description_in_an_unnamed_column_is_kept_but_a_row_index_is_not(self):
        # financial account.csv: one comma too many moves the frequency codes past value_description
        with tempfile.TemporaryDirectory() as tmp:
            desc = Path(tmp) / "database_description"
            desc.mkdir()
            (desc / "account.csv").write_bytes(
                b"\xef\xbb\xbforiginal_column_name,column_name,column_description,data_format,value_description,\r\n"
                b"account_id,account id,the id of the account,integer,,\r\n"
                b'frequency,frequency,frequency of the acount,text,,"""POPLATEK MESICNE"" stands for monthly issuance\n'
                b'""POPLATEK TYDNE"" stands for weekly issuance"\r\n')
            (desc / "solution.csv").write_text(",original_column_name,column_name,column_description,data_format,"
                                               "value_description\n4,WasCompiled,,whether compiled,integer,0: no\n")
            struct = {"tables": [{"name": "account", "columns": [{"name": "account_id"}, {"name": "frequency"}]},
                                 {"name": "solution", "columns": [{"name": "WasCompiled"}]}]}
            guard = SimpleNamespace(read_bytes=lambda p: Path(p).read_bytes(), listdir=lambda d: sorted(Path(d).iterdir()))
            columns = sources.bird_sources(guard, Path(tmp), struct)["columns"]
        self.assertEqual(columns["account.frequency"]["valueDescription"],
                         '"POPLATEK MESICNE" stands for monthly issuance\n"POPLATEK TYDNE" stands for weekly issuance')
        self.assertEqual(columns["account.account_id"]["valueDescription"], "")
        self.assertEqual(columns["solution.WasCompiled"]["valueDescription"], "0: no")


class OpenPoints(unittest.TestCase):
    def test_a_measurement_with_a_documented_unit_or_a_date_with_few_values_is_no_code(self):
        from pipeline.llm_states import open_points
        loan = {"name": "loan", "primaryKey": ["loan_id"],
                "columns": [{"name": "loan_id", "affinity": "INTEGER"}, {"name": "duration", "affinity": "INTEGER"},
                            {"name": "status", "affinity": "TEXT"}, {"name": "date", "affinity": "TEXT"}]}
        values = {"populationSize": 682, "nullCount": 0, "distinctCount": 5}
        ctx = SimpleNamespace(
            struct={"tables": [loan]},
            sources={"columns": {"loan.duration": {"description": "loan duration", "valueDescription": "unit：month"},
                                 "loan.status": {"description": "repayment status"}}},
            profiles={"loan": {"columns": {"duration": values,
                                           "status": {**values, "frequentValues": [["A", 203], ["C", 403]]},
                                           "date": {**values, "frequentValues": [["1994-01-05", 3]],
                                                    "format": "YYYY-MM-DD"}}}},
            outputs={"JoinMeasure": {"relationships": []},
                     "Dictionaries": {"records": [{"kind": "column-claim", "field": "unit",
                                                   "table": "loan", "column": "duration"}]}})
        self.assertEqual(open_points(ctx)["coded or scaled values without documented meaning"], ["loan.status"])


class TextOrder(unittest.TestCase):
    def test_min_and_max_of_numbers_stored_as_text_are_marked(self):
        from pipeline.render import Renderer
        info = {"minValue": "100.615", "maxValue": "91.610", "storedAs": "number stored as text; in the first 1000 non-NULL values"}
        self.assertEqual(Renderer.bound(info, "maxValue"), "91.610 (as text)")
        self.assertEqual(Renderer.bound({"minValue": "Alonso"}, "minValue"), "Alonso")
        self.assertIn("not by size", Renderer.stored_note(info))

    def test_text_values_in_a_few_forms_are_measured_and_marked(self):
        from pipeline.inventory import value_shapes
        from pipeline.render import Renderer
        # formula_1 results.time: the winner's time, the others' gap
        shapes = value_shapes([("+0.7", 30), ("+19.570", 12), ("+8:22.19", 16), ("3:00:03.7", 9), ("1:31:18.555", 9)])
        self.assertEqual(shapes, {"forms": [["+0.7", 42], ["1:31:18.555", 18], ["+8:22.19", 16]], "rows": 76})   # a tie names the smaller value
        info = {"minValue": "+0.7", "maxValue": "3:00:03.7", "shapes": shapes}
        self.assertIn("like `+8:22.19` (16 rows)", Renderer.stored_note(info))
        self.assertEqual(Renderer.bound(info, "maxValue"), "3:00:03.7 (as text)")
        self.assertIsNotNone(value_shapes([("<40", 791), ("26.8", 754)]))              # thrombosis RF
        self.assertIsNone(value_shapes([("Alonso", 3), ("Vettel", 2)]))                # words have no digits
        self.assertIsNone(value_shapes([("TR000_1", 5), ("TR001_12", 4)]))             # every form has letters
        self.assertIsNone(value_shapes([(f"{i}-{chr(97 + i)}{i}", 1) for i in range(6)] +
                                       [("1", 1), ("1.5", 1), ("(1)", 1), ("1/2", 1), ("1+1", 1)]))   # too many forms

    def test_a_stored_value_that_lists_documented_codes_is_recognised(self):
        from pipeline.render import Renderer
        codes = {"arena", "mtgo", "paper"}
        self.assertTrue(Renderer.code_list("mtgo,paper", codes))
        self.assertTrue(Renderer.code_list("arena, mtgo, paper", codes))
        self.assertFalse(Renderer.code_list("paper", codes))
        self.assertFalse(Renderer.code_list("mtgo,shandalar", codes))
        self.assertFalse(Renderer.code_list(3, codes))


class ListedValues(unittest.TestCase):
    def test_a_value_listed_in_quotation_marks_is_its_own_quote(self):
        from pipeline.llm_states import listed_value
        text = 'value description: "Artifact", "Card", "Creature"'
        self.assertEqual(listed_value("Creature", text), '"Creature"')
        self.assertIsNone(listed_value("Art", text))            # part of a value is not the value
        self.assertIsNone(listed_value("vintage", "each value refers to different rules"))


class EndpointOutage(unittest.TestCase):
    """2026-11-20: the KIT proxy answered "Timeout connecting to server" as HTTP 400 for minutes;
    the builder treated it as a bad request, skipped the model steps and froze incomplete bundles."""

    def client(self):
        import io
        import urllib.error
        from types import SimpleNamespace
        from unittest import mock
        from pipeline import llm
        from pipeline.config import Budget
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        cfg = SimpleNamespace(work_dir=Path(tmp.name), llm_mode="live", model="m", limits=Limits(),
                              budget=Budget(), base_url="http://x/v1", api_key="k")
        for patch in (mock.patch.object(llm, "RETRY_WAITS", (0, 0, 0)), mock.patch.object(llm.time, "sleep")):
            patch.start()
            self.addCleanup(patch.stop)

        def outage():
            return urllib.error.HTTPError("http://x", 400, "Bad Request", {},
                                          io.BytesIO(b'{"detail":"Timeout connecting to server"}'))
        return llm.LLMClient(cfg), outage, mock, llm

    def test_a_proxy_timeout_is_transient_and_a_bad_request_is_not(self):
        from pipeline.llm import transient
        self.assertTrue(transient(400, '{"detail":"Timeout connecting to server"}'))
        self.assertTrue(transient(503, ""))
        self.assertFalse(transient(400, '{"detail":"unknown field response_format"}'))

    def test_a_short_outage_is_waited_out(self):
        client, outage, mock, llm = self.client()
        answer = mock.MagicMock()
        answer.__enter__.return_value.read.return_value = b'{"choices": [{"message": {"content": "{}"}, "finish_reason": "stop"}]}'
        with mock.patch.object(llm.urllib.request, "urlopen", side_effect=[outage(), outage(), answer]):
            content, _, finish = client._call_endpoint({"model": "m", "system": "s", "user": "u"}, 100)
        self.assertEqual((content, finish), ("{}", "stop"))

    def test_a_lasting_outage_stops_the_run_instead_of_skipping_steps(self):
        client, outage, mock, llm = self.client()
        def failing(*args, **kwargs):
            raise outage()
        with mock.patch.object(llm.urllib.request, "urlopen", side_effect=failing):
            with self.assertRaises(llm.EndpointUnavailable) as caught:
                client._call_endpoint({"model": "m", "system": "s", "user": "u"}, 100)
        self.assertIsInstance(caught.exception, llm.LLMConfigError)   # the run stops; nothing is frozen


if __name__ == "__main__":
    unittest.main()


class SharedProperties(unittest.TestCase):
    """docs/METHOD.md §3: same-named columns of related tables are candidates the Concepts step
    must decide, as a concept or as not shared."""

    def setUp(self):
        cards = {"name": "cards", "primaryKey": ["uuid"], "uniqueKeys": [],
                 "columns": [{"name": "uuid"}, {"name": "name"}, {"name": "setCode"}, {"name": "text"}]}
        foreign = {"name": "foreign_data", "primaryKey": ["id"], "uniqueKeys": [],
                   "columns": [{"name": "id"}, {"name": "uuid"}, {"name": "name"}, {"name": "Text"}]}
        self.struct = {"tables": [cards, foreign]}
        self.published = [{"id": "r1", "source": "declared", "sourceTable": "foreign_data", "targetTable": "cards",
                           "pairs": [["uuid", "uuid"]]}]

    def test_same_named_columns_of_related_tables_are_candidates_but_keys_and_join_columns_are_not(self):
        from pipeline.llm_states import shared_property_candidates
        keys = {"cards.uuid", "foreign_data.id"}
        self.assertEqual(shared_property_candidates(self.struct, self.published, keys),
                         [["cards.name", "foreign_data.name"], ["cards.text", "foreign_data.Text"]])   # case-blind
        self.assertEqual(shared_property_candidates(self.struct, [], keys), [])                      # unrelated tables

    def test_an_undecided_candidate_goes_back_to_the_model_and_a_declined_one_is_kept(self):
        from unittest import mock
        from pipeline import llm_states
        ctx = SimpleNamespace(struct=self.struct, db_name="card_games", llm_errors=[],
                              sources={"columns": {}}, outputs={"JoinMeasure": {"relationships": self.published},
                                                                "JoinJudge": {"records": []}})
        name_concept = {"label": "card name", "definition": "The name of a card.",
                        "columns": [{"column": "cards.name", "role": "label", "records": "name of the card"},
                                    {"column": "foreign_data.name", "role": "label", "records": "name in another language"}]}
        answers = [{"concepts": [name_concept]},
                   {"concepts": [name_concept], "not_shared": [{"columns": ["cards.text", "foreign_data.Text"],
                                                                "reason": "rules text and its translation differ"}]}]
        for answer, undecided in zip(answers, (True, False)):
            with mock.patch.object(llm_states, "_ask", return_value=answer), \
                    mock.patch.object(llm_states, "_room", return_value=100_000), \
                    mock.patch.object(llm_states, "_row_meaning", return_value="a row"), \
                    mock.patch.object(llm_states, "_description_with_status", return_value="d"), \
                    mock.patch.object(llm_states, "_passages_by_id", return_value={}):
                out = llm_states.concepts(ctx)
            issues = [r["issue"] for r in out["rejected"] if "candidate shared property" in r["issue"]]
            self.assertEqual(bool(issues), undecided, issues)
            self.assertEqual({tuple(d["columns"]): d["decision"] for d in out["sharedPropertyDecisions"]},
                             {("cards.name", "foreign_data.name"): "concept",
                              **({} if undecided else {("cards.text", "foreign_data.Text"): "not shared"})})


class UnitHypotheses(unittest.TestCase):
    """docs/METHOD.md §3: an undocumented unit that the name and the values show is published as
    a hypothesis with the measured range; a documented unit is never repeated."""

    def test_an_evident_undocumented_unit_is_a_hypothesis_with_its_range(self):
        from pipeline.llm_states import unit_hypothesis
        item = {"kind": "measure", "unit": {"unit": "centimetres", "reason": "heights of football players"}}
        info = {"minValue": 157.48, "maxValue": 208.28}
        record = unit_hypothesis(item, [], info, "Player", "height", "Player")
        self.assertEqual((record["field"], record["text"], record["extractionMethod"]),
                         ("unit", "Unit: centimetres", "model-proposal"))
        self.assertIn("from 157.48 to 208.28", record["dataNote"])
        self.assertIsNone(unit_hypothesis(item, ["Unit: cm"], info, "Player", "height", "Player"))     # documented
        self.assertIsNone(unit_hypothesis({**item, "kind": "dimension"}, [], info, "Player", "height", "Player"))
        self.assertIsNone(unit_hypothesis({"kind": "measure", "unit": None}, [], info, "Player", "height", "Player"))
        vague = {"kind": "measure", "unit": {"unit": "currency", "reason": "a monetary amount"}}
        self.assertIsNone(unit_hypothesis(vague, [], info, "payments", "amount", "payments"))      # not a unit


class RunningTotalOrder(unittest.TestCase):
    def test_rows_of_one_point_are_paired_in_primary_key_order(self):
        """docs/METHOD.md §7: a running total is checked along its order column, and rows of one
        point (several transactions on one day) in primary-key order, so that every engine pairs
        the same rows."""
        import sqlite3
        from pipeline.inventory import TimedQuery
        from pipeline.llm_states import aggregation_check
        conn = sqlite3.connect(":memory:")
        conn.executescript("CREATE TABLE trans(trans_id INTEGER PRIMARY KEY, account_id INT, date TEXT, balance INT);"
                           "INSERT INTO trans VALUES (1, 7, '1995-01-01', 100), (2, 7, '1995-01-02', 300),"
                           "(3, 7, '1995-01-02', 200), (4, 7, '1995-01-03', 400);")
        claim = {"aggregation": "semi-additive", "over": "date", "per": ["account_id"], "cumulative": True}
        check = aggregation_check(TimedQuery(conn, 5), "trans", "balance", claim, ["trans_id"])
        self.assertEqual((check["populationSize"], check["validValueCount"]), (3, 2))   # 300 -> 200 decreases
        self.assertIn("in `trans_id` order", check["description"])
