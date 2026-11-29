# Tutorial: use an existing bundle

This tutorial walks you through a published KORD bundle, from reading its pages to querying its graph and preparing context for a language model. You can follow the examples with Python 3 and this repository, without downloading benchmark data or configuring a model key. For creating your own bundles, see [TUTORIAL-BUILD.md](TUTORIAL-BUILD.md).

1. [Install](#1-install)
2. [Find a bundle](#2-find-a-bundle)
3. [Read it](#3-read-it)
4. [Query its graph](#4-query-its-graph)
5. [Give it to a model](#5-give-it-to-a-model)

## 1. Install

```bash
git clone https://github.com/wagner-niklas/kord.git && cd kord
```

```bash
python3 -m venv .venv && .venv/bin/python -m pip install -r requirements.txt
```

## 2. Find a bundle

You will find each bundle in `bundles/<split>/<database>/`. The collection covers the 9 development databases from BIRD train, BIRD Mini-Dev in SQLite, MySQL and PostgreSQL, and BIRD dev, as summarized in the [README](../README.md#bundles). You can browse the collection through the DCAT catalog in `bundles/catalog.jsonld` and find its tag, builder freeze and method fingerprint in `bundles/publication.json`. We use [California Schools](../bundles/bird-mini-dev-sqlite/california-schools) for the examples below.

## 3. Read it

Start with the bundle's [index.md](../bundles/bird-mini-dev-sqlite/california-schools/index.md), which introduces the tables and their relationships and links to every page. The folders group descriptions by topic, including concepts, value meanings, calculations and source references. Each page combines Markdown with a YAML-LD header. [METHOD §0](METHOD.md#0-the-bundle) explains the layout, and [vocab.md](../bundles/profiles/kord/vocab.md) defines the vocabulary.

Each statement tells you where it came from. Its **evidence basis** distinguishes schema declarations (*declared*), source passages (*documented*), measurements (*observed*) and model proposals (*hypothesized*). Its **lifecycle** shows whether the publication rules accepted it or kept it as a candidate. You can use these fields together with the recorded checks to decide which statements suit your task.

## 4. Query its graph

The page headers form an RDF graph that you can load from `graph/context.ttl`. The same folder contains the conceptual model in `graph/conceptual-model.ttl` and the SHACL shapes used for validation. The example below uses RDFLib to list accepted statements drawn from source passages:

```bash
.venv/bin/python - <<'EOF'
import rdflib

g = rdflib.Graph().parse("bundles/bird-mini-dev-sqlite/california-schools/graph/context.ttl")
query = """
PREFIX kord: <https://w3id.org/kord/vocab/>
SELECT ?about ?statement WHERE {
  ?claim a kord:Claim ;
         kord:evidenceBasis "documented" ;
         kord:lifecycle "accepted" ;
         kord:about ?about ;
         kord:statement ?statement .
} ORDER BY ?about LIMIT 5
"""
for about, statement in g.query(query):
    print(about.split("/")[-1], "|", statement[:90])
EOF
```

In the graph, each statement is a `kord:Claim` linked to its subject through `kord:about`. The `kord:statement` holds its text, and the evidence-basis, lifecycle and extraction-method fields explain its origin and publication status. Where a quotation or data check applies, you can retrieve `kord:quote`, `kord:quoteIntegrity` and `kord:dataCrossCheck` to examine that evidence.

For more examples, run `evaluation/sparql_demo.py`. It combines the graphs in a split and shows queries for evidence and lifecycle counts, verified quotations, unresolved hypotheses, executable rules and open questions. Each query is printed with its results so you can adapt it for your own analysis:

```bash
.venv/bin/python -m evaluation.sparql_demo --split bird-mini-dev-sqlite
```

`--split` takes any folder under `bundles/`, and `--rows` sets how many rows each answer shows.

## 5. Give it to a model

To prepare context for a language model, collect the Markdown text from `index.md` and the other pages. The example below removes the YAML-LD headers because their fields are also presented in the readable text. This is the representation that `evaluation/fixed_prompt.py` inserts between the schema and question in BIRD's prompt:

```bash
.venv/bin/python - <<'EOF'
from pathlib import Path
from evaluation.fixed_prompt import FRONTMATTER, pages

bundle = Path("bundles/bird-mini-dev-sqlite/california-schools")
text = "\n\n".join(
    f"=== {page.relative_to(bundle)} ===\n"
    + FRONTMATTER.sub("", page.read_text(encoding="utf-8"), count=1).strip()
    for page in pages(bundle))
print(len(text.split()), "words in", len(pages(bundle)), "pages")
print(text[:300])
EOF
```

Full bundles provide substantial context: in the Claude Mini-Dev runs, prompts average about 58,000 tokens when the bundle is supplied with BIRD's schema and question. For a smaller prompt, you can query the graph for selected statements or the tables relevant to your question. This gives you a way to explore different retrieval strategies using the same published descriptions.
