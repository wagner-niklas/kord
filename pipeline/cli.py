"""Command line for the build pipeline.

  python -m pipeline run --benchmark bird-train-subset --db cookbook --llm fake
  python -m pipeline list --benchmark bird-dev
  python -m pipeline freeze --benchmark bird-train-subset --run-id <run> --name train-v1
  python -m pipeline diagram
"""
from __future__ import annotations

import argparse
import datetime as _dt
import json
import sys

from pipeline.config import BENCHMARKS, ConfigError, build_config, freeze_gate, write_freeze_manifest


def _parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="python -m pipeline", description="KORD bundle builder")
    sub = p.add_subparsers(dest="command", required=True)

    def common(sp: argparse.ArgumentParser) -> None:
        sp.add_argument("--benchmark", required=True, choices=sorted(BENCHMARKS))
        sp.add_argument("--db", action="append", help="database name; repeat for several (default: all)")
        sp.add_argument("--limit", type=int, help="build at most this many databases")
        sp.add_argument("--llm", default="dry-run", choices=["live", "replay", "fake", "dry-run", "off"],
                        help="model mode (default dry-run: records requests, makes no call; replay: only the "
                             "recorded answers of the published build, no key and no call)")
        sp.add_argument("--deterministic-only", action="store_true", help="skip every LLM state")
        sp.add_argument("--freeze-manifest", help="frozen train manifest; required for evaluation data")
        sp.add_argument("--run-id", default=_dt.datetime.now().strftime("run-%Y%m%d-%H%M%S"))
        sp.add_argument("--max-repair-attempts", type=int)
        sp.add_argument("--publish-root", help="write validated bundles under this directory instead of bundles/; "
                                               "their links still point to bundles/ (for staged rebuilds)")
        sp.add_argument("--twin-run", help="server dialects: run id of the SQLite build of the same databases, "
                                           "whose model answers this build takes (names mapped, every check rerun)")

    common(sub.add_parser("run", help="build bundles"))
    common(sub.add_parser("list", help="list the databases a run would build"))
    fr = sub.add_parser("freeze", help="write a freeze manifest from the current method")
    common(fr)
    fr.add_argument("--name", required=True)
    fr.add_argument("--method-only", action="store_true",
                    help="freeze the current method without naming an executed run (labelled as such)")
    sub.add_parser("diagram", help="print the per-bundle state diagram (Mermaid)")
    return p


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    if args.command == "diagram":
        from pipeline.build import mermaid
        print(mermaid(), end="")
        return 0
    try:
        cfg = build_config(args)
    except ConfigError as exc:
        print(f"config: {exc}", file=sys.stderr)
        return 2
    if args.command == "freeze":
        if BENCHMARKS[cfg.benchmark]["evaluation"]:
            print("freeze manifests are written from BIRD train runs only", file=sys.stderr)
            return 2
        try:
            print(write_freeze_manifest(cfg, args.name, method_only=args.method_only))
        except ConfigError as exc:
            print(f"freeze: {exc}", file=sys.stderr)
            return 2
        return 0
    from pipeline.build import discover_databases, run
    if args.command == "list":
        for name, path in discover_databases(cfg):
            print(f"{name}\t{path}")
        return 0
    try:
        freeze_gate(cfg)
    except ConfigError as exc:
        print(f"freeze gate: {exc}", file=sys.stderr)
        return 3
    report = run(cfg)
    print(json.dumps({"run": report["run"], "databases": [(d["database"], d["status"]) for d in report["databases"]],
                      "report": str(cfg.work_dir / "report.md")}, indent=1))
    return 0 if all(d["status"] == "frozen" for d in report["databases"]) else 1
