"""Agreement of returned review sheets: reading decisions, matching the key and Cohen's kappa."""
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from evaluation.statement_audit import block, bootstrap_kappa, decision_of, kappa, main, wilson

STATEMENTS = ["Column a holds a count.", "Code 'S' marks schools.", "Column b is never NULL.", "Table t lists districts."]
MODEL = ["correct", "partly", "wrong", "correct"]
LABELS = [("accepted", "verbatim"), ("candidate", "model-proposal"), ("candidate", "model-extraction"), ("accepted", "model-proposal")]


def write_audit(folder: Path, reviews: dict[str, list[str]], statements: list[str] = STATEMENTS) -> None:
    ids = [f"https://example.org/claim/{i}" for i in range(len(STATEMENTS))]
    (folder / "verdicts.json").write_text(json.dumps([{"id": i, "statement": s} for i, s in zip(ids, STATEMENTS)]))
    (folder / "review-key.json").write_text(json.dumps({"items": [
        {"item": n, "id": i, "database": "db", "basis": "documented" if n % 2 else "hypothesized", "modelVerdict": m}
        for n, (i, m) in enumerate(zip(ids, MODEL), 1)]}))
    graph = folder / "bundles" / "s" / "db" / "graph"
    graph.mkdir(parents=True)
    (graph / "context.ttl").write_text("@prefix kord: <https://w3id.org/kord/vocab/> .\n" + "".join(
        f'<{i}> a kord:Claim ; kord:lifecycle "{lc}" ; kord:extractionMethod "{ex}" .\n' for i, (lc, ex) in zip(ids, LABELS)))
    (folder / "design.json").write_text(json.dumps({"split": "s"}))
    (folder / "reviews").mkdir()
    for name, decisions in reviews.items():
        text = "# Review\n\n**Reviewer:** someone\n\n---\n\n" + "\n---\n\n".join(
            block(f"## {n}", s, "db.t", "evidence", d) for n, (s, d) in enumerate(zip(statements, decisions), 1))
        (folder / "reviews" / f"{name}.md").write_text(text)


class AgreementTest(unittest.TestCase):
    def test_decision_words_are_read_leniently(self):
        self.assertEqual(decision_of(" Unverifiably."), "unverifiable")
        self.assertEqual(decision_of("partly - the unit is not shown"), "partly")
        self.assertEqual(decision_of("WRONG"), "wrong")
        self.assertIsNone(decision_of(""))
        self.assertIsNone(decision_of("maybe"))

    def test_kappa_matches_a_hand_computation(self):
        # agreement 3/4, expected (2/4*1/4 + 1/4*2/4 + 1/4*1/4) = 5/16, kappa = (12/16-5/16)/(11/16) = 7/11
        r = kappa(["correct", "correct", "partly", "wrong"], ["correct", "partly", "partly", "wrong"],
                  ("correct", "partly", "wrong", "unverifiable"))
        self.assertEqual(r["agreement"], 0.75)
        self.assertAlmostEqual(r["kappa"], round(7 / 11, 4))

    def test_agreement_of_sheets_with_each_other_and_the_model(self):
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d)
            write_audit(folder, {"review_1": ["correct", "partly", "wrong", "correct"],
                                 "review_2": ["correct", "partly", "unverifiably", "wrong"]})
            with redirect_stdout(io.StringIO()):
                self.assertEqual(main(["agreement", "--dir", str(folder), "--bundle-dir", str(folder / "bundles"), "--resamples", "200"]), 0)
            r = json.loads((folder / "agreement.json").read_text())
        self.assertEqual(r["sheets"], ["review_1.md", "review_2.md"])
        self.assertEqual(r["pairs"]["model vs review_1"]["verdicts"], {"n": 4, "agreement": 1.0, "kappa": 1.0, "bootstrap95": [1.0, 1.0]})
        self.assertEqual(r["pairs"]["review_1 vs review_2"]["verdicts"]["agreement"], 0.5)
        self.assertEqual(r["counts"]["review_2"]["documented"]["unverifiable"], 1)
        self.assertEqual(r["shares"]["model"]["lifecycle"]["accepted"]["correct"]["k"], 2)
        self.assertEqual(r["shares"]["review_2"]["lifecycle"]["candidate"]["wrong"]["k"], 0)
        self.assertEqual(r["shares"]["review_2"]["extractionMethod"]["model-proposal"]["correct"]["n"], 2)
        self.assertEqual(r["wrongOverlap"], {"modelWrong": 1, "review_1": 1, "review_2": 0, "allReviewers": 0})

    def test_wilson_interval_matches_known_values(self):
        self.assertEqual(wilson(57, 60), [0.863, 0.9829])
        self.assertEqual(wilson(0, 10)[0], 0.0)
        self.assertEqual(wilson(10, 10)[1], 1.0)

    def test_bootstrap_is_fixed_by_its_seed(self):
        a = ["correct", "partly", "wrong", "correct", "unverifiable", "correct"] * 5
        b = ["correct", "correct", "wrong", "correct", "unverifiable", "partly"] * 5
        first = bootstrap_kappa(a, b, ("correct", "partly", "wrong", "unverifiable"), 500, 0)
        self.assertEqual(first, bootstrap_kappa(a, b, ("correct", "partly", "wrong", "unverifiable"), 500, 0))
        self.assertLessEqual(first[0], kappa(a, b, ("correct", "partly", "wrong", "unverifiable"))["kappa"])
        self.assertGreaterEqual(first[1], kappa(a, b, ("correct", "partly", "wrong", "unverifiable"))["kappa"])

    def test_a_sheet_with_another_statement_or_no_decision_is_refused(self):
        for statements, decisions in ((STATEMENTS[:3] + ["Something else."], ["correct"] * 4),
                                      (STATEMENTS, ["correct", "correct", "", "correct"])):
            with tempfile.TemporaryDirectory() as d:
                write_audit(Path(d), {"review_1": decisions}, statements)
                with self.assertRaises(SystemExit):
                    main(["agreement", "--dir", d, "--bundle-dir", str(Path(d) / "bundles")])


if __name__ == "__main__":
    unittest.main()
