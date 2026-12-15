# KORD: Provenance-Aware Knowledge for Relational Databases

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24679018.svg)](https://doi.org/10.5281/zenodo.24679018)

KORD (Knowledge for Relational Databases) brings together the knowledge needed to work with a relational database. It reads the schema, data and documentation to build a **bundle**: a Markdown wiki explaining column meanings, value codes, relationships and documented calculations. The YAML-LD headers give these descriptions a shared structure, so you can read the pages directly or query them as an RDF graph. Source links and recorded checks let you examine a description before using it, including whether it was documented or proposed by a model.

We evaluate the bundles on BIRD, a text-to-SQL benchmark. With KORD, Claude Opus 5.5 reaches 89.6 % execution accuracy on BIRD Mini-Dev 2026 in inspect mode, averaged across SQLite, MySQL and PostgreSQL, and 79.6 % on BIRD dev with corrected annotations in the single-call setting. The [results below](#results) cover all evaluated models and input conditions. Further results, including inspect mode on BIRD dev, will follow.

## Bundles

The current publication, `2026-11-23b`, contains 71 bundles built with the same frozen method. Its name records the build date, with `b` identifying the second build that day. Each publication keeps its own identifier so you can find the bundles used for a particular result or citation.

| Split | Bundles |
|---|---:|
| BIRD train subset, for development (SQLite, with our MySQL and PostgreSQL copies) | 9 + 9 + 9 |
| BIRD Mini-Dev 2026 (SQLite, MySQL, PostgreSQL) | 11 + 11 + 11 |
| BIRD dev, corrected annotations of 2025-11-06 | 11 |

Bundles are in `bundles/<split>/<database>/`, and `bundles/catalog.jsonld` lists them as a DCAT catalog. A **freeze** (`freeze/*.json`) records the method with checksums.

For a first example, open the [California Schools Excellence Rate](bundles/bird-mini-dev-sqlite/california-schools/rules/excellence-rate.md) to see a documented calculation with its source and executable expression. You can retrieve the same information with SPARQL, including the verified quotation and the data check that remains unresolved. The demonstration in `evaluation/sparql_demo.py` queries all 11 Mini-Dev SQLite bundles together, covering 76,211 triples, 1,114 documented claims, 585 hypotheses, 104 declared claims, 9 observed claims and 53 executable rules.

## Getting started

- [docs/TUTORIAL-USE.md](docs/TUTORIAL-USE.md): **Use a bundle.** Read the pages, run SPARQL queries and prepare context for a language model. You can explore the published bundles with Python, without downloading the databases or configuring a model key.
- [docs/TUTORIAL-BUILD.md](docs/TUTORIAL-BUILD.md): **Build and evaluate bundles.** Set up the builder, create a bundle for your database and reproduce the published builds. The tutorial also covers evaluation and tests.
- [docs/METHOD.md](docs/METHOD.md): **Understand the method.** Follow the construction stages and learn how the checks, dialects and reproduction process fit together.

To try the graph queries, clone the repository, install the dependencies and run the demonstration:

```bash
git clone https://github.com/wagner-niklas/kord.git && cd kord
```

```bash
python3 -m venv .venv && .venv/bin/python -m pip install -r requirements.txt
```

```bash
.venv/bin/python -m evaluation.sparql_demo --split bird-mini-dev-sqlite
```

## Results

We use BIRD to test whether a bundle helps a language model answer questions about a database. BIRD's Mini-Dev 2026 contains 500 questions in each of SQLite, MySQL and PostgreSQL, while BIRD dev contains 1,534 questions with the corrected annotations of 2025-11-06. We report execution accuracy (EX, %). Our Mini-Dev release is pinned to commit `5b256b5`, which revises reference SQL, clarifies questions and removes hints that supplied answers or unnecessary query guidance. These results should be compared with runs using the same release.

Both modes are zero-shot with the prompt proposed by BIRD:

- **Single call:** the model writes a query from the supplied context. We score it without returning the execution result to the model. A Mistral reply that its server cuts off is repeated, up to five calls, so its calls per question exceed 1.
- **Inspect mode:** the model sees its query's result or error and can review its answer. It repeats a query to submit it or writes a correction, with up to three candidate queries per question. The protocol in `inspect_mode/` was frozen on BIRD train before the Mini-Dev runs.

The **context** column shows which database description the model receives: the schema, the schema with BIRD's description files, the schema with the bundle text, or the bundle on its own. **Hints** indicates whether the prompt also includes BIRD's per-question evidence, such as a definition or calculation. The Claude models use Anthropic's default sampling, and Mistral Small 4 runs on a self-hosted endpoint at temperature 0. The tables are generated from the recorded runs by `evaluation/results_table.py`.

### Execution accuracy

| Mode | Context | Model | Hints | Mini-Dev SQLite | MySQL | PostgreSQL | Mini-Dev mean | BIRD dev | Calls / question | Prompt tokens / question |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| Single call | Schema, reproduced | Mistral Small 4 | with | 20.4 | 19.8 | 19.4 | **19.87** | 56.5 | 1.00 | 2,702 |
| Single call | Schema + BIRD's description files | Mistral Small 4 | with | 23.4 | 23.0 | 19.4 | **21.93** | 55.5 | 1.00 | 4,673 |
| Single call | KORD bundle only | Mistral Small 4 | with | 27.8 | 28.6 | 21.8 | **26.07** | 56.1 | 1.06 | 39,668 |
| Single call | Schema + KORD bundle | Mistral Small 4 | with | 29.2 | 26.8 | 24.2 | **26.73** | 57.2 | 1.07 | 42,076 |
| Single call | Schema, reproduced | Mistral Small 4 | without | 18.4 | 20.8 | 18.2 | **19.13** | 45.3 | 1.00 | 2,682 |
| Single call | Schema + BIRD's description files | Mistral Small 4 | without | 22.4 | 22.0 | 20.8 | **21.73** | 48.2 | 1.00 | 4,653 |
| Single call | KORD bundle only | Mistral Small 4 | without | 27.2 | 26.0 | 23.2 | **25.47** | 49.2 | 1.06 | 39,648 |
| Single call | Schema + KORD bundle | Mistral Small 4 | without | 27.2 | 26.8 | 22.0 | **25.33** | 49.3 | 1.06 | 42,056 |
| *Single call* | *Schema, reported by BIRD* | *Claude Haiku 5.5* | *with* | *59.6* | *55.2* | *58.6* | *57.80* | *–* | *–* | *–* |
| Single call | Schema, reproduced | Claude Haiku 5.5 | with | 58.8 | 57.4 | 61.6 | **59.27** | 67.9 | 1.00 | 3,661 |
| Single call | Schema + BIRD's description files | Claude Haiku 5.5 | with | 60.4 | 54.4 | 59.2 | **58.00** | 67.7 | 1.00 | 6,647 |
| Single call | KORD bundle only | Claude Haiku 5.5 | with | 64.2 | 61.4 | 64.2 | **63.27** | 67.9 | 1.00 | 54,801 |
| Single call | Schema + KORD bundle | Claude Haiku 5.5 | with | 70.4 | 62.8 | 67.8 | **67.00** | 69.2 | 1.00 | 58,061 |
| Single call | Schema, reproduced | Claude Haiku 5.5 | without | 58.8 | 54.4 | 55.0 | **56.07** | 60.2 | 1.00 | 3,632 |
| Single call | Schema + BIRD's description files | Claude Haiku 5.5 | without | 58.2 | 52.0 | 55.4 | **55.20** | 61.5 | 1.00 | 6,617 |
| Single call | KORD bundle only | Claude Haiku 5.5 | without | 64.8 | 60.6 | 61.2 | **62.20** | 62.4 | 1.00 | 54,771 |
| Single call | Schema + KORD bundle | Claude Haiku 5.5 | without | 64.4 | 60.8 | 63.6 | **62.93** | 62.9 | 1.00 | 58,032 |
| *Single call* | *Schema, reported by BIRD* | *Claude Sonnet 5.5* | *with* | *86.6* | *80.4* | *85.6* | *84.20* | *–* | *–* | *–* |
| Single call | Schema, reproduced | Claude Sonnet 5.5 | with | 87.0 | 82.8 | 86.2 | **85.33** | 74.0 | 1.00 | 3,661 |
| Single call | KORD bundle only | Claude Sonnet 5.5 | with | 88.0 | 84.4 | 86.0 | **86.13** | 73.6 | 1.00 | 54,801 |
| Single call | Schema + KORD bundle | Claude Sonnet 5.5 | with | 91.2 | 83.2 | 86.2 | **86.87** | 74.3 | 1.00 | 58,061 |
| Single call | Schema, reproduced | Claude Sonnet 5.5 | without | 83.0 | 74.2 | 78.4 | **78.53** | 70.5 | 1.00 | 3,632 |
| Single call | KORD bundle only | Claude Sonnet 5.5 | without | 82.0 | 79.2 | 81.8 | **81.00** | 70.1 | 1.00 | 54,771 |
| Single call | Schema + KORD bundle | Claude Sonnet 5.5 | without | 83.6 | 79.4 | 81.6 | **81.53** | 69.0 | 1.00 | 58,032 |
| *Single call* | *Schema, reported by BIRD* | *Claude Opus 5.5* | *with* | *90.0* | *84.4* | *87.0* | *87.13* | *–* | *–* | *–* |
| Single call | Schema, reproduced | Claude Opus 5.5 | with | 91.4 | 86.6 | 86.6 | **88.20** | 80.2 | 1.00 | 3,661 |
| Single call | Schema + KORD bundle | Claude Opus 5.5 | with | 91.4 | 85.6 | 89.0 | **88.67** | 79.6 | 1.00 | 58,061 |
| Single call | Schema, reproduced | Claude Opus 5.5 | without | 86.8 | 80.6 | 84.8 | **84.07** | 77.3 | 1.00 | 3,632 |
| Single call | Schema + KORD bundle | Claude Opus 5.5 | without | 87.4 | 83.0 | 85.2 | **85.20** | 77.6 | 1.00 | 58,032 |
| Inspect mode | Schema | Mistral Small 4 | with | 25.8 | 27.8 | 30.0 | **27.87** | n/a | 2.54 | 8,355 |
| Inspect mode | Schema + KORD bundle | Mistral Small 4 | with | 35.0 | 33.8 | 35.2 | **34.67** | n/a | 2.57 | 113,224 |
| Inspect mode | Schema | Claude Haiku 5.5 | with | 70.4 | 68.4 | 72.4 | **70.40** | n/a | 2.24 | 9,401 |
| Inspect mode | Schema + KORD bundle | Claude Haiku 5.5 | with | 78.0 | 71.2 | 77.0 | **75.40** | n/a | 2.19 | 128,960 |
| Inspect mode | Schema + KORD bundle | Claude Sonnet 5.5 | with | 92.0 | 86.6 | 87.0 | **88.53** | n/a | 2.07 | 121,398 |
| Inspect mode | Schema + KORD bundle | Claude Opus 5.5 | with | 93.0 | 87.0 | 88.8 | **89.60** | n/a | 2.05 | 119,601 |

### Paired tests

Each comparison is tested question by question. The first query of an inspect-mode run is a fresh single call, so *Inspect mode vs its first query* shows what inspect mode adds.

<details>
<summary>Single call (exact McNemar test, Holm-corrected over the four splits)</summary>

| Model | Hints | Comparison (first vs second) | Split | Δ EX (points) | Only the first right | Only the second right | p (McNemar) | p (Holm) |
|---|---|---|---|---:|---:|---:|---:|---:|
| Mistral Small 4 | with | KORD bundle vs schema | Mini-Dev SQLite | +8.8 | 79 | 35 | 4.6e-05 | 0.00018 |
| Mistral Small 4 | with | KORD bundle vs schema | Mini-Dev MySQL | +7.0 | 74 | 39 | 0.0013 | 0.0038 |
| Mistral Small 4 | with | KORD bundle vs schema | Mini-Dev PostgreSQL | +4.8 | 68 | 44 | 0.029 | 0.059 |
| Mistral Small 4 | with | KORD bundle vs schema | BIRD dev | +0.8 | 131 | 119 | 0.49 | 0.49 |
| Mistral Small 4 | with | BIRD's descriptions vs schema | Mini-Dev SQLite | +3.0 | 57 | 42 | 0.16 | 0.48 |
| Mistral Small 4 | with | BIRD's descriptions vs schema | Mini-Dev MySQL | +3.2 | 50 | 34 | 0.1 | 0.4 |
| Mistral Small 4 | with | BIRD's descriptions vs schema | Mini-Dev PostgreSQL | +0.0 | 42 | 42 | 1 | 1 |
| Mistral Small 4 | with | BIRD's descriptions vs schema | BIRD dev | -0.9 | 91 | 105 | 0.35 | 0.71 |
| Mistral Small 4 | with | KORD bundle vs BIRD's descriptions | Mini-Dev SQLite | +5.8 | 65 | 36 | 0.0051 | 0.02 |
| Mistral Small 4 | with | KORD bundle vs BIRD's descriptions | Mini-Dev MySQL | +3.8 | 54 | 35 | 0.056 | 0.11 |
| Mistral Small 4 | with | KORD bundle vs BIRD's descriptions | Mini-Dev PostgreSQL | +4.8 | 62 | 38 | 0.021 | 0.063 |
| Mistral Small 4 | with | KORD bundle vs BIRD's descriptions | BIRD dev | +1.7 | 126 | 100 | 0.096 | 0.11 |
| Mistral Small 4 | with | KORD bundle only vs schema | Mini-Dev SQLite | +7.4 | 77 | 40 | 0.0008 | 0.0024 |
| Mistral Small 4 | with | KORD bundle only vs schema | Mini-Dev MySQL | +8.8 | 83 | 39 | 8.4e-05 | 0.00034 |
| Mistral Small 4 | with | KORD bundle only vs schema | Mini-Dev PostgreSQL | +2.4 | 60 | 48 | 0.29 | 0.58 |
| Mistral Small 4 | with | KORD bundle only vs schema | BIRD dev | -0.3 | 135 | 140 | 0.81 | 0.81 |
| Mistral Small 4 | with | KORD bundle only vs schema + KORD bundle | Mini-Dev SQLite | -1.4 | 42 | 49 | 0.53 | 0.98 |
| Mistral Small 4 | with | KORD bundle only vs schema + KORD bundle | Mini-Dev MySQL | +1.8 | 48 | 39 | 0.39 | 0.98 |
| Mistral Small 4 | with | KORD bundle only vs schema + KORD bundle | Mini-Dev PostgreSQL | -2.4 | 39 | 51 | 0.25 | 0.98 |
| Mistral Small 4 | with | KORD bundle only vs schema + KORD bundle | BIRD dev | -1.1 | 94 | 111 | 0.26 | 0.98 |
| Mistral Small 4 | without | KORD bundle vs schema | Mini-Dev SQLite | +8.8 | 81 | 37 | 6.3e-05 | 0.00025 |
| Mistral Small 4 | without | KORD bundle vs schema | Mini-Dev MySQL | +6.0 | 65 | 35 | 0.0035 | 0.007 |
| Mistral Small 4 | without | KORD bundle vs schema | Mini-Dev PostgreSQL | +3.8 | 54 | 35 | 0.056 | 0.056 |
| Mistral Small 4 | without | KORD bundle vs schema | BIRD dev | +4.0 | 179 | 118 | 0.00048 | 0.0014 |
| Mistral Small 4 | without | BIRD's descriptions vs schema | Mini-Dev SQLite | +4.0 | 53 | 33 | 0.04 | 0.12 |
| Mistral Small 4 | without | BIRD's descriptions vs schema | Mini-Dev MySQL | +1.2 | 43 | 37 | 0.58 | 0.58 |
| Mistral Small 4 | without | BIRD's descriptions vs schema | Mini-Dev PostgreSQL | +2.6 | 49 | 36 | 0.19 | 0.39 |
| Mistral Small 4 | without | BIRD's descriptions vs schema | BIRD dev | +2.9 | 145 | 101 | 0.006 | 0.024 |
| Mistral Small 4 | without | KORD bundle vs BIRD's descriptions | Mini-Dev SQLite | +4.8 | 71 | 47 | 0.034 | 0.1 |
| Mistral Small 4 | without | KORD bundle vs BIRD's descriptions | Mini-Dev MySQL | +4.8 | 61 | 37 | 0.02 | 0.079 |
| Mistral Small 4 | without | KORD bundle vs BIRD's descriptions | Mini-Dev PostgreSQL | +1.2 | 41 | 35 | 0.57 | 0.64 |
| Mistral Small 4 | without | KORD bundle vs BIRD's descriptions | BIRD dev | +1.1 | 139 | 122 | 0.32 | 0.64 |
| Mistral Small 4 | without | KORD bundle only vs schema | Mini-Dev SQLite | +8.8 | 80 | 36 | 5.4e-05 | 0.00022 |
| Mistral Small 4 | without | KORD bundle only vs schema | Mini-Dev MySQL | +5.2 | 69 | 43 | 0.018 | 0.027 |
| Mistral Small 4 | without | KORD bundle only vs schema | Mini-Dev PostgreSQL | +5.0 | 60 | 35 | 0.013 | 0.027 |
| Mistral Small 4 | without | KORD bundle only vs schema | BIRD dev | +3.8 | 191 | 132 | 0.0012 | 0.0036 |
| Mistral Small 4 | without | KORD bundle only vs schema + KORD bundle | Mini-Dev SQLite | +0.0 | 48 | 48 | 1 | 1 |
| Mistral Small 4 | without | KORD bundle only vs schema + KORD bundle | Mini-Dev MySQL | -0.8 | 41 | 45 | 0.75 | 1 |
| Mistral Small 4 | without | KORD bundle only vs schema + KORD bundle | Mini-Dev PostgreSQL | +1.2 | 42 | 36 | 0.57 | 1 |
| Mistral Small 4 | without | KORD bundle only vs schema + KORD bundle | BIRD dev | -0.1 | 101 | 103 | 0.94 | 1 |
| Claude Haiku 5.5 | with | KORD bundle vs schema | Mini-Dev SQLite | +11.6 | 105 | 47 | 2.9e-06 | 1.2e-05 |
| Claude Haiku 5.5 | with | KORD bundle vs schema | Mini-Dev MySQL | +5.4 | 77 | 50 | 0.021 | 0.041 |
| Claude Haiku 5.5 | with | KORD bundle vs schema | Mini-Dev PostgreSQL | +6.2 | 88 | 57 | 0.012 | 0.037 |
| Claude Haiku 5.5 | with | KORD bundle vs schema | BIRD dev | +1.3 | 67 | 47 | 0.075 | 0.075 |
| Claude Haiku 5.5 | with | BIRD's descriptions vs schema | Mini-Dev SQLite | +1.6 | 48 | 40 | 0.46 | 0.91 |
| Claude Haiku 5.5 | with | BIRD's descriptions vs schema | Mini-Dev MySQL | -3.0 | 36 | 51 | 0.13 | 0.53 |
| Claude Haiku 5.5 | with | BIRD's descriptions vs schema | Mini-Dev PostgreSQL | -2.4 | 41 | 53 | 0.26 | 0.77 |
| Claude Haiku 5.5 | with | BIRD's descriptions vs schema | BIRD dev | -0.2 | 55 | 58 | 0.85 | 0.91 |
| Claude Haiku 5.5 | with | KORD bundle vs BIRD's descriptions | Mini-Dev SQLite | +10.0 | 93 | 43 | 2.2e-05 | 8.7e-05 |
| Claude Haiku 5.5 | with | KORD bundle vs BIRD's descriptions | Mini-Dev MySQL | +8.4 | 91 | 49 | 0.00049 | 0.00097 |
| Claude Haiku 5.5 | with | KORD bundle vs BIRD's descriptions | Mini-Dev PostgreSQL | +8.6 | 89 | 46 | 0.00027 | 0.00081 |
| Claude Haiku 5.5 | with | KORD bundle vs BIRD's descriptions | BIRD dev | +1.5 | 63 | 40 | 0.03 | 0.03 |
| Claude Haiku 5.5 | with | KORD bundle only vs schema | Mini-Dev SQLite | +5.4 | 93 | 66 | 0.039 | 0.16 |
| Claude Haiku 5.5 | with | KORD bundle only vs schema | Mini-Dev MySQL | +4.0 | 79 | 59 | 0.11 | 0.32 |
| Claude Haiku 5.5 | with | KORD bundle only vs schema | Mini-Dev PostgreSQL | +2.6 | 80 | 67 | 0.32 | 0.64 |
| Claude Haiku 5.5 | with | KORD bundle only vs schema | BIRD dev | -0.1 | 63 | 64 | 1 | 1 |
| Claude Haiku 5.5 | with | KORD bundle only vs schema + KORD bundle | Mini-Dev SQLite | -6.2 | 18 | 49 | 0.00019 | 0.00078 |
| Claude Haiku 5.5 | with | KORD bundle only vs schema + KORD bundle | Mini-Dev MySQL | -1.4 | 36 | 43 | 0.5 | 0.5 |
| Claude Haiku 5.5 | with | KORD bundle only vs schema + KORD bundle | Mini-Dev PostgreSQL | -3.6 | 31 | 49 | 0.057 | 0.11 |
| Claude Haiku 5.5 | with | KORD bundle only vs schema + KORD bundle | BIRD dev | -1.4 | 23 | 44 | 0.014 | 0.042 |
| Claude Haiku 5.5 | without | KORD bundle vs schema | Mini-Dev SQLite | +5.6 | 83 | 55 | 0.021 | 0.021 |
| Claude Haiku 5.5 | without | KORD bundle vs schema | Mini-Dev MySQL | +6.4 | 80 | 48 | 0.0059 | 0.012 |
| Claude Haiku 5.5 | without | KORD bundle vs schema | Mini-Dev PostgreSQL | +8.6 | 91 | 48 | 0.00033 | 0.0013 |
| Claude Haiku 5.5 | without | KORD bundle vs schema | BIRD dev | +2.7 | 94 | 53 | 0.00091 | 0.0027 |
| Claude Haiku 5.5 | without | BIRD's descriptions vs schema | Mini-Dev SQLite | -0.6 | 42 | 45 | 0.83 | 1 |
| Claude Haiku 5.5 | without | BIRD's descriptions vs schema | Mini-Dev MySQL | -2.4 | 36 | 48 | 0.23 | 0.69 |
| Claude Haiku 5.5 | without | BIRD's descriptions vs schema | Mini-Dev PostgreSQL | +0.4 | 55 | 53 | 0.92 | 1 |
| Claude Haiku 5.5 | without | BIRD's descriptions vs schema | BIRD dev | +1.2 | 67 | 48 | 0.093 | 0.37 |
| Claude Haiku 5.5 | without | KORD bundle vs BIRD's descriptions | Mini-Dev SQLite | +6.2 | 73 | 42 | 0.0049 | 0.0099 |
| Claude Haiku 5.5 | without | KORD bundle vs BIRD's descriptions | Mini-Dev MySQL | +8.8 | 83 | 39 | 8.4e-05 | 0.00034 |
| Claude Haiku 5.5 | without | KORD bundle vs BIRD's descriptions | Mini-Dev PostgreSQL | +8.2 | 86 | 45 | 0.00043 | 0.0013 |
| Claude Haiku 5.5 | without | KORD bundle vs BIRD's descriptions | BIRD dev | +1.4 | 77 | 55 | 0.067 | 0.067 |
| Claude Haiku 5.5 | without | KORD bundle only vs schema | Mini-Dev SQLite | +6.0 | 91 | 61 | 0.018 | 0.03 |
| Claude Haiku 5.5 | without | KORD bundle only vs schema | Mini-Dev MySQL | +6.2 | 78 | 47 | 0.007 | 0.028 |
| Claude Haiku 5.5 | without | KORD bundle only vs schema | Mini-Dev PostgreSQL | +6.2 | 87 | 56 | 0.012 | 0.03 |
| Claude Haiku 5.5 | without | KORD bundle only vs schema | BIRD dev | +2.2 | 94 | 61 | 0.0099 | 0.03 |
| Claude Haiku 5.5 | without | KORD bundle only vs schema + KORD bundle | Mini-Dev SQLite | +0.4 | 36 | 34 | 0.9 | 1 |
| Claude Haiku 5.5 | without | KORD bundle only vs schema + KORD bundle | Mini-Dev MySQL | -0.2 | 33 | 34 | 1 | 1 |
| Claude Haiku 5.5 | without | KORD bundle only vs schema + KORD bundle | Mini-Dev PostgreSQL | -2.4 | 24 | 36 | 0.16 | 0.62 |
| Claude Haiku 5.5 | without | KORD bundle only vs schema + KORD bundle | BIRD dev | -0.5 | 48 | 56 | 0.49 | 1 |
| Claude Sonnet 5.5 | with | KORD bundle vs schema | Mini-Dev SQLite | +4.2 | 41 | 20 | 0.0099 | 0.039 |
| Claude Sonnet 5.5 | with | KORD bundle vs schema | Mini-Dev MySQL | +0.4 | 28 | 26 | 0.89 | 1 |
| Claude Sonnet 5.5 | with | KORD bundle vs schema | Mini-Dev PostgreSQL | +0.0 | 28 | 28 | 1 | 1 |
| Claude Sonnet 5.5 | with | KORD bundle vs schema | BIRD dev | +0.3 | 50 | 45 | 0.68 | 1 |
| Claude Sonnet 5.5 | with | KORD bundle only vs schema | Mini-Dev SQLite | +1.0 | 35 | 30 | 0.62 | 1 |
| Claude Sonnet 5.5 | with | KORD bundle only vs schema | Mini-Dev MySQL | +1.6 | 31 | 23 | 0.34 | 1 |
| Claude Sonnet 5.5 | with | KORD bundle only vs schema | Mini-Dev PostgreSQL | -0.2 | 30 | 31 | 1 | 1 |
| Claude Sonnet 5.5 | with | KORD bundle only vs schema | BIRD dev | -0.4 | 41 | 47 | 0.59 | 1 |
| Claude Sonnet 5.5 | with | KORD bundle only vs schema + KORD bundle | Mini-Dev SQLite | -3.2 | 16 | 32 | 0.029 | 0.12 |
| Claude Sonnet 5.5 | with | KORD bundle only vs schema + KORD bundle | Mini-Dev MySQL | +1.2 | 22 | 16 | 0.42 | 0.84 |
| Claude Sonnet 5.5 | with | KORD bundle only vs schema + KORD bundle | Mini-Dev PostgreSQL | -0.2 | 22 | 23 | 1 | 1 |
| Claude Sonnet 5.5 | with | KORD bundle only vs schema + KORD bundle | BIRD dev | -0.7 | 36 | 47 | 0.27 | 0.82 |
| Claude Sonnet 5.5 | without | KORD bundle vs schema | Mini-Dev SQLite | +0.6 | 34 | 31 | 0.8 | 0.8 |
| Claude Sonnet 5.5 | without | KORD bundle vs schema | Mini-Dev MySQL | +5.2 | 48 | 22 | 0.0025 | 0.01 |
| Claude Sonnet 5.5 | without | KORD bundle vs schema | Mini-Dev PostgreSQL | +3.2 | 42 | 26 | 0.068 | 0.18 |
| Claude Sonnet 5.5 | without | KORD bundle vs schema | BIRD dev | -1.4 | 51 | 73 | 0.059 | 0.18 |
| Claude Sonnet 5.5 | without | KORD bundle only vs schema | Mini-Dev SQLite | -1.0 | 34 | 39 | 0.64 | 1 |
| Claude Sonnet 5.5 | without | KORD bundle only vs schema | Mini-Dev MySQL | +5.0 | 52 | 27 | 0.0066 | 0.026 |
| Claude Sonnet 5.5 | without | KORD bundle only vs schema | Mini-Dev PostgreSQL | +3.4 | 45 | 28 | 0.06 | 0.18 |
| Claude Sonnet 5.5 | without | KORD bundle only vs schema | BIRD dev | -0.3 | 54 | 59 | 0.71 | 1 |
| Claude Sonnet 5.5 | without | KORD bundle only vs schema + KORD bundle | Mini-Dev SQLite | -1.6 | 18 | 26 | 0.29 | 0.87 |
| Claude Sonnet 5.5 | without | KORD bundle only vs schema + KORD bundle | Mini-Dev MySQL | -0.2 | 18 | 19 | 1 | 1 |
| Claude Sonnet 5.5 | without | KORD bundle only vs schema + KORD bundle | Mini-Dev PostgreSQL | +0.2 | 20 | 19 | 1 | 1 |
| Claude Sonnet 5.5 | without | KORD bundle only vs schema + KORD bundle | BIRD dev | +1.1 | 62 | 45 | 0.12 | 0.49 |
| Claude Opus 5.5 | with | KORD bundle vs schema | Mini-Dev SQLite | +0.0 | 15 | 15 | 1 | 1 |
| Claude Opus 5.5 | with | KORD bundle vs schema | Mini-Dev MySQL | -1.0 | 7 | 12 | 0.36 | 0.85 |
| Claude Opus 5.5 | with | KORD bundle vs schema | Mini-Dev PostgreSQL | +2.4 | 24 | 12 | 0.065 | 0.26 |
| Claude Opus 5.5 | with | KORD bundle vs schema | BIRD dev | -0.7 | 30 | 40 | 0.28 | 0.85 |
| Claude Opus 5.5 | without | KORD bundle vs schema | Mini-Dev SQLite | +0.6 | 19 | 16 | 0.74 | 1 |
| Claude Opus 5.5 | without | KORD bundle vs schema | Mini-Dev MySQL | +2.4 | 24 | 12 | 0.065 | 0.26 |
| Claude Opus 5.5 | without | KORD bundle vs schema | Mini-Dev PostgreSQL | +0.4 | 21 | 19 | 0.87 | 1 |
| Claude Opus 5.5 | without | KORD bundle vs schema | BIRD dev | +0.3 | 47 | 42 | 0.67 | 1 |

</details>

<details>
<summary>Inspect mode (exact McNemar test, Holm-corrected over the three dialects)</summary>

| Model | Context | Comparison (first vs second) | Split | Δ EX (points) | Only the first right | Only the second right | p (McNemar) | p (Holm) |
|---|---|---|---|---:|---:|---:|---:|---:|
| Mistral Small 4 | Schema | Inspect mode vs its first query | Mini-Dev SQLite | +5.6 | 33 | 5 | 4.3e-06 | 4.3e-06 |
| Mistral Small 4 | Schema | Inspect mode vs its first query | Mini-Dev MySQL | +7.0 | 36 | 1 | 5.5e-10 | 1.1e-09 |
| Mistral Small 4 | Schema | Inspect mode vs its first query | Mini-Dev PostgreSQL | +12.6 | 64 | 1 | 3.6e-18 | 1.1e-17 |
| Mistral Small 4 | Schema | Inspect mode vs single call | Mini-Dev SQLite | +5.4 | 57 | 30 | 0.005 | 0.005 |
| Mistral Small 4 | Schema | Inspect mode vs single call | Mini-Dev MySQL | +8.0 | 71 | 31 | 9.3e-05 | 0.00019 |
| Mistral Small 4 | Schema | Inspect mode vs single call | Mini-Dev PostgreSQL | +10.6 | 75 | 22 | 6.1e-08 | 1.8e-07 |
| Mistral Small 4 | Schema + KORD bundle | Inspect mode vs its first query | Mini-Dev SQLite | +7.6 | 40 | 2 | 4.1e-10 | 8.2e-10 |
| Mistral Small 4 | Schema + KORD bundle | Inspect mode vs its first query | Mini-Dev MySQL | +6.0 | 32 | 2 | 6.9e-08 | 6.9e-08 |
| Mistral Small 4 | Schema + KORD bundle | Inspect mode vs its first query | Mini-Dev PostgreSQL | +10.0 | 53 | 3 | 8.1e-13 | 2.4e-12 |
| Mistral Small 4 | Schema + KORD bundle | Inspect mode vs single call | Mini-Dev SQLite | +5.8 | 63 | 34 | 0.0042 | 0.0042 |
| Mistral Small 4 | Schema + KORD bundle | Inspect mode vs single call | Mini-Dev MySQL | +7.0 | 69 | 34 | 0.00073 | 0.0015 |
| Mistral Small 4 | Schema + KORD bundle | Inspect mode vs single call | Mini-Dev PostgreSQL | +11.0 | 80 | 25 | 6.9e-08 | 2.1e-07 |
| Mistral Small 4 | – | Inspect mode: KORD bundle vs schema | Mini-Dev SQLite | +9.2 | 85 | 39 | 4.4e-05 | 0.00013 |
| Mistral Small 4 | – | Inspect mode: KORD bundle vs schema | Mini-Dev MySQL | +6.0 | 71 | 41 | 0.0059 | 0.012 |
| Mistral Small 4 | – | Inspect mode: KORD bundle vs schema | Mini-Dev PostgreSQL | +5.2 | 75 | 49 | 0.024 | 0.024 |
| Claude Haiku 5.5 | Schema | Inspect mode vs its first query | Mini-Dev SQLite | +14.6 | 77 | 4 | 1.4e-18 | 4.3e-18 |
| Claude Haiku 5.5 | Schema | Inspect mode vs its first query | Mini-Dev MySQL | +10.6 | 59 | 6 | 5e-12 | 5e-12 |
| Claude Haiku 5.5 | Schema | Inspect mode vs its first query | Mini-Dev PostgreSQL | +12.0 | 65 | 5 | 2.2e-14 | 4.4e-14 |
| Claude Haiku 5.5 | Schema | Inspect mode vs single call | Mini-Dev SQLite | +11.6 | 86 | 28 | 4.8e-08 | 9.7e-08 |
| Claude Haiku 5.5 | Schema | Inspect mode vs single call | Mini-Dev MySQL | +11.0 | 79 | 24 | 5e-08 | 9.7e-08 |
| Claude Haiku 5.5 | Schema | Inspect mode vs single call | Mini-Dev PostgreSQL | +10.8 | 71 | 17 | 5.2e-09 | 1.5e-08 |
| Claude Haiku 5.5 | Schema + KORD bundle | Inspect mode vs its first query | Mini-Dev SQLite | +9.4 | 54 | 7 | 4.3e-10 | 8.6e-10 |
| Claude Haiku 5.5 | Schema + KORD bundle | Inspect mode vs its first query | Mini-Dev MySQL | +9.2 | 55 | 9 | 3.5e-09 | 3.5e-09 |
| Claude Haiku 5.5 | Schema + KORD bundle | Inspect mode vs its first query | Mini-Dev PostgreSQL | +10.2 | 54 | 3 | 4.3e-13 | 1.3e-12 |
| Claude Haiku 5.5 | Schema + KORD bundle | Inspect mode vs single call | Mini-Dev SQLite | +7.6 | 59 | 21 | 2.5e-05 | 3.5e-05 |
| Claude Haiku 5.5 | Schema + KORD bundle | Inspect mode vs single call | Mini-Dev MySQL | +8.4 | 68 | 26 | 1.7e-05 | 3.5e-05 |
| Claude Haiku 5.5 | Schema + KORD bundle | Inspect mode vs single call | Mini-Dev PostgreSQL | +9.2 | 68 | 22 | 1.2e-06 | 3.7e-06 |
| Claude Haiku 5.5 | – | Inspect mode: KORD bundle vs schema | Mini-Dev SQLite | +7.6 | 74 | 36 | 0.00037 | 0.0011 |
| Claude Haiku 5.5 | – | Inspect mode: KORD bundle vs schema | Mini-Dev MySQL | +2.8 | 59 | 45 | 0.2 | 0.2 |
| Claude Haiku 5.5 | – | Inspect mode: KORD bundle vs schema | Mini-Dev PostgreSQL | +4.6 | 67 | 44 | 0.036 | 0.073 |
| Claude Sonnet 5.5 | Schema + KORD bundle | Inspect mode vs its first query | Mini-Dev SQLite | +1.8 | 14 | 5 | 0.064 | 0.13 |
| Claude Sonnet 5.5 | Schema + KORD bundle | Inspect mode vs its first query | Mini-Dev MySQL | +3.0 | 18 | 3 | 0.0015 | 0.0045 |
| Claude Sonnet 5.5 | Schema + KORD bundle | Inspect mode vs its first query | Mini-Dev PostgreSQL | +0.4 | 11 | 9 | 0.82 | 0.82 |
| Claude Sonnet 5.5 | Schema + KORD bundle | Inspect mode vs single call | Mini-Dev SQLite | +0.8 | 17 | 13 | 0.58 | 1 |
| Claude Sonnet 5.5 | Schema + KORD bundle | Inspect mode vs single call | Mini-Dev MySQL | +3.4 | 27 | 10 | 0.0076 | 0.023 |
| Claude Sonnet 5.5 | Schema + KORD bundle | Inspect mode vs single call | Mini-Dev PostgreSQL | +0.8 | 22 | 18 | 0.64 | 1 |
| Claude Opus 5.5 | Schema + KORD bundle | Inspect mode vs its first query | Mini-Dev SQLite | +0.2 | 7 | 6 | 1 | 1 |
| Claude Opus 5.5 | Schema + KORD bundle | Inspect mode vs its first query | Mini-Dev MySQL | +0.4 | 7 | 5 | 0.77 | 1 |
| Claude Opus 5.5 | Schema + KORD bundle | Inspect mode vs its first query | Mini-Dev PostgreSQL | +0.8 | 7 | 3 | 0.34 | 1 |
| Claude Opus 5.5 | Schema + KORD bundle | Inspect mode vs single call | Mini-Dev SQLite | +1.6 | 15 | 7 | 0.13 | 0.4 |
| Claude Opus 5.5 | Schema + KORD bundle | Inspect mode vs single call | Mini-Dev MySQL | +1.4 | 14 | 7 | 0.19 | 0.4 |
| Claude Opus 5.5 | Schema + KORD bundle | Inspect mode vs single call | Mini-Dev PostgreSQL | -0.2 | 10 | 11 | 1 | 1 |

</details>

## Further analyses

The commands below need the Mini-Dev SQLite databases, which `BIRD_TRAIN=0 ./init.sh` places under `external/data/bird-mini-dev/sqlite/` ([docs/TUTORIAL-BUILD.md](docs/TUTORIAL-BUILD.md)). None of them calls a model.

**Join discovery.** Discovery runs on the 11 Mini-Dev SQLite databases with every declared foreign key hidden and is compared with the 104 declared keys. It recovers 102 of them from 113 proposals.

```bash
.venv/bin/python -m evaluation.fk_recovery external/data/bird-mini-dev/sqlite --out work/fk-recovery.json
```

**R2RML mappings.** SPARQL queries over each bundle's graph and conceptual model write an R2RML mapping without a database connection. `--check` executes the mappings on the SQLite snapshots. For the 11 Mini-Dev SQLite bundles they cover 73 tables, 782 of 800 columns and 103 of 109 relationships and produce 5,644,409 links, none dangling.

```bash
.venv/bin/python -m evaluation.r2rml_export bundles/bird-mini-dev-sqlite --out work/r2rml --check external/data/bird-mini-dev/sqlite
```

The written mappings also run in Morph-KGC 2.10 (`pip install "morph-kgc[sqlite]==2.10.0"`, Python 3.13), which produces the same subjects and links. Its attribute triples are fewer because its default `na_values` drops the strings `""` and `"nan"`. One configuration per bundle:

```ini
[CONFIGURATION]
output_file: work/formula-1.nt

[DataSource]
mappings: work/r2rml/formula-1.r2rml.ttl
db_url: sqlite:///external/data/bird-mini-dev/sqlite/formula_1/formula_1.sqlite
```

```bash
python -m morph_kgc formula-1.ini
```

**Accuracy by difficulty.** Single-call accuracy on corrected dev by BIRD's difficulty label, with exact McNemar tests Holm-adjusted over the three levels. It reads the evaluation archive of the release.

```bash
KORD_WORK_DIR="$PWD/kord-evaluation-answers-2026-11-29" .venv/bin/python -m evaluation.difficulty_breakdown --latex
```

**Statement audit.** A model and two reviewers judged 120 sampled statements. Sample, verdicts, returned sheets and agreement are in [results/statement-audit/](results/statement-audit/).

## Layout

| Path | Content |
|---|---|
| `pipeline/` | bundle builder |
| `evaluation/` | single-call runs, scoring, results tables and figures, SPARQL competency questions |
| `inspect_mode/` | inspect mode and its frozen protocol |
| `prompts/` | prompts of the builder |
| `bundles/` | bundles and the vocabulary (`bundles/profiles/kord/`) |
| `freeze/` | frozen methods |
| `docs/` | tutorials, method and figures |
| `results/` | predictions and report for BIRD's Mini-Dev leaderboard, statement audit ([results/statement-audit/](results/statement-audit/)), Haiku repeats ([results/haiku-repeats/](results/haiku-repeats/)), provenance checks ([results/provenance-checks/](results/provenance-checks/)) |
| `publish/w3id/` | redirect rules for `https://w3id.org/kord/` |
| `scripts/` | rebuild, dialect servers, packing, checks and figures |
| `external/`, `work/` | downloaded data and run outputs, not versioned |

## License

Code and prompts: [Apache 2.0](LICENSE). Documentation and vocabulary: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Bundles and recorded model answers: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), derived from BIRD ([bundles/LICENSE.md](bundles/LICENSE.md)). Cite with [CITATION.cff](CITATION.cff).

## Personal note

KORD is open source. Issues, corrections and new bundles are welcome. Thank you to everyone who listened, asked questions and talked the idea through with us, at Karlsruhe Institute of Technology, at King's College London and beyond. Many of those conversations shaped this work more than they may know.
