"""Recovery of declared foreign keys by data-driven discovery (no model calls).

For each database, the deterministic discovery of pipeline.fk_discovery runs with every
declared foreign key hidden, so neither the declarations nor their target keys are known to
it; declared primary and unique keys stay visible. Its proposals are compared with the
declared single-column foreign keys, which serve as the reference set:

- recovered: a proposal with the declared source column, target table and target column;
- eligible: a declared key whose data form a partial inclusion dependency that discovery
  tests (matching type affinity, unique NULL-free target, at most 5 % unmatched distinct
  source values), i.e. one discovery can find at all;
- other proposals: proposals that match no declared key. They are not necessarily wrong,
  since BIRD leaves real references undeclared, so precision against the declarations is a
  lower bound.

Composite declared keys are counted but outside the reference set, since discovery proposes
single-column keys only. The limits are those of the method freeze.

  .venv/bin/python -m evaluation.fk_recovery external/data/bird-mini-dev/sqlite --out work/fk-recovery.json
"""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import fields
from pathlib import Path

from pipeline import fk_discovery, inventory, joins
from pipeline.config import Limits

FREEZE = Path(__file__).resolve().parents[1] / "freeze" / "bird-train-subset-2026-11-23b.json"


def frozen_limits() -> Limits:
    frozen = json.loads(FREEZE.read_text())["limits"]
    names = {f.name for f in fields(Limits)}
    return Limits(**{k: v for k, v in frozen.items() if k in names})


def evaluate(db: Path, limits: Limits) -> dict:
    conn = inventory.connect_ro(db)
    struct = inventory.structure(conn)
    declared = [r for r in joins.declared_relationships(struct) if not r.get("skip")]
    unary = {(r["sourceTable"], r["pairs"][0][0], r["targetTable"], r["pairs"][0][1])
             for r in declared if len(r["pairs"]) == 1}
    composite = sum(1 for r in declared if len(r["pairs"]) > 1)
    found = fk_discovery.discover(conn, struct, [], limits)
    proposed = {(fk["dependent"][0], fk["dependent"][1], fk["referenced"][0], fk["referenced"][1])
                for fk in found["foreignKeys"]}
    tested = {(d["dependent"], d["referenced"]) for d in found["audit"]["inclusionDependencies"]}
    eligible = {r for r in unary if (f"{r[0]}.{r[1]}", f"{r[2]}.{r[3]}") in tested}
    label = lambda r: f"{r[0]}.{r[1]} -> {r[2]}.{r[3]}"
    return {
        "database": db.stem, "declaredUnary": len(unary), "declaredComposite": composite,
        "eligible": len(eligible), "proposed": len(proposed), "recovered": len(proposed & unary),
        "recoveredEligible": len(proposed & eligible),
        "missedEligible": sorted(label(r) for r in eligible - proposed),
        "ineligible": sorted(label(r) for r in unary - eligible),
        "otherProposals": sorted(label(r) for r in proposed - unary),
        "seconds": found["audit"]["seconds"], "budgetExhausted": found["audit"]["timeBudgetExhausted"],
        "untestedColumns": len(found["audit"]["untestedColumns"]),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("root", type=Path, help="folder with <db>/<db>.sqlite files")
    ap.add_argument("--out", type=Path)
    args = ap.parse_args()
    limits = frozen_limits()
    results = []
    for db in sorted(args.root.glob("*/*.sqlite")):
        r = evaluate(db, limits)
        results.append(r)
        print(f"{r['database']:26s} declared {r['declaredUnary']:3d} (+{r['declaredComposite']} composite)  "
              f"eligible {r['eligible']:3d}  proposed {r['proposed']:3d}  recovered {r['recovered']:3d}  "
              f"other {len(r['otherProposals']):2d}  {r['seconds']}s", flush=True)
    tot = {k: sum(r[k] for r in results) for k in ("declaredUnary", "declaredComposite", "eligible", "proposed",
                                                    "recovered", "recoveredEligible")}
    tot["other"] = sum(len(r["otherProposals"]) for r in results)
    print("total", json.dumps(tot))
    if tot["declaredUnary"] and tot["proposed"]:
        print(f"recall {tot['recovered']}/{tot['declaredUnary']} = {tot['recovered']/tot['declaredUnary']:.3f}; "
              f"recall on eligible {tot['recoveredEligible']}/{tot['eligible']} = "
              f"{tot['recoveredEligible']/max(tot['eligible'],1):.3f}; "
              f"precision against declarations {tot['recovered']}/{tot['proposed']} = {tot['recovered']/tot['proposed']:.3f}")
    if args.out:
        args.out.write_text(json.dumps({"total": tot, "databases": results}, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
