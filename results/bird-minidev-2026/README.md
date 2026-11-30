# KORD bundle + inspect mode + Claude Opus 5.5 on BIRD Mini-Dev 2026

| | SQLite | MySQL | PostgreSQL | Overall |
|---|---:|---:|---:|---:|
| Execution accuracy (EX) | 93.00 | 87.00 | 88.80 | **89.60** |

Dataset: `birdsql/bird_mini_dev` at commit `5b256b5`, 500 questions per dialect, with BIRD's evidence.

## Method

- **Prompt.** BIRD's fixed baseline prompt (`baseline_inference/mini_dev_<dialect>.jsonl`), with a documentation section inserted after the schema: the KORD bundle of the database, a Markdown wiki of column meanings, value codes, relationships and documented rules. Everything else in the prompt is unchanged.
- **Bundle.** Built automatically for each database from its schema, its data and the description files that come with it, with DeepSeek V4 Flash. The builder sees no benchmark questions, no evidence and no reference SQL. The bundles and their construction are in the KORD repository (publication `2026-11-23b`).
- **Inspect mode** (`inspect_mode/analyst.py`). The model's SQL is run read-only and it receives the result (columns, row count and up to 20 rows, or the error) with BIRD's instructions repeated. It repeats the query to submit it or writes a correction, at most three queries per question. Reference SQL is never shown to the model. The protocol was frozen on BIRD train before any Mini-Dev run.
- **Model.** `claude-opus-5-5`, Anthropic's API default sampling, one run per dialect. One model, no voting between models, no fine-tuning, no training examples.

## Scoring

`predict_mini_dev_<dialect>.json` holds the 500 submitted queries in BIRD's prediction format (`SQL\t----- bird -----\tdb_id`). Scoring them with BIRD's `evaluation_ex.py` comparison (the predicted query, then the gold query, correct when the sets of rows are equal, a 30-second limit; SQLite through BIRD's `execute_sql` and `calculate_ex` with a read-only connection and a progress-handler limit in place of `func_timeout`, MySQL and PostgreSQL through the same steps with PyMySQL and psycopg 3 and a limit per statement, not through `run_evaluation.sh`) gives 465, 435 and 444 correct of 500, one query at a time. The same outcome as our scorer for every question.

## Reproduction

The code is in [github.com/wagner-niklas/kord](https://github.com/wagner-niklas/kord): `inspect_mode/` for the loop, `evaluation/` for the single-call runs and scoring. The run records (every call, query and result) are in the evaluation archive of the release.

## Limits

This is one run per dialect at the API's default sampling. On questions whose prompts are identical, Claude Opus 5.5's outcomes differ between two single-call runs in about 2 % of cases. The documentation section makes the prompts longer (about 58,000 tokens for the first call).
