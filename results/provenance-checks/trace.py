"""Find direct citations of two disputed CSV rows in all 71 KORD v1.1.0 graphs.

Usage: python trace.py /path/to/kord
Requires RDFLib. No database or language model is required.
"""
import json
from pathlib import Path
import sys
from collections import Counter

import rdflib as rdf

if len(sys.argv) != 2:
    raise SystemExit(__doc__)
repo = Path(sys.argv[1])
k = rdf.Namespace("https://w3id.org/kord/vocab/")
audit = json.loads((repo / "results/statement-audit/verdicts.json").read_text())
seeds = [x for x in audit if x["basis"] == "documented" and x["verdict"] == "wrong"]
assert {x["label"] for x in seeds} == {"races.date", "loan.payments"}
query = Path(__file__).with_name("trace.rq").read_text()
match_quote = "  ?seed k:quote ?quote . ?claim k:quote ?quote ."
assert query.count(match_quote) == 1
by_row = query.replace(match_quote, "")
binding = "  BIND(<financial/tables/loan#col-payments-unit> AS ?seed)"
assert by_row.count(binding) == 1
g = rdf.Graph()
paths = sorted((repo / "bundles").glob("*/*/graph/context.ttl"))
assert len(paths) == 71
for path in paths:
    g.parse(path, format="turtle")
print(f"{len(paths)} graphs, {len(g):,} distinct triples in the union")
counts = Counter()
for x in audit:
    c = rdf.URIRef(x["id"])
    assert str(g.value(c, k.statement)) == x["statement"]
    if str(g.value(c, k.extractionMethod)) == "model-extraction" and x["basis"] == "documented":
        counts[str(g.value(c, k.lifecycle)), x["kind"]] += 1
print("Audited extractions by status and kind:", sorted(counts.items()))
for item in seeds:
    seed = rdf.URIRef(item["id"])
    p = g.value(seed, k.evidence, any=False)
    print("\nSeed", seed)
    print("Source file hash", g.value(p, k.sourceVersion))
    print("Row", g.value(p, k.locator))
    bound_row = by_row.replace(binding, f"  BIND(<{seed}> AS ?seed)")
    rows = sorted(g.query(bound_row), key=lambda r: str(r.claim))
    scopes = {r.scope for r in rows}
    print(len(rows), "claims in", len(scopes), "scopes, including the seed")
    assert len(scopes) == 4
    assert len(rows) == (4 if item["label"] == "races.date" else 8)
    for row in rows:
        print(row.claim, g.value(row.claim, k.lifecycle), g.value(row.claim, k.statement), g.value(row.claim, k.quote) or "-", sep=" | ")
    if g.value(seed, k.quote) is not None:
        assert item["label"] == "loan.payments"
        exact = sorted(g.query(query), key=lambda r: str(r.claim))
        print("Same source row and quotation:", len(exact), "claims")
        assert len(exact) == 4 and len({r.scope for r in exact}) == 4
        for r in exact:
            assert g.value(r.claim, k.statement) == g.value(seed, k.statement)
            print(r.claim)

frequency = Path(__file__).with_name("quotes.rq").read_text()
results = list(g.query(frequency))
print("\nCSV rows with quotations by source file hash and locator:", len(results))
print("Rows with multiple distinct quotations:", sum(int(x.n) > 1 for x in results))

assert len(results) == 425 and sum(int(x.n) > 1 for x in results) == 140
