# Provenance checks on the KORD v1.1.0 bundles

Three analyses reported in the paper, run on the published v1.1.0 release without a model or API key.
None changes a bundle.

| Script | Paper | What it does | Result |
|---|---|---|---|
| `trace.py` with `trace.rq`, `quotes.rq` | Sect. 4.3, Tracing a source error | Queries the union of all 71 graphs for claims that cite the same source file version and row (`k:sourceVersion`, `k:locator`) as an audited claim the raters rejected, then also requires the same quotation (`k:quote`) | `loan.payments`, unit "month": 8 claims cite row 7 of `loan.csv`, 4 of them quote the unit, one per bundle of the database |
| `export.py` | Sect. 4.2 | Generates the R2RML mappings twice: as published, and with the pattern `?claim k:about ?r ; k:evidenceBasis "declared"` added to the link queries | 98 of 103 relationships kept, 60,418 fewer linked row pairs, among them all 56,822 links from `cards.setCode` to `sets.code` |
| `formula1.py` | Sect. 6, Generalizability | Re-executes Haiku's archived SQL for the 55 Mini-Dev SQLite Formula 1 questions without hints on a read-only connection where empty `qualifying.q2` and `q3` values are NULL; reference results stay on the original data | schema + KORD 28 → 42 of 55 matches, schema alone 40 → 41; post hoc, no SQL regenerated |

The `*-results.txt` files hold the outputs.

## Reproducing

Python 3.11 or later with RDFLib 7.6.0, a checkout of KORD v1.1.0 (tested: da2e8c1), the Mini-Dev 2026
SQLite snapshots as set up by `init.sh`, and for `formula1.py` the v1.1.0 release asset
`kord-evaluation-answers-2026-11-29.tar.gz`. The scripts check the input digests and open databases
read-only.

```sh
python trace.py /path/to/kord
python export.py /path/to/kord /path/to/mini-dev/sqlite
python formula1.py /path/to/kord-evaluation-answers-2026-11-29.tar.gz /path/to/mini-dev
```

`export.py` counts linked row pairs with SQL; only the default export was also materialized with
Morph-KGC (Sect. 4.2).
