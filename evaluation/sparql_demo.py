"""Competency questions over the bundle graph: what the RDF layer answers that the text cannot.

Loads graph/context.ttl of every bundle of a split into one RDF graph (RDFLib) and answers each
question with one SPARQL query over the KORD vocabulary (https://w3id.org/kord/vocab/). The
queries use only what the headers state: provenance (evidenceBasis, extractionMethod, quote and
data checks), the lifecycle of a statement, rules and open questions.

  .venv/bin/python -m evaluation.sparql_demo --split bird-mini-dev-sqlite"""
from __future__ import annotations

import argparse
import sys
import time

import rdflib

from pipeline.config import BUNDLE_DIR

PREFIXES = """PREFIX kord: <https://w3id.org/kord/vocab/>
PREFIX dct: <http://purl.org/dc/terms/>
PREFIX csvw: <http://www.w3.org/ns/csvw#>
"""
DB = 'REPLACE(STRAFTER(STR(?s), "/bundle/"), "^[^/]+/([^/]+)/.*$", "$1")'   # the database of a node

QUESTIONS = [
    ("CQ1 How are the statements distributed over their evidence and lifecycle?",
     """SELECT ?basis ?lifecycle (COUNT(?s) AS ?statements) WHERE {
          ?s a kord:Claim ; kord:evidenceBasis ?basis ; kord:lifecycle ?lifecycle }
        GROUP BY ?basis ?lifecycle ORDER BY ?basis ?lifecycle"""),
    ("CQ2 How many documented statements carry a quote verified against its source passage?",
     """SELECT ?quoteIntegrity (COUNT(?s) AS ?statements) WHERE {
          ?s a kord:Claim ; kord:evidenceBasis "documented" ; kord:quoteIntegrity ?quoteIntegrity }
        GROUP BY ?quoteIntegrity"""),
    ("CQ3 Which statements are only hypothesized by a model and not confirmed by a check against the data (per database)?",
     f"""SELECT ?database (COUNT(?s) AS ?statements) WHERE {{
          ?s a kord:Claim ; kord:evidenceBasis "hypothesized" .
          FILTER NOT EXISTS {{ ?s kord:dataCrossCheck "passed" }}
          BIND({DB} AS ?database) }}
        GROUP BY ?database ORDER BY DESC(?statements)"""),
    ("CQ4 Which documented rules can be executed in their database, and how many columns does each use?",
     f"""SELECT ?database ?title (COUNT(DISTINCT ?column) AS ?columns) ?sql WHERE {{
          ?s a kord:Rule ; kord:executionState "executable" ; dct:title ?title ; kord:sqlExpression ?sql ;
             kord:usesColumn ?column .
          BIND({DB} AS ?database) }}
        GROUP BY ?database ?title ?sql ORDER BY ?database ?title"""),
    ("CQ5 How many open questions does each bundle record?",
     f"""SELECT ?database (COUNT(?s) AS ?openQuestions) WHERE {{
          ?s a kord:KnowledgeGap . BIND({DB} AS ?database) }}
        GROUP BY ?database ORDER BY DESC(?openQuestions)"""),
]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--split", default="bird-mini-dev-sqlite")
    parser.add_argument("--rows", type=int, default=12, help="rows shown per answer")
    args = parser.parse_args(argv)
    graph = rdflib.Graph()
    files = sorted((BUNDLE_DIR / args.split).glob("*/graph/context.ttl"))
    started = time.monotonic()
    for path in files:
        graph.parse(path)
    print(f"Loaded {len(files)} bundle graphs of {args.split}: {len(graph):,} triples in {time.monotonic() - started:.1f} s\n")
    for title, query in QUESTIONS:
        result = list(graph.query(PREFIXES + query))
        names = [str(v) for v in graph.query(PREFIXES + query).vars]
        print(f"### {title}\n\n```sparql\n{query.strip()}\n```\n")
        print("| " + " | ".join(names) + " |\n|" + "---|" * len(names))
        for r in result[: args.rows]:
            print("| " + " | ".join(str(x).replace("\n", " ")[:90] if x is not None else "" for x in r) + " |")
        if len(result) > args.rows:
            print(f"| … {len(result) - args.rows} more rows | " + " | " * (len(names) - 1))
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
