"""Publishing: the staged switch of scripts/staged_proof.py (preconditions first, all or
nothing, one method) and the single-bundle swap of pipeline.build (never an empty path)."""
from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import staged_proof  # noqa: E402

from pipeline.build import swap_in  # noqa: E402

SPLITS = staged_proof.SPLITS


class PublishTest(unittest.TestCase):
    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.run_dir, self.staged, self.to, self.backup = (self.root / "run", self.root / "run/staged",
                                                            self.root / "bundles", self.root / "before")
        for split in SPLITS:
            (self.to / split / "db").mkdir(parents=True)
            (self.to / split / "db" / "index.md").write_text(f"old {split}\n")
            self.build(split, "method-1")
        staged_proof.certify(self.run_dir, self.staged, "method-1")

    def build(self, split: str, method: str, extra: str | None = None) -> Path:
        """A build call of one split: its staged bundle, its report with its method, its marker."""
        bundle = self.staged / split / "db"
        bundle.mkdir(parents=True, exist_ok=True)
        (bundle / "index.md").write_text(f"new {split} by {method}\n")
        work = self.root / "work" / split
        work.mkdir(parents=True, exist_ok=True)
        (work / "report.json").write_text(json.dumps({"run": split, "methodFingerprint": method, "databases": [
            {"database": "db", "status": "frozen", "bundle": str(bundle),
             "bundleSha256": staged_proof.bundle_digest(bundle)}]}))
        if extra:
            (self.staged / split / extra).mkdir()
        staged_proof.mark(self.run_dir, self.staged, split, work)
        return work

    def published(self) -> set[str]:
        return {(self.to / split / "db" / "index.md").read_text().split()[0] for split in SPLITS}

    def publish(self, method: str = "method-1", rename=os.rename) -> tuple[bool, str]:
        return staged_proof.publish(self.run_dir, self.staged, self.to, self.backup, method, rename=rename,
                                    record={"tag": "t0", "builderFreeze": "freeze/x.json"})

    def test_a_replay_is_verified_against_the_published_set_bundle_by_bundle(self) -> None:
        self.assertTrue(self.publish()[0])
        replayed = self.root / "replayed"
        for split in SPLITS:
            (replayed / split / "db").mkdir(parents=True)
            (replayed / split / "db" / "index.md").write_text((self.to / split / "db" / "index.md").read_text())
            (replayed / split / "db" / "log.md").write_text("how this build ran\n")   # not compared
        ok, message = staged_proof.verify(replayed, self.to)
        self.assertTrue(ok, message)
        self.assertIn(f"all {len(SPLITS)} bundles are identical", message)
        (replayed / SPLITS[0] / "db" / "index.md").write_text("changed\n")
        (replayed / SPLITS[1] / "extra").mkdir()
        ok, message = staged_proof.verify(replayed, self.to)
        self.assertFalse(ok)
        self.assertIn(f"{SPLITS[0]}/db: differs", message)
        self.assertIn(f"{SPLITS[1]}/extra: only in the rebuilt set", message)

    def test_the_catalog_lists_every_bundle_as_a_dcat_dataset(self) -> None:
        import rdflib
        staged = self.root / "catalog-staged"
        (staged / SPLITS[0] / "financial").mkdir(parents=True)
        (staged / SPLITS[0] / "financial" / "dataset.jsonld").write_text(json.dumps(
            {"title": "bird financial", "version": "run-1", "license": "https://creativecommons.org/licenses/by-sa/4.0/"}))
        graph = rdflib.Graph().parse(data=json.dumps(staged_proof.catalog(staged, "t1")), format="json-ld")
        dcat = rdflib.Namespace("http://www.w3.org/ns/dcat#")
        datasets = list(graph.objects(None, dcat.dataset))
        self.assertEqual([str(d) for d in datasets], [f"https://w3id.org/kord/bundle/{SPLITS[0]}/financial/"])
        self.assertEqual(str(graph.value(datasets[0], dcat.version)), "run-1")
        self.assertTrue(self.publish()[0])
        self.assertTrue((self.to / staged_proof.CATALOG).is_file())          # moved with the splits

    def test_all_splits_switch_together_and_the_old_set_is_kept(self) -> None:
        ok, message = self.publish()
        self.assertTrue(ok, message)
        self.assertEqual(self.published(), {"new"})
        self.assertEqual({(self.backup / s / "db" / "index.md").read_text().split()[0] for s in SPLITS}, {"old"})

    def test_the_publication_record_names_the_build_and_old_names_leave_bundles(self) -> None:
        (self.to / "bird-train" / "db").mkdir(parents=True)          # a split under its earlier name
        (self.to / staged_proof.PUBLICATION).write_text('{"tag": "old"}')
        ok, message = staged_proof.publish(self.run_dir, self.staged, self.to, self.backup, "method-1",
                                           record={"tag": "t1", "builderFreeze": "freeze/x.json"})
        self.assertTrue(ok, message)
        self.assertFalse((self.to / "bird-train").exists())
        self.assertTrue((self.backup / "bird-train").is_dir())
        self.assertEqual(json.loads((self.backup / staged_proof.PUBLICATION).read_text())["tag"], "old")
        record = json.loads((self.to / staged_proof.PUBLICATION).read_text())
        self.assertEqual((record["tag"], record["builderFreeze"], record["methodFingerprint"]),
                         ("t1", "freeze/x.json", "method-1"))
        self.assertEqual(len(record["id"]), 64)

    def test_a_failed_move_also_restores_the_previous_publication_record(self) -> None:
        (self.to / staged_proof.PUBLICATION).write_text('{"tag": "old"}')
        calls = []

        def flaky(source: Path, target: Path) -> None:
            calls.append(target)
            if target == self.to / staged_proof.PUBLICATION and calls.count(target) == 1:
                raise OSError("disk full")                      # the new record's move fails, once
            os.rename(source, target)
        ok, message = staged_proof.publish(self.run_dir, self.staged, self.to, self.backup, "method-1",
                                           rename=flaky, record={"tag": "t1", "builderFreeze": "freeze/x.json"})
        self.assertFalse(ok)
        self.assertIn("every move was undone", message)
        self.assertEqual(self.published(), {"old"})
        self.assertEqual(json.loads((self.to / staged_proof.PUBLICATION).read_text())["tag"], "old")
        self.assertFalse((self.staged / staged_proof.PUBLICATION).exists())
        self.assertEqual(staged_proof.preconditions(self.run_dir, self.staged, self.to, self.root / "before2", "method-1"), [])

    def test_an_existing_backup_target_stops_before_anything_moves(self) -> None:
        (self.backup / SPLITS[1]).mkdir(parents=True)
        ok, message = self.publish()
        self.assertFalse(ok)
        self.assertIn("backup target", message)
        self.assertEqual(self.published(), {"old"})

    def test_a_failing_move_undoes_every_earlier_move(self) -> None:
        calls = []

        def flaky(source: Path, target: Path) -> None:
            calls.append((source, target))
            if len(calls) == len(SPLITS) + 2:   # second move into bundles/, after every backup
                raise OSError("disk full")
            os.rename(source, target)
        ok, message = self.publish(rename=flaky)
        self.assertFalse(ok)
        self.assertIn("every move was undone", message)
        self.assertEqual(self.published(), {"old"})
        self.assertEqual({p.name for p in self.staged.iterdir()}, set(SPLITS))

    def test_publish_needs_tests_that_passed_for_this_method_and_staged_set(self) -> None:
        (self.run_dir / staged_proof.CERTIFICATE).unlink()          # tests failed: no certificate
        self.assertFalse(self.publish()[0])
        staged_proof.certify(self.run_dir, self.staged, "method-1")
        self.assertFalse(self.publish(method="method-2")[0])       # the code or model changed since
        (self.staged / SPLITS[2] / "db" / "index.md").write_text("changed after the tests\n")
        ok, message = self.publish()
        self.assertFalse(ok)
        self.assertIn("changed after it was built", message)
        self.assertIn("staged set changed after the tests passed", message)
        self.assertEqual(self.published(), {"old"})

    def test_bundles_of_another_or_of_mixed_methods_are_never_certified_or_published(self) -> None:
        # the set was built by method A, the tests pass under method B
        with self.assertRaises(ValueError):
            staged_proof.certify(self.run_dir, self.staged, "method-B")
        ok, message = self.publish(method="method-B")
        self.assertFalse(ok)
        self.assertIn("built by another method", message)
        # one split rebuilt by another method: no single method, so no certificate
        self.build(SPLITS[-1], "method-2")
        with self.assertRaises(ValueError):
            staged_proof.certify(self.run_dir, self.staged, "method-1")
        self.assertEqual(self.published(), {"old"})

    def test_a_marker_needs_exactly_the_bundles_its_build_froze(self) -> None:
        with self.assertRaises(ValueError):                        # a leftover bundle of an earlier call
            self.build(SPLITS[0], "method-1", extra="stale-db")
        (self.staged / SPLITS[0] / "stale-db").rmdir()
        work = self.build(SPLITS[1], "method-1")
        (self.staged / SPLITS[1] / "db" / "index.md").write_text("edited after freeze\n")
        with self.assertRaises(ValueError):
            staged_proof.mark(self.run_dir, self.staged, SPLITS[1], work)


class SwapTest(unittest.TestCase):
    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        root = Path(directory.name)
        self.staging, self.final = root / "work/staging/db", root / "bundles/split/db"
        for path, text in ((self.staging, "new"), (self.final, "old")):
            path.mkdir(parents=True)
            (path / "index.md").write_text(text)

    def test_the_new_bundle_replaces_the_old_one(self) -> None:
        swap_in(self.staging, self.final, "run")
        self.assertEqual((self.final / "index.md").read_text(), "new")
        self.assertEqual(list(self.final.parent.iterdir()), [self.final])     # the old one is gone

    def test_a_failed_move_puts_the_old_bundle_back(self) -> None:
        # the second move fails; the published path must not stay empty
        calls = []

        def flaky(source: Path, target: Path) -> None:
            calls.append(source)
            if len(calls) == 2:
                raise OSError("disk full")
            os.rename(source, target)
        with self.assertRaises(OSError):
            swap_in(self.staging, self.final, "run", rename=flaky)
        self.assertEqual((self.final / "index.md").read_text(), "old")
        self.assertEqual(list(self.final.parent.iterdir()), [self.final])     # no .previous- left behind
        self.assertTrue(self.staging.is_dir())


if __name__ == "__main__":
    unittest.main()
