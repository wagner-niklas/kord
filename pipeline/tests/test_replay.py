"""Cache identity and complete build replay with scripted responses, never a live model."""
from __future__ import annotations

import io
import json
import sqlite3
import tempfile
import unittest
import urllib.error
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

from pipeline import build, config, llm_states
from pipeline.access import AccessGuard
from pipeline.config import RunConfig, endpoint_identity
from pipeline.llm import AnswerTruncated, BudgetExceeded, ContextTooLarge, LLMClient, LLMConfigError, LLMError, ReplayMissing

FIELDS = {"database_name": "fixture", "tables": [], "columns": [], "relationships": [], "shared_property_candidates": "(none)"}


class ReplayTest(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        for name in ("WORK_DIR", "BUNDLE_DIR", "FREEZE_DIR"):
            p = patch.object(config, name, self.root / name.lower())
            p.start()
            self.addCleanup(p.stop)
        self.cfg = RunConfig(run_id="fixture", benchmark="bird-train-subset", databases=["fixture"],
                             limit=None, llm_mode="live", model="scripted-fixture",
                             base_url="https://endpoint-a.example/v1", deterministic_only=False,
                             freeze_manifest=None, db_dir=str(self.root / "databases"), api_key="test-only")

    def client(self, cfg: RunConfig | None = None) -> LLMClient:
        c = LLMClient(cfg or self.cfg)
        c._call_endpoint = Mock(side_effect=AssertionError("real model requests are forbidden in this test"))
        return c

    def context(self, cfg: RunConfig | None = None, client: LLMClient | None = None) -> build.BuildContext:
        return build.BuildContext(cfg=cfg or self.cfg, db_name="fixture", db_path=self.root / "unused.sqlite",
                                  work=self.cfg.work_dir / "fixture", llm=client,
                                  guard=AccessGuard(), prompt_hashes=config.prompt_hashes(), code_hash=config.code_hash())

    def test_endpoint_and_generation_cap_invalidate_both_caches(self) -> None:
        first = self.client()
        first._call_endpoint.return_value = ('{"concepts": []}', 100, "stop")
        first._call_endpoint.side_effect = None
        first.ask("concepts", FIELDS)
        original = build._fingerprint(self.context(), "Concepts", "same-input")
        changed_cap = replace(self.cfg, budget=replace(self.cfg.budget, max_output_tokens=8192))
        for cfg in (replace(self.cfg, base_url="https://endpoint-b.example/v1"), changed_cap):
            with self.subTest(endpoint=cfg.base_url, cap=cfg.budget.max_output_tokens):
                self.assertNotEqual(original, build._fingerprint(self.context(cfg), "Concepts", "same-input"))
                other = self.client(cfg)
                with self.assertRaisesRegex(AssertionError, "real model requests"):
                    other.ask("concepts", FIELDS)
        # Rotating credentials at the same endpoint does not change model provenance.
        same = self.client(replace(self.cfg, api_key="rotated-test-key"))
        self.assertEqual(same.ask("concepts", FIELDS), {"concepts": []})
        same._call_endpoint.assert_not_called()

    def test_a_replay_reads_the_recorded_answers_and_never_asks_a_model(self) -> None:
        live = self.client()
        live._call_endpoint.side_effect = None
        live._call_endpoint.return_value = ('{"concepts": []}', 100, "stop")
        live.ask("concepts", FIELDS)
        replay_cfg = replace(self.cfg, llm_mode="replay", api_key="")
        replay = self.client(replay_cfg)
        self.assertEqual(replay.ask("concepts", FIELDS), {"concepts": []})          # the recorded answer
        replay._call_endpoint.assert_not_called()
        with self.assertRaises(ReplayMissing):                                     # nothing recorded: stop
            replay.ask("concepts", {**FIELDS, "database_name": "other"})
        replay._call_endpoint.assert_not_called()
        # the same method as the live build it replays, so its freeze gates accept it
        self.assertEqual(config.method_fingerprint(replay_cfg), config.method_fingerprint(self.cfg))
        self.assertEqual(config.model_request_identity(replay_cfg), config.model_request_identity(self.cfg))

    def test_a_replay_takes_model_and_endpoint_from_the_builder_freeze(self) -> None:
        freeze = self.root / "freeze.json"
        freeze.write_text(json.dumps({"model": "m-1", "endpoint": "https://endpoint-a.example/v1"}))
        self.assertEqual(config.replay_identity(str(freeze)), ("m-1", "https://endpoint-a.example/v1", ""))
        with self.assertRaises(config.ConfigError):
            config.replay_identity(None)                                           # no publication record

    def test_the_build_time_is_fixed_by_source_date_epoch(self) -> None:
        from pipeline.render import build_time
        with patch.dict("os.environ", {"SOURCE_DATE_EPOCH": "1795000000"}):
            self.assertEqual(build_time(), "2026-11-18T11:06:40Z")

    def test_endpoint_identity_keeps_ports_and_omits_credentials(self) -> None:
        self.assertEqual(endpoint_identity("https://user:secret@HOST:8443/v1/?token=secret"),
                         "https://host:8443/v1")
        self.assertNotEqual(endpoint_identity("http://localhost:8000/v1"),
                            endpoint_identity("http://localhost:9000/v1"))

    def test_legacy_cache_is_preserved_but_not_relabelled(self) -> None:
        legacy = self.cfg.work_dir / "llm-cache" / "old.json"
        legacy.parent.mkdir(parents=True)
        legacy.write_text('{"answer": {"origin": "unknown"}}')
        c = self.client()
        with self.assertRaises(AssertionError):
            c.ask("concepts", FIELDS)
        self.assertEqual(json.loads(legacy.read_text())["answer"], {"origin": "unknown"})

    def test_full_output_cap_is_reserved_and_cache_hits_need_no_budget(self) -> None:
        c = self.client()
        c._call_endpoint.side_effect = None
        c._call_endpoint.return_value = ('{"concepts": []}', 100, "stop")
        c.ask("concepts", FIELDS)
        self.assertEqual(c._call_endpoint.call_args.args[1], self.cfg.budget.max_output_tokens)
        c.cfg.budget.max_calls_run = c.run_usage.calls
        self.assertEqual(c.ask("concepts", FIELDS), {"concepts": []})
        self.assertEqual(c._call_endpoint.call_count, 1)
        other = self.client(replace(self.cfg, run_id="too-little-budget",
                                    budget=replace(self.cfg.budget, max_calls_run=10, max_tokens_run=2000)))
        with self.assertRaises(BudgetExceeded):
            other.ask("concepts", FIELDS)
        other._call_endpoint.assert_not_called()

    def test_repair_length_is_checked_before_cache_reuse(self) -> None:
        c = self.client()
        c._call_endpoint.side_effect = None
        c._call_endpoint.return_value = ('{"concepts": []}', 100, "stop")
        fields = {**FIELDS, "columns": ["x" * 50_000]}
        feedback = {"previous_answer": {"value": "y" * 50_000}, "findings": ["repair this"]}
        c.ask("concepts", fields, feedback=feedback)
        self.assertGreater(len(c._call_endpoint.call_args.args[0]["user"]), 60_000)
        c.cfg.limits.max_context_chars = 60_000
        with self.assertRaises(ContextTooLarge):
            c.ask("concepts", fields, feedback=feedback)
        self.assertEqual(c._call_endpoint.call_count, 1)

    def test_even_parseable_json_at_the_output_limit_is_not_cached(self) -> None:
        c = self.client()
        c._call_endpoint.side_effect = None
        c._call_endpoint.return_value = ('{"concepts": []}', 100, "length")
        with self.assertRaises(AnswerTruncated):
            c.ask("concepts", FIELDS)
        self.assertEqual(list(c.cache_dir.glob("*.json")), [])
        self.assertEqual(c.run_usage.calls, 1)

    def test_effective_fallback_settings_survive_cache_replay(self) -> None:
        c = self.client()
        # Exercise the real HTTP adapter with prepared responses, without a network.
        del c._call_endpoint
        errors = [urllib.error.HTTPError("https://test", 400, "Bad Request", {}, io.BytesIO(body))
                  for body in (b'temperature unsupported', b'response_format unsupported',
                               b'chat_template_kwargs unsupported')]
        response = Mock()
        response.read.return_value = json.dumps({"choices": [{"message": {"content": '{"concepts": []}'},
                                                               "finish_reason": "stop"}],
                                                "usage": {"total_tokens": 100}}).encode()
        response.__enter__ = Mock(return_value=response)
        response.__exit__ = Mock(return_value=False)
        with patch("urllib.request.urlopen", side_effect=[*errors, response]) as http:
            c.ask("concepts", FIELDS)
        body = json.loads(http.call_args.args[0].data)
        self.assertNotIn("temperature", body)
        self.assertNotIn("response_format", body)
        self.assertNotIn("chat_template_kwargs", body)
        entry = json.loads(next(c.cache_dir.glob("*.json")).read_text())
        self.assertEqual(entry["effectiveGeneration"], {"max_tokens": 16384, "temperature": None,
                                                       "response_format": None, "chat_template_kwargs": None})
        restored = self.client()
        restored.ask("concepts", FIELDS)
        restored._call_endpoint.assert_not_called()
        self.assertFalse(restored.temperature_supported)
        self.assertFalse(restored.json_mode_supported)
        self.assertFalse(restored.reasoning_switch_supported)
        self.assertEqual(restored.run_usage.delta(restored.run_start_usage),
                         {"calls": 0, "tokens": 0, "cacheHits": 1})

    def test_split_critic_verdicts_replay_without_losing_the_first_valid_one(self) -> None:
        c = self.client()
        verdict = {"record_id": "r1", "verdict": "problem", "problem": "wrong-target",
                   "action": "flag", "issue": "The binding needs qualification."}
        answers = [{"verdicts": []}, {"verdicts": [verdict]},
                   {"verdicts": [{"record_id": "r1", "verdict": "ok"},
                                 {"record_id": "r2", "verdict": "ok"}]}]
        c._call_endpoint.side_effect = [(json.dumps(a), 100, "stop") for a in answers]
        records = [{"id": f"r{i}", "kind": "table-description", "lifecycle": "candidate",
                    "evidenceBasis": "hypothesized", "extractionMethod": "model-proposal", "text": f"meaning {i}"}
                   for i in (1, 2)]
        def context(client: LLMClient) -> SimpleNamespace:
            return SimpleNamespace(cfg=self.cfg, llm=client, db_name="fixture", struct={"tables": []},
                                   passages=[], feedback={}, llm_errors=[])
        first = llm_states.critic(context(c), records)
        self.assertEqual(first["coverage"]["completed"], 2)
        self.assertEqual(len(list(c.cache_dir.glob("*.json"))), 3)
        restored = self.client()
        replay = llm_states.critic(context(restored), records)
        restored._call_endpoint.assert_not_called()
        self.assertEqual(first, replay)
        self.assertEqual(replay["records"][0]["issue"], verdict["issue"])
        self.assertEqual(replay["coverage"]["notReviewed"], 0)
        # Removing the second attempt must expose missing coverage rather than invent it.
        for path in c.cache_dir.glob("*.json"):
            if json.loads(path.read_text())["request"]["attempt"] == 1:
                path.unlink()
        incomplete = self.client()
        incomplete._call_endpoint.side_effect = LLMError("network unavailable in test")
        missing = llm_states.critic(context(incomplete), records)
        self.assertEqual(missing["coverage"]["completed"], 1)
        self.assertEqual(missing["coverage"]["missing"], ["r2"])

    def test_complete_build_resumes_and_reconstructs_from_answers_offline(self) -> None:
        directory = Path(self.cfg.db_dir) / "fixture"
        directory.mkdir(parents=True)
        db = directory / "fixture.sqlite"
        conn = sqlite3.connect(db)
        conn.executescript("CREATE TABLE parent(id INTEGER PRIMARY KEY, name TEXT);"
                           "CREATE TABLE child(id INTEGER PRIMARY KEY, parent_id INTEGER REFERENCES parent(id));"
                           "INSERT INTO parent VALUES(1,'A'),(2,'B');"
                           "INSERT INTO child VALUES(1,1),(2,1),(3,2);")
        conn.close()
        ask = LLMClient.ask
        def scripted(client: LLMClient, prompt: str, fields: dict, **kwargs: object) -> dict:
            client._call_endpoint = Mock(return_value=(json.dumps(kwargs["fake_answer"]), 100, "stop"))
            return ask(client, prompt, fields, **kwargs)
        with patch.object(LLMClient, "ask", scripted), patch("urllib.request.urlopen", side_effect=AssertionError("no network")):
            first = build.run(self.cfg)
        self.assertEqual(first["databases"][0]["status"], "frozen")
        self.assertGreater(first["llm"]["newCalls"], 0)
        states = self.cfg.work_dir / "fixture" / "states"
        decided = json.loads((states / "Decide.json").read_text())["output"]
        with patch.object(LLMClient, "_call_endpoint", side_effect=AssertionError("no new calls")) as endpoint:
            resumed = build.run(self.cfg)
            endpoint.assert_not_called()
            for state in [*build.LLM_STATES, "Decide"]:
                (states / f"{state}.json").unlink()
            rebuilt = build.run(self.cfg)
            endpoint.assert_not_called()
        for report in (resumed, rebuilt):
            self.assertEqual(report["databases"][0]["status"], "frozen")
            self.assertEqual(report["llm"]["newCalls"], 0)
            self.assertEqual(report["databases"][0]["llmNewCalls"], 0)
            self.assertEqual(report["llm"]["calls"], first["llm"]["calls"])
        self.assertGreater(resumed["databases"][0]["reusedStates"]["Critic"], 0)
        self.assertGreater(rebuilt["llm"]["newCacheHits"], 0)
        self.assertEqual(json.loads((states / "Decide.json").read_text())["output"], decided)
        self.assertTrue((self.cfg.output_dir / "fixture" / "graph" / "context.ttl").is_file())
        # A changed provider cannot be hidden behind the old state or response cache.
        published = self.cfg.output_dir / "fixture"
        before = {p.relative_to(published): p.read_bytes() for p in published.rglob("*") if p.is_file()}
        with patch.object(LLMClient, "_call_endpoint", side_effect=LLMConfigError("endpoint disabled for test")):
            changed = build.run(replace(self.cfg, base_url="https://endpoint-b.example/v1"))
        self.assertEqual(changed["databases"][0]["status"], "failed")
        self.assertEqual({p.relative_to(published): p.read_bytes() for p in published.rglob("*") if p.is_file()}, before)

    def test_a_replay_in_an_empty_work_directory_reproduces_the_staged_bundle_byte_for_byte(self) -> None:
        """docs/METHOD.md §12: a staged live build, then a replay that has nothing but the
        recorded answers; both bundles have the same bundleSha256, and their links point to the
        bundle's place under bundles/."""
        import shutil
        import sys
        sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
        from staged_proof import bundle_digest
        directory = Path(self.cfg.db_dir) / "fixture"
        directory.mkdir(parents=True)
        conn = sqlite3.connect(directory / "fixture.sqlite")
        conn.executescript("CREATE TABLE parent(id INTEGER PRIMARY KEY, name TEXT);"
                           "CREATE TABLE child(id INTEGER PRIMARY KEY, parent_id INTEGER REFERENCES parent(id));"
                           "INSERT INTO parent VALUES(1,'A'),(2,'B'); INSERT INTO child VALUES(1,1),(2,1),(3,2);")
        conn.close()
        ask = LLMClient.ask
        def scripted(client: LLMClient, prompt: str, fields: dict, **kwargs: object) -> dict:
            client._call_endpoint = Mock(return_value=(json.dumps(kwargs["fake_answer"]), 100, "stop"))
            return ask(client, prompt, fields, **kwargs)
        live = replace(self.cfg, publish_root=str(self.root / "staged-live"))
        with patch.dict("os.environ", {"SOURCE_DATE_EPOCH": "1795000000"}):
            with patch.object(LLMClient, "ask", scripted), patch("urllib.request.urlopen", side_effect=AssertionError("no network")):
                self.assertEqual(build.run(live)["databases"][0]["status"], "frozen")
            # an empty work directory with nothing but the recorded answers
            answers = self.root / "replay-work"
            shutil.copytree(live.work_dir / "llm-cache", answers / live.run_id / "llm-cache")
            replay = replace(self.cfg, llm_mode="replay", api_key="", publish_root=str(self.root / "staged-replay"))
            with patch.object(config, "WORK_DIR", answers), \
                    patch.object(LLMClient, "_call_endpoint", side_effect=AssertionError("a replay never calls a model")):
                report = build.run(replay)
        self.assertEqual(report["databases"][0]["status"], "frozen")
        self.assertEqual(report["llm"]["newCalls"], 0)
        first = self.root / "staged-live" / "bird-train-subset" / "fixture"
        second = self.root / "staged-replay" / "bird-train-subset" / "fixture"
        self.assertEqual(bundle_digest(second), bundle_digest(first))
        description = json.loads((first / "dataset.jsonld").read_text())
        self.assertEqual(description["publicationProfile"], "../../profiles/kord/vocab.jsonld")
        self.assertEqual(description["generated"]["at"], "2026-11-18T11:06:40Z")

    def test_a_record_without_critic_verdict_is_published_as_marked_candidate(self) -> None:
        """The publication policy: a missing verdict does not hold back the bundle; the record
        is published as a candidate with the note, and the report lists it."""
        directory = Path(self.cfg.db_dir) / "fixture"
        directory.mkdir(parents=True)
        conn = sqlite3.connect(directory / "fixture.sqlite")
        conn.executescript("CREATE TABLE parent(id INTEGER PRIMARY KEY, name TEXT);"
                           "CREATE TABLE child(id INTEGER PRIMARY KEY, parent_id INTEGER REFERENCES parent(id));"
                           "INSERT INTO parent VALUES(1,'A'),(2,'B'); INSERT INTO child VALUES(1,1),(2,1),(3,2);")
        conn.close()
        ask = LLMClient.ask
        def scripted(client: LLMClient, prompt: str, fields: dict, **kwargs: object) -> dict:
            client._call_endpoint = Mock(return_value=(json.dumps(kwargs["fake_answer"]), 100, "stop"))
            return ask(client, prompt, fields, **kwargs)
        chosen: list[str] = []
        def no_verdict(ctx: object, decided: list[dict]) -> dict:
            target = next(r for r in decided if r.get("evidenceBasis") != "declared")
            chosen.append(target["id"])
            return {"records": [], "rejected": [], "answers": {},
                    "coverage": {"attempted": 1, "completed": 0, "notReviewed": 1, "missing": [target["id"]],
                                 "missingReasons": {target["id"]: "the call failed"}}}
        with patch.object(LLMClient, "ask", scripted), patch.object(build.llm_states, "critic", no_verdict), \
                patch("urllib.request.urlopen", side_effect=AssertionError("no network")):
            report = build.run(self.cfg)
        entry = report["databases"][0]
        self.assertEqual(entry["status"], "frozen")
        # the scripted answers name no concept for child.parent_id, so Concepts is asked again
        # (repairs) and the Critic runs once per round; the report has the last round's coverage
        self.assertEqual(set(chosen), {chosen[-1]})
        self.assertEqual(entry["criticCoverage"]["missing"], chosen[-1:])
        decided = json.loads((self.cfg.work_dir / "fixture" / "states" / "Decide.json").read_text())["output"]["records"]
        record = next(r for r in decided if r["id"] == chosen[0])
        self.assertEqual(record["lifecycle"], "candidate")
        self.assertTrue(any("no verdict" in note for note in record["criticNotes"]))


if __name__ == "__main__":
    unittest.main()


class RuleExecution(unittest.TestCase):
    """docs/METHOD.md §3, §7: a documented formula with a constant and a documented range are
    executed on the data in Decide and published with their SQL and its check; the bundle passes
    every validation (SHACL execution shapes, header-text parity)."""

    setUp = ReplayTest.setUp

    def test_documented_rules_are_executed_and_published_with_their_sql(self) -> None:
        directory = Path(self.cfg.db_dir) / "fixture"
        (directory / "database_description").mkdir(parents=True)
        conn = sqlite3.connect(directory / "fixture.sqlite")
        conn.executescript("CREATE TABLE sales(id INTEGER PRIMARY KEY, num_sales REAL, price TEXT, got INTEGER);"
                           + "".join(f"INSERT INTO sales VALUES({i}, {i / 100}, '{1000 + i * 7:,}.50', {40 + i});"
                                     for i in range(1, 31)))
        conn.close()
        (directory / "database_description" / "sales.csv").write_text(
            "original_column_name,column_name,column_description,data_format,value_description\n"
            "id,,id of the sale,integer,\n"
            "num_sales,number of sales,sales in the region,real,The number of games sold in the region = num_sales * 100000.\n"
            "price,,unit price,text,\n"
            "got,GOT,glutamic oxaloacetic transaminase,integer,Normal range: N < 60\n")
        ask = LLMClient.ask
        rules = {
            "sales.num_sales": {"label": "number of games sold", "operator": "row-expression",
                                "formula": "The number of games sold in the region = num_sales * 100000",
                                "operands": [{"position": 1, "role": "value", "column": "sales.num_sales"}],
                                "quote": "The number of games sold in the region = num_sales * 100000."},
            "sales.got": {"label": "normal range of GOT", "operator": "comparison", "formula": "Normal range: N < 60",
                          "operands": [{"position": 1, "role": "value", "column": "sales.got"}],
                          "bounds": [{"label": None, "comparison": "<", "value": "60", "inclusive": False}],
                          "quote": "Normal range: N < 60"}}

        def scripted(client: LLMClient, prompt: str, fields: dict, **kw: object) -> dict:
            fake = kw["fake_answer"]
            if prompt == "formulas":
                column = f"{fields['table_name']}.{fields['column_name']}"
                fake = {"rules": [{**{"group_by": [], "bounds": [], "conditions": [], "unresolved_conditions": [],
                                      "unit": None, "missing_values": None, "passage_id": fields["passage_id"]},
                                   **rules[column]}]}
            client._call_endpoint = Mock(return_value=(json.dumps(fake), 10, "stop"))
            return ask(client, prompt, fields, **{**kw, "fake_answer": fake})
        with patch.object(LLMClient, "ask", scripted), patch("urllib.request.urlopen", side_effect=AssertionError("no network")):
            report = build.run(self.cfg)
        self.assertEqual(report["databases"][0]["status"], "frozen", report["databases"][0])
        decided = {r["label"]: r for r in json.loads((self.cfg.work_dir / "fixture" / "states" / "Decide.json").read_text())
                   ["output"]["records"] if r["kind"] == "rule"}
        games, got = decided["number of games sold"], decided["normal range of GOT"]
        self.assertEqual((games["executionState"], games["sqlExpression"]), ("executable", '"num_sales" * 100000'))
        self.assertIn("Computed for 30 of 30 rows", games["executionCheck"])
        self.assertEqual((got["executionState"], got["sqlExpression"]), ("executable", '"got" < 60'))
        self.assertIn("Holds for 19 of 30 non-NULL rows", got["executionCheck"])
        page = (self.cfg.output_dir / "fixture" / "rules" / "number-of-games-sold.md").read_text()
        self.assertIn('sqlExpression: \'"num_sales" * 100000\'', page)
        self.assertIn('```sql\n"num_sales" * 100000\n```', page)


class ConceptualModel(unittest.TestCase):
    """docs/METHOD.md §8a: graph/conceptual-model.ttl has a class per table and named inverse
    properties per relationship; every element is defined by a node of the bundle's graph, and
    Validate checks that."""

    setUp = ReplayTest.setUp

    def test_the_conceptual_model_has_a_class_per_table_and_named_inverse_relationships(self) -> None:
        from rdflib import RDF, RDFS, Graph, URIRef
        from rdflib.namespace import OWL
        from pipeline import conceptual_model
        directory = Path(self.cfg.db_dir) / "fixture"
        directory.mkdir(parents=True)
        conn = sqlite3.connect(directory / "fixture.sqlite")
        conn.executescript("CREATE TABLE driver(driverId INTEGER PRIMARY KEY, forename TEXT);"
                           "CREATE TABLE result(resultId INTEGER PRIMARY KEY, driverId INTEGER REFERENCES driver(driverId));"
                           "INSERT INTO driver VALUES(1,'A'),(2,'B'); INSERT INTO result VALUES(1,1),(2,1),(3,2);")
        conn.close()
        report = build.run(replace(self.cfg, llm_mode="fake"))
        self.assertEqual(report["databases"][0]["status"], "frozen", report["databases"][0])
        bundle = replace(self.cfg, llm_mode="fake").output_dir / "fixture"
        model = Graph().parse(bundle / conceptual_model.FILE)
        ns = "https://w3id.org/kord/bundle/bird-train-subset/fixture/conceptual-model#"
        self.assertEqual({str(c) for c in model.subjects(RDF.type, OWL.Class)}, {ns + "Driver", ns + "Result"})
        forward = URIRef(ns + "driver")
        self.assertEqual((model.value(forward, RDFS.domain), model.value(forward, RDFS.range)),
                         (URIRef(ns + "Result"), URIRef(ns + "Driver")))
        self.assertIsNotNone(model.value(forward, OWL.inverseOf))
        self.assertIn((forward, RDF.type, OWL.FunctionalProperty), model)     # the target key is unique
        graph = Graph().parse(bundle / "graph" / "context.ttl")
        self.assertEqual(conceptual_model.problems(model, graph), [])
        model.add((URIRef(ns + "stray"), RDF.type, OWL.ObjectProperty))      # a property without domain and range
        self.assertTrue(any("stray" in p for p in conceptual_model.problems(model, graph)))
        self.assertNotIn("ontology", (bundle / "index.md").read_text().lower())

    def test_the_models_structure_decisions_shape_the_conceptual_model(self) -> None:
        """A link table as a relationship between the two entities, a one-to-one table as a facet,
        parallel tables as one class: proposed by the model among the candidates the keys allow,
        checked, and written into the conceptual model."""
        from rdflib import RDFS, Graph, URIRef
        from rdflib.namespace import OWL
        from pipeline import conceptual_model
        directory = Path(self.cfg.db_dir) / "fixture"
        directory.mkdir(parents=True)
        conn = sqlite3.connect(directory / "fixture.sqlite")
        conn.executescript(
            "CREATE TABLE actor(actorid INTEGER PRIMARY KEY, name TEXT);"
            "CREATE TABLE movie(movieid INTEGER PRIMARY KEY, title TEXT);"
            "CREATE TABLE movies2actors(movieid INTEGER REFERENCES movie(movieid), actorid INTEGER REFERENCES actor(actorid),"
            " cast_num INTEGER, PRIMARY KEY (movieid, actorid));"
            "CREATE TABLE nutrition(movieid INTEGER PRIMARY KEY REFERENCES movie(movieid), calories REAL);"
            "CREATE TABLE east_orders(id INTEGER PRIMARY KEY, amount REAL);"
            "CREATE TABLE west_orders(id INTEGER PRIMARY KEY, amount REAL);"
            "INSERT INTO actor VALUES(1,'A'),(2,'B'); INSERT INTO movie VALUES(1,'M'),(2,'N');"
            "INSERT INTO movies2actors VALUES(1,1,1),(1,2,2),(2,1,1); INSERT INTO nutrition VALUES(1,10),(2,20);"
            "INSERT INTO east_orders VALUES(1,5),(2,6); INSERT INTO west_orders VALUES(1,7),(2,8);")
        conn.close()
        ask = LLMClient.ask
        seen = {}

        def scripted(client: LLMClient, prompt: str, fields: dict, **kw: object) -> dict:
            fake = kw["fake_answer"]
            if prompt == "conceptual_model":
                seen["candidates"] = [c["id"] for c in fields["candidates"]]
                fake = {"decisions": [
                    {"candidate": "link:movies2actors", "decision": "relationship", "from_table": "actor",
                     "to_table": "movie", "label": "acts in", "inverse_label": "cast", "reason": "a row only casts an actor"},
                    {"candidate": "one-to-one:nutrition", "decision": "facet", "reason": "a row describes a movie"},
                    {"candidate": "parallel:east_orders,west_orders", "decision": "same-class", "label": "order",
                     "reason": "orders split by region"}]}
            client._call_endpoint = Mock(return_value=(json.dumps(fake), 10, "stop"))
            return ask(client, prompt, fields, **{**kw, "fake_answer": fake})
        with patch.object(LLMClient, "ask", scripted), patch("urllib.request.urlopen", side_effect=AssertionError("no network")):
            report = build.run(self.cfg)
        self.assertEqual(report["databases"][0]["status"], "frozen", report["databases"][0])
        self.assertEqual(seen["candidates"], ["link:movies2actors", "one-to-one:nutrition",
                                              "parallel:east_orders,west_orders"])
        bundle = self.cfg.output_dir / "fixture"
        model = Graph().parse(bundle / conceptual_model.FILE)
        ns = "https://w3id.org/kord/bundle/bird-train-subset/fixture/conceptual-model#"
        acts = URIRef(ns + "actsIn")
        self.assertEqual((model.value(acts, RDFS.domain), model.value(acts, RDFS.range)),
                         (URIRef(ns + "Actor"), URIRef(ns + "Movie")))
        self.assertEqual(model.value(acts, OWL.inverseOf), URIRef(ns + "cast"))
        self.assertEqual({str(s) for s in model.objects(None, RDFS.subClassOf)}, {ns + "Order"})   # a facet is no subclass
        self.assertEqual(conceptual_model.problems(model, Graph().parse(bundle / "graph" / "context.ttl")), [])
        page = (bundle / "tables" / "movies2actors.md").read_text()
        self.assertIn("*acts in*", page)
        self.assertIn("candidate", page)
