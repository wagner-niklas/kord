# Tutorial: build and evaluate bundles

This tutorial takes you from setting up the builder to creating a bundle for your own database. It also explains how to evaluate changes and reproduce a published build from recorded model responses. To explore existing bundles first, start with [TUTORIAL-USE.md](TUTORIAL-USE.md). [METHOD.md](METHOD.md) describes the construction stages in detail.

1. [Set up](#1-set-up)
2. [Build BIRD bundles](#2-build-bird-bundles)
3. [Build a bundle for your own database](#3-build-a-bundle-for-your-own-database)
4. [Advance the method](#4-advance-the-method)
5. [Rebuild and publish all splits](#5-rebuild-and-publish-all-splits)
6. [Reproduce without a model](#6-reproduce-without-a-model)
7. [Evaluate](#7-evaluate)
8. [Run the tests](#8-run-the-tests)

## 1. Set up

For the full BIRD setup, you will need `git`, `curl`, `unzip`, Python 3 (tested with 3.15), `shasum` or `sha256sum`, and Docker running. Allow about 45 GB of disk space, or 6 GB if you skip BIRD train. Live construction uses an OpenAI-compatible endpoint, and evaluation uses Anthropic's API or another OpenAI-compatible endpoint.

```bash
git clone https://github.com/wagner-niklas/kord.git && cd kord
```

Create a Python environment and install the pinned dependencies:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

```bash
cp .env.example .env.local
```

Add the endpoint, key and model for the builder (`OPENAI_*_BUNDLE`) and evaluation (`OPENAI_*_EVAL`) to `.env.local`. This file holds your credentials and is excluded from Git. If you are building for your own SQLite database, continue with [section 3](#3-build-a-bundle-for-your-own-database). The download and Docker steps below prepare the BIRD examples.

```bash
./init.sh
```

```bash
scripts/dialect_servers.sh
```

`init.sh` downloads BIRD dev, train and Mini-Dev into `external/`, checks every file against a SHA-256 pin and registers the paths (`BIRD_TRAIN=0` skips train). For the MySQL and PostgreSQL splits, `dialect_servers.sh` starts MySQL 8.4 and PostgreSQL 14 in Docker and loads BIRD's Mini-Dev dumps and our copies of the train databases. It creates a read-only user for each database.

## 2. Build BIRD bundles

Try the builder with canned responses to check the setup:

```bash
./build.sh --benchmark bird-train-subset --db cs_semester --llm fake --run-id check-fake
```

Build a train database with your configured model:

```bash
./build.sh --benchmark bird-train-subset --db cookbook --llm live --run-id cookbook-1
```

To build the Mini-Dev split with the published method, use the supplied freeze manifest and its builder configuration from `.env.example`. For a changed method, create your own freeze as described in [section 4](#4-advance-the-method).

```bash
./build.sh --benchmark bird-mini-dev-sqlite --llm live --freeze-manifest freeze/bird-train-subset-2026-11-23b.json --run-id minidev-1
```

A **freeze** (`freeze/*.json`) identifies the construction method through checksums of its model settings, prompts, code, vocabulary and limits. Builds on evaluation data require a matching freeze. `--llm` takes `live`, `fake` (canned answers, to test the flow), `dry-run` (the default: records the requests and estimates tokens, calls nothing), `replay` (the recorded answers of the published build) and `off`.

A run's report is `work/<run-id>/report.md`. Repeating a command with the same run ID reuses checkpoints and cached model answers.

## 3. Build a bundle for your own database

The builder reads SQLite databases laid out as BIRD lays them out: one folder per database, holding the database file under the folder's name and, optionally, the documentation as one CSV per table.

```
my-databases/
  shop/
    shop.sqlite
    database_description/
      customer.csv
      orders.csv
```

Each CSV has one row per database column, using BIRD's fields `original_column_name`, `column_name` (the expanded name), `column_description`, `data_format` and `value_description`. Fill in the information you have. The builder can also work from schema and data alone, labelling the meanings it proposes as hypotheses.

The splits the builder knows are listed in `BENCHMARKS` in [pipeline/config.py](../pipeline/config.py), each with the `.env.local` key that holds its folder. Add one for your databases, outside evaluation, so that no freeze is required:

```python
    "my-databases": {"env": "SSQ_MY_DB_DIR", "evaluation": False},
```

and point the key at the folder in `.env.local`:

```bash
echo 'SSQ_MY_DB_DIR=/path/to/my-databases' >> .env.local
```

Then build with canned answers first, to check the layout, and with the model second:

```bash
SKIP_INIT=1 ./build.sh --benchmark my-databases --db shop --llm fake --run-id shop-fake
```

```bash
SKIP_INIT=1 ./build.sh --benchmark my-databases --db shop --llm live --run-id shop-1
```

A successful build ends with status `frozen`. Live builds write to `bundles/my-databases/shop/`, while fake and dry-run output goes to `work/<run-id>/bundles/`. You can choose another destination with `--publish-root <directory>`. When adapting the builder for your own data, keep these two settings in mind:

- Changes to `pipeline/config.py` produce a new method fingerprint, keeping your build distinguishable from the published BIRD bundles.
- Set the license for your data before publishing. The default in `pipeline/render.py` is CC BY-SA 4.0 for the BIRD-derived bundles.

For MySQL and PostgreSQL, the builder reads data from the server and uses a SQLite copy for structure and documentation. See `scripts/dialect_servers.sh` and `scripts/sqlite_to_server.py` for the BIRD setup.

## 4. Advance the method

The method is everything the method fingerprint covers: the code in `pipeline/`, the prompts in `prompts/`, the vocabulary profile, the model and endpoint, generation settings, policies, limits and budgets ([METHOD §11](METHOD.md#11-method-freeze-and-the-evaluation-boundary)). Use the following workflow to develop on train data and evaluate each frozen method:

The names containing `<change>` and `<tag>` below are placeholders for your experiment and publication identifiers. Replace them before running the commands.

1. **Develop on BIRD train.** Change code or prompts, rebuild the 9 train databases and read the reports. You can view the build states with `.venv/bin/python -m pipeline diagram` and read about their checks in [METHOD §2](METHOD.md#2-build-states). Train builds allow development before creating a freeze.

   `--publish-root` keeps the rebuilt bundles apart from the published ones in `bundles/`:

   ```bash
   ./build.sh --benchmark bird-train-subset --llm live --run-id train-<change> --publish-root "$PWD/work/train-<change>-bundles"
   ```

2. **Compare with the published bundles.** `scripts/graph_diff.py` lists the triples the rebuild removes and adds, per predicate:

   ```bash
   .venv/bin/python scripts/graph_diff.py bundles/bird-train-subset work/train-<change>-bundles/bird-train-subset
   ```

   Run the tests after each change, using the command in [section 8](#8-run-the-tests).

3. **Freeze.** Once all train databases reach `frozen`, create a manifest from that run using the same `--llm` mode. The command checks that the run used the current method and completed the BIRD train subset:

   ```bash
   .venv/bin/python -m pipeline freeze --benchmark bird-train-subset --llm live --run-id train-<change> --name bird-train-subset-<tag>
   ```

4. **Rebuild every split with the freeze and evaluate once** (steps 5 and 7). The server dialects use the SQLite train freeze, since the dialect is data, not method.

5. **Record the decision.** Each change to the bundle contract or pipeline gets a decision record with its reasons and measured effect.

## 5. Rebuild and publish all splits

This command rebuilds all 7 splits, runs the tests and updates `bundles/` in one switch. With cached answers, a rebuild takes about two hours. You can resume an interrupted run with the same command:

```bash
TAG=$(date +%Y-%m-%d) scripts/rebuild_all.sh
```

The script first builds and freezes the train subset, then builds the evaluation splits with that method and runs the tests. It replaces `bundles/` with the complete publication and moves the previous version to `work/bundles-before-<tag>/`. To try the workflow with canned responses, use `LLM=fake`, which writes to `work/rebuild-<tag>/published/`.

## 6. Reproduce without a model

`scripts/package_answers.py` packs the recorded model answers of a publication into `kord-model-answers-<tag>.tar.gz`, which comes with the release as an asset, not in the repository. With it, every bundle is rebuilt without a model and compared byte for byte (`bundleSha256`, every file but `log.md`):

```bash
mkdir -p replay-work && tar -xzf kord-model-answers-2026-11-23b.tar.gz -C replay-work
```

```bash
LLM=replay TAG=2026-11-23b KORD_WORK_DIR="$PWD/replay-work" scripts/rebuild_all.sh
```

Replay verifies that the same inputs, recorded answers and code produce the published bundles. You can examine the interpretations themselves through their source passages and recorded checks, as described in [METHOD §5](METHOD.md#5-decision).

The evaluation records come with the release as a second asset, `kord-evaluation-answers-2026-11-29.tar.gz`: the answers, manifests and scores of every single-call and inspect-mode run in the README, with a SHA-256 manifest. To regenerate the tables, place it at the repository root and replace `<date>` below with the date in the archive filename:

```bash
tar -xzf kord-evaluation-answers-2026-11-29.tar.gz
KORD_WORK_DIR="$PWD/kord-evaluation-answers-2026-11-29" .venv/bin/python -m evaluation.results_table
```

The second command reads the saved evaluation records, so you can regenerate the tables without the original databases or a model key. To execute the saved predictions against the original data, see the scoring commands in §7.

## 7. Evaluate

The single-call runner generates SQL using BIRD's prompt under the selected context condition: schema, schema with raw descriptions, bundle alone, or schema with the bundle (`--condition schema`, `descriptions`, `bundle-only` or `bundle`). Mistral uses the formatting-repeat rule described in the [README](../README.md#results). We score the resulting query against the reference SQL using BIRD's execution-accuracy procedure.

### BIRD Mini-Dev

For Mini-Dev, BIRD publishes this prompt for every question and dialect (`baseline_inference/`, pinned by `init.sh`). A run answers one split under one condition, and a second command scores it:

```bash
.venv/bin/python -m evaluation.fixed_prompt run --benchmark bird-mini-dev-sqlite --condition bundle --run-id fixed-bundle-haiku-5.5
```

```bash
.venv/bin/python -m evaluation.fixed_prompt score --run-id fixed-bundle-haiku-5.5
```

Use `--condition schema` for BIRD's original prompt, or select another dialect with `--benchmark bird-mini-dev-mysql` or `bird-mini-dev-postgresql`. These dialects are scored on the servers prepared by `scripts/dialect_servers.sh`. The runner uses `OPENAI_MODEL_EVAL` and sends documentation as a cached prefix when using Anthropic. You can resume an interrupted run with the same command. To generate the results tables, run `.venv/bin/python -m evaluation.results_table` with runs named `fixed-<condition>[-<dialect>]-<model>` or, for dev, `dev-<condition>-<model>`.

To evaluate without question hints, add `--hints without` to either runner. This omits BIRD's per-question evidence while keeping the question and database context. The results generator reads these runs under `nohints-minidev-<dialect>-<condition>-<model>` and `nohints-dev-<condition>-<model>`:

```bash
.venv/bin/python -m evaluation.fixed_prompt run --benchmark bird-mini-dev-mysql --condition bundle --hints without --run-id nohints-minidev-mysql-bundle-haiku-5.5
```

### BIRD dev

For BIRD dev (corrected annotations of 2025-11-06), BIRD publishes no ready prompts. Since dev uses the same 11 databases as Mini-Dev, `evaluation/fixed_prompt_dev.py` assembles them from BIRD's own Mini-Dev parts: the template, the schema texts and the question block of evidence followed by the question. Use `check` to verify that the assembly reproduces all 500 Mini-Dev SQLite prompts byte for byte, then use `run` to answer the dev questions:

```bash
.venv/bin/python -m evaluation.fixed_prompt_dev check
```

```bash
.venv/bin/python -m evaluation.fixed_prompt_dev run --condition bundle --run-id dev-bundle-haiku-5.5
```

```bash
.venv/bin/python -m evaluation.fixed_prompt_dev score --run-id dev-bundle-haiku-5.5
```

### Inspect mode

Inspect mode (`inspect_mode/analyst.py`) starts with the same prompt as the single-call runner, then shows the model its query's result or error. The model can submit a query by repeating it or write a correction, with up to three candidate queries per question. Both runners use `OPENAI_MODEL_EVAL`:

```bash
.venv/bin/python -m inspect_mode.analyst run --source bird-mini-dev-sqlite --condition bundle --run-id minidev-sqlite-haiku-bird-bundle
```

```bash
.venv/bin/python -m inspect_mode.analyst score --run-id minidev-sqlite-haiku-bird-bundle
```

`--source train` runs on the BIRD train databases for development, `--condition schema` leaves BIRD's prompt unchanged, and the run IDs `minidev-<dialect>-<haiku|sonnet|opus>-bird-<condition>` are the ones `.venv/bin/python -m evaluation.results_table` reads. The frozen protocol is in `inspect_mode/freeze/`.

### The resource itself

You can also explore the resource directly. `evaluation/sparql_demo.py` runs competency queries over the bundle graphs, as shown in [TUTORIAL-USE.md](TUTORIAL-USE.md#4-query-its-graph). To inspect the requests and tokens used during construction, run `evaluation/build_cost.py`.

## 8. Run the tests

```bash
.venv/bin/python -m unittest discover -s . -p 'test_*.py'
```

The core tests run without a model or benchmark data. Inspect-mode integration tests use the BIRD files downloaded by `init.sh` and are skipped when those files are unavailable.
