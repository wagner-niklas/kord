# KORD construction method

This guide explains how KORD turns a relational database and its documentation into a bundle.
It follows the construction stages and describes the decisions and checks made along the way.
Use it alongside the code in `pipeline/`, the prompts in `prompts/` and the publication profile
in `bundles/profiles/kord/`. Code comments refer to its sections as `docs/METHOD.md §n`.
For the vocabulary definitions, see [vocab.md](../bundles/profiles/kord/vocab.md).
License of this document: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Three principles run through every step:

- **Model proposals are checked before publication.** Deterministic steps check proposals
  against the passages, schema and data and determine how they are published. When a check
  is unavailable, the record preserves that outcome for the reader.
- **Statements keep their origins.** The wiki and graph distinguish schema declarations,
  documented descriptions, measurements and model interpretations, so readers can follow
  the evidence and see which questions remain open.
- **Construction is independent of benchmark questions.** The builder uses database structure,
  stored values and documentation. `pipeline/access.py` enforces these input boundaries and
  blocks access to questions, hints and reference SQL.

## 0. The bundle

A bundle describes one database snapshot within a benchmark split. It brings together the
information a reader needs to interpret the tables and write SQL: what rows and columns
represent, how values are stored, and how tables relate. Definitions and documented
calculations connect these structures to domain concepts. Each interpretation can be
examined through its source or measurements, together with the checks and open questions
recorded during construction.

```text
bundles/<split>/<database>/        e.g. bundles/bird-train-subset/car-retails/
  index.md          entry page: tables with row meaning, relationships, concepts, rules, policies
  log.md            build run, model, counts
  context.jsonld    JSON-LD context (copy of the profile's)
  dataset.jsonld    dataset identity, page membership (hasPart), snapshot, environment, profile hashes
  tables/           one page per table
  mappings/         one page per relationship between two tables
  values/           code lists of single columns
  concepts/         concepts and the columns that carry them in other tables
  rules/            documented calculations, categories and thresholds
  references/       declared schema, snapshot, cited description passages
  policies/         thresholds that relationship measurements are checked against
  graph/            context.ttl, context.trig, conceptual-model.ttl, shapes.ttl, profile.shapes.ttl
```

Folders appear when the database supplies content for them. The entry page, `index.md`,
presents the metadata from `dataset.jsonld`, while `log.md` records the build. These two
pages use plain Markdown. The shared profile lives in `bundles/profiles/kord/` and contains
the vocabulary, context and shapes, with SHA-256 references in `dataset.jsonld`. A bundle
identifies its source snapshot and origin while leaving database files and credentials
in their separate working locations.

| Identity | Example |
|---|---|
| Dataset | `./`, base `https://w3id.org/kord/bundle/bird-train-subset/car-retails/` |
| Table, column | `tables/customers`, `tables/customers#col-country` |
| Page | `tables/customers.md`, the document about the table (`page`) |
| Claim | `tables/customers#col-country-description` |
| Passage | `references/database-description#customers-country` |
| Snapshot | `references/database-snapshot`, with the SHA-256 of the database |

Logical identifiers, file paths and versions have separate roles, with relative IRIs
resolved against the bundle base. Persistent identifiers use `https://w3id.org/kord/`,
whose redirect configuration is in `publish/w3id/`.

**Page contract.** Every page except `index.md` and `log.md` is a Markdown file with a YAML-LD
header and a body. The header carries `type`, `title` and `description`, and every other key
is defined in the JSON-LD context. Together, the headers supply the bundle's RDF graph. The body
states the same facts for a reader, in the order needed to write SQL, starting with what the
subject is (for a table: what a row represents). Each statement carries its status:
lifecycle, evidence basis and how it was obtained. Each page explains the extraction methods
it uses, and individual statements carry any additional data or Critic notes. Detailed prompt
traces and check logs are available under `work/<run-id>/`. Section 9 describes how the
validator checks agreement between the headers and page text.

| Folder | Header (graph) | Body (for SQL) |
|---|---|---|
| `tables/` | columns with type, keys, profile (NULLs, distinct, min/max, frequent values), descriptions as claims | row meaning; column table with type, key, NULLs, distinct, range, frequent values and meaning; storage formats, relationships, open questions, code lists and rules |
| `mappings/` | column pair, cardinality, measurement profile, policy results, judgement | origin (declared, documented, from the data), what the measurement shows, policy results |
| `values/` | code list (`skos:ConceptScheme`) with entries (`skos:Concept`), completeness | code, meaning, status and quote; stored values without documentation |
| `concepts/` | `skos:Concept` (its title and description are `skos:prefLabel` and `skos:definition`) with implementing table and column roles: one per class table (one for the class of parallel tables), and one per property several tables store | definition, instances, columns of other tables with role and relationship, rules computed per instance, and the relationships, code lists and open questions of its table |
| `rules/` | operator, operands, bounds, conditions, grain, execution state and SQL | documented formula, operands, grain, bounds, open prerequisites, quote, SQL and its check |
| `references/` | passages with locator and SHA-256, schema DDL, snapshot | the cited passages and the declared schema verbatim |
| `policies/` | thresholds of a lookup policy | what the thresholds mean |

**Exploring the graph.** Queries can retrieve column meanings, value codes and calculations,
follow a concept across tables, or inspect how completely the keys in a relationship match.
The same graph links these descriptions to their source passages and measurements. It
contains explicit statements that can be queried directly. An RDFS reasoner can also use
the vocabulary alignments (`rdfs:subPropertyOf`, `rdfs:subClassOf`) to derive standard triples.
The following query runs on each bundle's `graph/context.ttl`. For
`bird-train-subset/car-retails`, it returns 8 relationships with their column pairs, orphan
counts and lifecycle:

```sparql
PREFIX kord: <https://w3id.org/kord/vocab/>
PREFIX csvw: <http://www.w3.org/ns/csvw#>
PREFIX dcterms: <http://purl.org/dc/terms/>
SELECT ?from ?left ?to ?right ?orphans ?lifecycle WHERE {
  ?rel a kord:Relationship ; kord:sourceTable/dcterms:title ?from ;
       kord:referencedTable/dcterms:title ?to ; kord:lifecycle ?lifecycle ;
       kord:columnPairs ?pair ; kord:profile/kord:orphanRowCount ?orphans .
  ?pair kord:leftColumn/csvw:name ?left ; kord:rightColumn/csvw:name ?right .
} ORDER BY ?from ?to
```

The header is a YAML-LD document in the JSON-compatible YAML 1.2 subset and an Open Knowledge
Format v0.3 concept; it states each fact once.

## 1. Inputs and boundaries

A build reads exactly two things per database: the database, opened read-only, and the
description files that come with it (BIRD: `database_description/*.csv`). It searches no
other source and needs no manual approval.

| Input | How it is read |
|---|---|
| SQLite file | `mode=ro`, `PRAGMA query_only`; its SHA-256 identifies the snapshot |
| MySQL or PostgreSQL namespace | a user that may read only this database's tables (`kord_r_<database>`); the snapshot is a content hash over engine, version, schema and a row count and checksum per table |
| Description files | an allowlist per database; each row becomes a passage with locator and SHA-256 |

`pipeline/access.py` restricts construction inputs to the database-specific allowlist.
Benchmark questions, hints, gold SQL, `*_tables.json`, other databases' bundles, evaluation
results and API keys are outside that input context. The builder sends sample rows and
frequent values to the configured model provider, marking values shortened to the context
limit. For your own databases, the run configuration must permit this use of their data.

**Benchmark data.** `init.sh` prepares the input data, using SHA-256 pins for each archive,
annotation file and Mini-Dev database. Construction and model calls take place in the
subsequent build steps.

- **BIRD dev** comes from the dev archive, with the corrected annotations of 2025-11-06
  (`birdsql/bird_sql_dev_20251106`): 1,534 cases with the same IDs and databases as before;
  182 questions, 378 evidence texts and 451 gold SQL queries changed. Every dev evaluation
  uses this version, so its results are not comparable with numbers on the old version.
  With BIRD's 30-second limit, 3 of the 1,534 gold queries time out on our machine
  (measured 16 November 2026).
- **BIRD Mini-Dev 2026** (`birdsql/bird_mini_dev`) has its own databases, distributed by BIRD
  as Docker images, one per database and dialect. `init.sh` pins the eleven SQLite images by
  digest and copies only the database file. 6 of the 11 files are byte-identical with dev; 5
  differ (measured 11 November 2026):

  | Database | Difference from dev |
  |---|---|
  | `california_schools` | 211 values changed in `satscores.cds`, the join key to `schools.CDSCode` |
  | `european_football_2` | `Player.height` stored as INTEGER instead of REAL |
  | `formula_1` | fewer rows in `races`, `results`, `qualifying`, `pitStops`, `lapTimes` (954 instead of 976 races) |
  | `thrombosis_prediction` | `Examination` has 106 instead of 806 rows |
  | `toxicology` | about 26% fewer rows in `atom`, `bond`, `connected`; a new empty table `element` |

  All 500 Mini-Dev gold queries return rows on these snapshots, and three return none on the
  dev files, so a Mini-Dev evaluation never uses the dev databases. Mini-Dev and dev get
  separate bundles; equal database names never justify a join across databases.
- **BIRD's fixed-prompt inputs** for Mini-Dev (`baseline_inference/` of the same Hugging Face
  commit: one ready prompt per question and dialect, BIRD's template and schema texts) are
  pinned too. Only the evaluation reads them (`evaluation/fixed_prompt.py`), never the builder.
- **Mini-Dev descriptions** are not in the images. `init.sh` reads them from BIRD's pinned
  package `minidev_0703.zip` (only `database_description/*.csv`) and records their origin in
  `database_description/PROVENANCE.json` (package URL and SHA-256, path, a SHA-256 per CSV,
  the snapshot). The builder checks this manifest against the files it reads and the snapshot,
  and stops the database otherwise. 71 of the 75 CSVs agree with dev in content.
- **BIRD train** is used only for the development subset of 9 databases. Its pin is the digest
  measured at the first download, since BIRD publishes none; it shows repeatability, not
  origin.
- **MySQL and PostgreSQL**: Mini-Dev's come from the dumps in the same package; the train
  copies are ours, made by `scripts/sqlite_to_server.py`. `scripts/dialect_servers.sh` loads
  both (§10).

## 2. Build states

A build is a fixed sequence of states per database. Each state stores a fingerprint of
its inputs and its output under `work/<run>/<database>/states/`. A later state depends on
the chained hash of its predecessor's fingerprint and output, so a changed result
invalidates everything after it, and an unchanged run resumes where it stopped.
`.venv/bin/python -m pipeline diagram` draws the graph from the state table in `pipeline/build.py`.

| State | Kind | Result | Gate |
|---|---|---|---|
| `Snapshot`, `Structure` | deterministic | snapshot hash; tables, columns, types, declared keys and foreign keys | unreadable database → database failed |
| `Profile` | deterministic | per column: rows, NULLs, distinct values, min and max, frequent values, stored formats, value forms (§7) | a time limit makes a measurement `inconclusive`, never a finding |
| `Sources` | deterministic | description files as passages; per column the documented description, expanded name and value description | a file outside the allowlist stops the build |
| `Describe` | model, then checks | row meaning and table description; column descriptions only where the documented one is empty or repeats the name, written from the column's expanded name or value description where the passage has one | references to unknown assets or schema violations are rejected; a quote counts only if it is verbatim in the expanded name or value description; a remark that the meaning is not documented is no description (the column stays an open point) |
| `Dictionaries` | model, then checks | codes with meanings, missing-value meanings, units, formats and scales from value descriptions | see §3 |
| `JoinCandidates`, `JoinMeasure` | deterministic | declared and proposed relationships, their measurement and lookup assessments (§6) | an unmeasured proposal is dropped |
| `JoinJudge` | model, then checks | meaning of each undeclared candidate: `plausible`, `implausible` or `unsure` | an `implausible` candidate is not published |
| `Concepts` | model, then checks | concepts across tables with definitions and column bindings (identifier, label, reference, measurement, time) | see §3; a label written as a table name or a definition of a table row is sent back once |
| `ConceptualModel` | model, then checks | the structure decisions of the conceptual model: link table as relationship or entity, one-to-one table as subclass or facet, parallel tables as one class or not; the entity concept of every table without one, and of the class of parallel tables | only candidates the keys allow; a relationship between the two referenced tables; every candidate decided; every class table named, in words, with a definition of the thing and not of a row (§8a) |
| `Gaps` | model, then checks | open questions about consequential unclear points, with the documentation of each column | a question about a column that is not an open point is rejected; a column with a description, value description or an expanded name that adds a word is no undescribed column |
| `Formulas` | model, then checks | documented formulas and thresholds as structured rules, a formula with numbers as a `row-expression` | quote not verbatim, unknown operand, or a number not in the passage → rejected |
| `Measures` | model, then data check | per numeric non-key column: measure, dimension or other; the aggregation of a measure; for a measure without a documented unit, the unit its name and values show | aggregation checked on the whole table (§7); an undocumented unit is published only as a hypothesis with the measured range |
| `Critic` | model, then checks | a verdict per reviewable record (§8) | can only downgrade or flag |
| `Decide` | deterministic | the publication decision per record (§5), consistency checks of rules, and the execution of every rule with its final structure (§7); one rule where two passages document the same computation; no rule for a code conversion that a code list states | a rule that does not run stays documented, with the reason |
| `Render` | deterministic | Markdown pages with YAML-LD headers, `dataset.jsonld`, `index.md`, graph files | – |
| `Validate` | deterministic | the acceptance checks of §9 | a blocking finding prevents the freeze |
| `Repair` | deterministic | the findings on a model record go back to the state that produced it, which runs again with this feedback, as do all later states | at most the configured number of attempts |
| `Freeze` | deterministic | bundle SHA-256 over every file but `log.md`, the run report entry | – |

The only loops are repairs, because the sources are fixed and `Sources` searches no new
ones. A database fails only on a deterministic error (an unreadable database, a renderer
error) or when repairs are used up with a blocking finding left.

## 3. Where a model works, and why

| Task | Why a model | Deterministic safeguard |
|---|---|---|
| Missing table and column descriptions | BIRD gives no table descriptions and not a useful one for every column | only existing assets; a `hypothesized` candidate unless a verbatim quote from the column's expanded name or value description makes it a `documented` candidate; documented text is never overwritten |
| Codes, units and formats from free text | value descriptions are prose ("0: no; 1: yes", units inside sentences) | verbatim quote in the passage; each code counted in the data; each claimed format counted against every value |
| Meaning of undeclared joins | value overlap alone yields many false matches (small integers against every id column) | data proposals only after a passed lookup policy; the judgement never changes a measurement |
| Concepts across tables | the same meaning under different names is not found by comparing names | without a passage only `hypothesized`; a shared concept never licenses a join |
| Structure of the conceptual model | whether a link table is a relationship or an entity, or a one-to-one table a subclass or a facet, depends on what the rows mean | candidates only from keys; answers checked against them; published as candidates with a reason |
| Open premises | consequential gaps (unit, code meaning, time reference) must be named | a gap is a finding, not a statement about the world |
| Units the documentation omits | `Player.height` between 157 and 208 is evidently in centimetres, but no passage says so | a `hypothesized` candidate with the measured range; the open question about the undocumented unit stays |
| Documented formulas and thresholds | they are written as prose in descriptions | structured with explicit operands, bounds and open conditions, then executed deterministically on the data (§7) |
| Review | contradictions are not found by a schema check | can only downgrade or flag |

Deterministic stages handle setup and data preparation, profiling, relationship discovery
and measurement, policy assessment and quotation checks. They also apply the publication
rules, render the pages and RDF, and validate the resulting bundle.

The checks of `Dictionaries`, in the order they apply to a documented code:

1. The quote must be verbatim in the passage and contain the code. If it is not, but the
   passage itself lists the value in quotation marks ("Artifact"), that literal is the
   quote and the entry is a value without a model-given meaning.
2. The code is counted among the stored values. If the documentation writes it in another
   case than the data (`action` for `Action`), the stored form is published with a note.
   If it occurs only as an item of comma-separated lists (`legendary,etched`), it counts as
   stored, with a note.
3. A documented value that is not stored stays a candidate with the note that it does not
   occur; if another column of the table stores it, the note names that column (toxicology
   documents `+` and `-` under `molecule_id`; they are stored in `label`).
4. A non-numeric "code" of a numeric column (`13-18` for `users.Age`) is rejected: a class of
   values is a rule, not a code.

`Concepts`: a published relationship between two tables of a request that no concept takes
as a reference goes back as a repair finding, since it would otherwise get neither a
meaning nor names. Columns of the same name in two tables that a relationship connects (apart
from keys and join columns; card_games `cards.name` and `foreign_data.name`) are given to the
model as candidate shared properties, and each must be decided: a concept that names what both
record, or `not_shared` with a reason (`races.time`, a start time, and `results.time`, a finishing
time or gap). An undecided candidate goes back as a repair finding. A concept quote that is not
verbatim is dropped and the concept stays a model proposal; rejecting the concept would lose the
entity its references point to.

## 4. Model calls

**Context.** Each call receives an excerpt assembled from completed deterministic stages
and checked earlier model records, including their status. The builder prepares this
context on the model's behalf and controls access to files and databases.

| State | Unit of a call | The model returns |
|---|---|---|
| `Describe` | one table (large tables in column groups) | row meaning, table description, descriptions of undocumented columns |
| `Dictionaries` | the documented columns of one table, at most 8 | codes with meaning, missing values, unit, format, scale direction, each with a quote |
| `JoinJudge` | one measured candidate | judgement with reason, optionally a quote |
| `Concepts` | the database, or table groups of it | concepts with definition and column bindings |
| `Gaps` | the database | open questions that would change the result of typical SQL queries |
| `Formulas` | one passage with a calculation hint | rule with operator, operands, bounds, conditions, unit and open premises |
| `Measures` | the numeric columns of one table, at most 12 | aggregation per measure with order, entity, rank group or ratio |
| `Critic` | groups of records, cut by rendered prompt size | `ok` or a qualified `problem` per record |
| Repair | the rejected call | the same answer with the findings fixed |

**Generation.** The client requests one JSON object at temperature 0 with the reasoning
phase disabled (`chat_template_kwargs: {"thinking": false}`). This setting was chosen
after the builder model exhausted its output limit during reasoning on individual prompts.
With reasoning disabled, those prompts returned the requested records within seconds.
Before sending a call, the builder reserves its full output allowance of 16,384 tokens
against the budget. Responses that reach this limit are treated as incomplete.
`Concepts` and `Critic` split the affected group in half and try again.

**Resuming a run.** The builder retries transient endpoint failures for about eight minutes.
If the endpoint remains unavailable, the quota is exhausted or the configuration is rejected,
it stops before publication. Once the issue is resolved, the same command resumes using
its cached responses and completed steps.

**Cache.** Every answer is stored under `work/<run>/llm-cache/v2/<key>.json` with its full
request. The key is the SHA-256 of the request identity: cache version, endpoint (without
credentials), model, mode, requested generation settings, system and task prompt including
repair feedback, and attempt number. Settings that an endpoint refused are recorded
separately (`effectiveGeneration`).

## 5. Decision

Each check answers a specific question and has its own field. For example, quotation
integrity establishes that a passage contains the quoted text. Source support and
compatibility with stored data are assessed separately, so readers can see what each
result establishes.

| Check axis | Field and values | Decided by | What it does not show |
|---|---|---|---|
| Extraction | `extractionMethod`: `verbatim`, `model-extraction`, `model-proposal` | the producing state | a method, not a result |
| Quote integrity | `quoteIntegrity`: `passed`, `failed`, `not-applicable` | code: the quote is verbatim in the allowed passage | only that the text exists |
| Source support | `supportState`: `supported`, `unknown`, `contradicted` | the copy itself for `verbatim`; otherwise the producing model | a model judgement is no independent check |
| Local binding | structure check and `dataCrossCheck`: `passed`, `failed`, `not-possible` | code: asset exists, type fits, code observed | compatibility, not meaning |

| Basis | Published as |
|---|---|
| declaration in the schema | `accepted`, `declared` |
| documented text copied unchanged (description; expanded column name only if it adds a word, ignoring case and spaces, since PostgreSQL holds `UserId` as `userid`) | `accepted`, `documented`, `verbatim` |
| model extraction with `quoteIntegrity: passed` and `dataCrossCheck: passed` | `accepted`, `documented`, `model-extraction` |
| model extraction with a passed quote, data check not possible | `candidate`, `documented` |
| measurement only (a policy-compatible join without declaration or document) | `candidate`, `observed`, with its lookup assessments |
| model proposal without passage | `candidate`, `hypothesized`, `model-proposal` |
| failed quote or data check, schema error, unknown asset | not published; kept in the work log |

Publishing candidates makes proposed joins and interpretations available where schema or
documentation leaves a gap. Their status and assessments accompany them in both the wiki
and graph, giving readers the information needed to review them.

**Consistency of rules.** After the Critic, `Decide` checks every rule against itself, its
quote and the stored values, and never invents a correction:

- bounds that no value can meet (lower above upper, or equal bounds of which one excludes
  the value) are taken back; the documented text stays and the conflict becomes an open
  question; overlapping ranges of different labels are named as an open question;
- a Critic note that claims, without qualification, that the passage states no range is
  taken off the record (and kept for audit) when the verified quote states every bound with
  its own comparison in front of its number;
- an operand column that stores no number cannot be what numeric bounds compare: its
  binding is taken back; a column that also stores non-numbers keeps it, with those values
  named as an open condition; numbers stored as text get the required numeric
  interpretation with the measured difference between a direct and a numeric comparison.
- a code conversion whose column has a published code list is not published as a rule: the
  code list states the same codes with quotes and data checks;
- executable rules over the same columns with identical SQL are one rule, documented in two
  passages (european_football_2 states the speed classes under `buildUpPlaySpeed` and
  `buildUpPlaySpeedClass`); the rule keeps the quote that states more of its numbers and cites
  the other passage as further evidence.

## 6. Relationships

1. **Declared foreign keys** are taken as `declared` relationships, including composite
   ones.
2. **Source proposals.** A description that names a reference to another table yields a
   candidate with its verbatim quote. A reference that is part of a declared composite key
   yields none (joining on part of a key repeats target rows).
3. **Data proposals** use the same foreign-key discovery procedure across databases
   (`pipeline/fk_discovery.py`):
   - inclusion dependencies with the semantics of SPIDER (Bauckmann, Leser, Naumann 2007):
     every column is read once; `A ⊆ B` is tested as set inclusion between columns of the
     same type class, partial as in SPIDER §6 (at most 5 % of the distinct values of A
     missing in B). Discovery compares stored values exactly. Subsequent join measurements use
     the target engine's equality semantics;
   - key and foreign-key selection with HoPF (Jiang, Naumann 2020): primary-key scores from
     cardinality, value length, position and name suffix with cliff pruning; foreign-key
     scores as the mean of name similarity and the Bhattacharyya coefficient of two
     20-bucket histograms; PK ⊆ PK filter, one target per dependent column, no cycles;
     greedy selection until the schema is connected, over all key combinations (at most
     1,024);
   - adaptations: keys known from the schema (primary keys, unique keys, targets of
     declared foreign keys, if unique and NULL-free in the data) are given, and only tables
     without a known key get a key prediction; declared foreign keys are known edges;
     single-column keys only; non-numeric values use rank buckets; HoPF's minimum-count
     check is not applied. Beyond HoPF, an inclusion into a chosen key is also selected
     after the schema is connected when the dependent column's name names the referenced
     table (`league_id`, `raceid`, `home_player_1`), which recovers parallel references
     that a spanning selection drops;
   - measured on BIRD train with all declared foreign keys hidden (69 databases, 497
     single-column keys): precision 72 %, recall 78 %. Because missing true inclusions let
     the connectivity assumption fill the schema with chance inclusions, data proposals stay
     candidates and are judged by `JoinJudge` after measurement;
   - self-references are not proposed: no score separated the one true self-reference from
     164 chance inclusions within tables (scores up to 0.998).
4. **Measurement.** Each candidate is measured on the full tables with the published query
   template `kordp:join-coverage-<dialect>`: source rows, NULL keys, distinct keys, matched
   rows and keys, orphans, target rows and keys. Discovery has 600 s; measurement has 900 s
   and at most 400 measurements. A declared foreign key stays without measurement when the
   budget is spent; an unmeasured proposal is dropped.
5. **Lookup policies.** Every measured candidate gets an assessment per policy:
   `pipeline-required-lookup-v1` (no NULL keys, full coverage) and
   `pipeline-optional-lookup-v1` (NULL keys allowed, at least 95 % coverage). These policies assess whether
   the measured counts meet the lookup requirements. The relationship's meaning is assessed
   separately by `JoinJudge`. Both policies use development thresholds that have yet to be
   calibrated independently and are versioned by their ID.
6. **Publication.** Declared foreign keys are published together with any available measurements.
   Proposals judged `implausible` by `JoinJudge` are omitted, while `unsure` proposals remain
   visible as candidates. `Decide` and `Concepts` apply the same publication rule
   (`joins.unpublished_reason`).

## 7. Measurements and published values

**Full counts by default.** Every measurement names its population and denominator.
Large tables may be profiled on a deterministic sample (every k-th row), and the sample is
stated. Target uniqueness and target NULLs come only from a full count or a declared
constraint, since a sample can hide duplicates; a counterexample found in a sample is final.
In SQLite, `PRIMARY KEY` and `UNIQUE` prove uniqueness but not the absence of NULL, except
for `INTEGER PRIMARY KEY` and `WITHOUT ROWID` tables. An incomplete check stays
`inconclusive` or `insufficient-observations` and is never reported as passed.

**Frequent values.** The ten most frequent non-NULL values are measured with their row
counts and published by a rule that uses only measured numbers:

| Case | Published |
|---|---|
| part of a primary key or of a published relationship | only a complete list of at most ten values |
| at most ten distinct values | all values, marked complete |
| at least 90 % of the rows have a value of their own | nothing: the column identifies rows |
| the ten most frequent cover at least 50 % of the rows | these values |
| otherwise, text | three spelling examples, if the most frequent occurs at least ten times |
| otherwise, numbers, dates, numbers as text | nothing; minimum and maximum say more |

Values that occur once are left out of incomplete lists; free text (longer than 80
characters, multi-line or non-printable) is never listed.

**How values are stored.** The profile reads stored formats off the values, because the
documented type and the stored text often disagree:

- dates and date-times written as text are recognised with their format;
- numbers stored as text are marked, and minimum and maximum carry "(as text)": they compare
  as text, not by size (formula_1 `fastestLapSpeed` had minimum 100.615 and maximum 91.610);
- a text column that is neither date nor number but whose values come in at most four
  forms of digits and characters (each run of digits read as `9`, each run of letters as
  `a`; the forms cover at least 95 % of the rows, at least one has no letters) gets a note
  with one example and the row count of each form, counted over all distinct values (up to
  50,000) so that every engine measures the same. This exposes traps that neither date nor
  number detection finds: formula_1 `results.time` (winner's time `1:31:18.555`, others'
  gaps `+19.570`), `pitStops.duration` (`22.838` beside `13:30.454`), thrombosis
  `Laboratory.RF` (`<40` beside `32`), card_games `cards.number` (`179s`, `A10`, `1★`).

**Executing documented rules.** After the consistency checks, Decide turns every structured
rule into SQL in the dialect of the build (`pipeline/execute.py`) and runs it on the database:
row arithmetic and a `row-expression` (`num_sales * 100000`) become a value per row, a
threshold a condition per row, labelled ranges the class of a row (`CASE WHEN ... END`), and
an aggregation one value per group. Numbers stored as text are read with the numeric cast, after
removing a thousands separator the profile shows (`CAST(REPLACE("Unit Price", ',', '') AS REAL)`),
and only where the text is a plain decimal number (an optional sign, digits, at most one point;
the same test in every dialect, in pure SQL); any other text, such as thrombosis' `<20.5` or `-`,
is NULL, since SQLite and MySQL would read it as 0 and PostgreSQL refuse it. A division divides
real numbers. A rule that ran is published as `executable` with its SQL (`kord:sqlExpression`)
and what the run returned (`kord:executionCheck`, for example "holds for 0 of 455 non-NULL rows",
a sign that the documented range and the stored unit differ). A rule the Critic disputes stays
executable, and its page says so next to the SQL. A rule whose operands lie in several tables,
whose codes must be converted first, that has a condition without a column, or that does not run,
stays documented with that reason (`kord:executionLimit`).
A rule stated identically for several tables is executed on each and is executable only if its
SQL reads the same and runs on all of them.

**Aggregation of measures.** A measure's aggregation (`additive`, `semi-additive` over an
order per entity, `non-additive` with rank group or ratio) is checked on the whole table:
a ratio is recomputed per scale, a rank must be unique per group, a running total must not
fall (rows of one point, such as several transactions on one day, in primary-key order, so that
every engine pairs the same rows), and an entity has one state per point in time (at least 98 % of rows pass for a pass,
under 50 % for a failure). Only a passed ratio with exactly one scale is `accepted,
observed`; everything else stays a candidate with its measurement.

## 8. Critic

The Critic reviews model extractions with quotes, proposed concepts and relationships,
code meanings and concept bindings, and documented column descriptions against a summary
of the stored values (`contradicts-data`: BIRD describes formula_1's `races.date`, a column
of calendar dates, as "duration time"). Declared facts, aliases and open questions are not
reviewed, nor descriptions the model proposed from names and data: they have no source to
check and are candidates already. A concept is reviewed with the declared columns of every
table whose rows are its instances; a column supports the property it records also under a
short name (`diff`, a course's difficulty).

A valid verdict is `ok`, or `problem` with one of the problem kinds of `prompts/critic.md`,
a non-empty reason and the action `downgrade` or `flag`; documented text copied verbatim can
only be flagged. Records without a valid verdict are asked again with feedback, and once
more with its own attempt number; both answers are cached apart, and the first valid
verdict per record counts. A record still without a verdict is published as a candidate
with the note "Critic: no verdict" instead of holding back the bundle; the run report lists
it under `criticCoverage`. Full coverage measures the review process, not correctness.

## 8a. Conceptual model

Each bundle also publishes `graph/conceptual-model.ttl`, the entities, relationships and
attributes of the database in RDF/OWL terms (`pipeline/conceptual_model.py`), with the IRI
`https://w3id.org/kord/bundle/<split>/<database>/conceptual-model`. It is derived from the
bundle records through the following decisions and projection rules:

- **What the model decides.** The entity concepts with their names and definitions, the names of
  each relationship in both directions, the meanings and units of columns, the shared properties
  (Concepts, Describe, Measures), and the structure: the `ConceptualModel` step gives the model
  every design that the keys allow and asks for a decision with a reason. In the same call it names
  the entity of every table that no concept names yet (a payment, an order line), so that every class
  is called by what one row is. The label is a noun phrase in words, the definition says what the
  thing is ("A payment is …"), not what a table row records. Parallel tables decided as one class
  get one concept for that class, whose instances are the rows of all of them (superstore's four
  regional order tables: *order line*); only a link table read as a relationship gets none. A table whose primary
  key is made of references to two others is a `relationship` between them (`movies2actors`: an
  actor *acts in* a movie) or an `entity` of its own (an order line); a table whose key is another
  table's key is a `subclass` of it or a `facet` that describes it (the nutrition values of a
  recipe, the meal statistics of a school); tables with the same columns hold rows of one class
  (orders split by region) or of different ones. The code finds these candidates from the keys
  and checks every answer: it decides a listed candidate, a relationship runs between the two
  referenced tables, names are short. A decision is published on its table page as a candidate
  with its reason.
- **What the data and the schema give.** Tables, keys, relationships (declared, original or
  proposed and judged, §6) and the datatypes of the stored values.
- **Fixed rules for writing them in OWL terms**, the same for every database: a class per table
  (named after its entity concept), an object property per relationship in each direction with
  `owl:inverseOf`, a datatype property per column with the XSD datatype of its values
  (`xsd:string` for numbers or dates stored as text), `rdfs:subClassOf` for a subclass and for the
  tables of one class (with a shared property per common column), a direct property between two
  entities for a link table read as a relationship, a super-property for a shared-property
  concept, and `owl:FunctionalProperty` where a key makes a property single-valued (a unique
  target key; a unique referring column as well for one-to-one).

Each element links to its source records through `rdfs:isDefinedBy`. Those records preserve
the status, evidence and checks, including the candidate status of model decisions. Validate checks that the
model parses, that every property has a label and declared domain and range, that every
superclass, super-property and inverse is declared, and that every `rdfs:isDefinedBy` names a node
of the bundle's graph.

## 9. Acceptance of a bundle

A bundle is frozen only if `Validate` ends without a blocking finding:

1. Every page is listed in `dataset.jsonld` (`hasPart`) and vice versa.
2. Every header key is defined in the JSON-LD context; YAML headers with duplicate keys are
   rejected.
3. RDFLib and PyLD produce the same graph; Turtle and TriG, written with canonical blank
   node labels, read back as the same graph.
4. The SHACL shapes of the profile hold, including the page contract (`type`, `title`,
   `description`), the measurement templates and the value nodes.
5. Parity: every operational field of a header (statements, status, quotes, restrictions,
   codes, column roles, operator, operands with position, bounds with inclusiveness, grain,
   the tables of a merged rule) is found in the readable text. Counter-cases that change only
   the header are rejected by the tests. This is a field check, not a full comparison of the
   meaning of free prose.
6. Every IRI of the graph that points into the bundle has a node; every Markdown link leads
   to a file of the bundle and, with an anchor, to a heading of that file.
7. Titles are unique per page type.
7a. Every header reads the same in YAML 1.2 as in YAML 1.1 (no unquoted string that YAML 1.2 reads as a
    number, boolean or null), and the bundle conforms to Open Knowledge Format v0.3: a header with a
    non-empty `type` on every page, `okf_version` in the root `index.md`, ISO 8601 date headings in
    `log.md`.
8. Every record that needs a Critic verdict has one, or is a marked candidate (§8).
8a. The conceptual model passes the checks of §8a.
9. A rebuild switches `bundles/` for all splits at once, only after every split froze and
   the tests passed for exactly this method and staged set; a failed move undoes every
   earlier one, and a single build never replaces a bundle with a gap.

Acceptance establishes structural conformance and agreement between the headers and page
text. The claim records describe the evidence for individual interpretations. Expert review
is a separate activity from this automated acceptance process.

## 10. Three dialects, one semantic layer

BIRD Mini-Dev comes in SQLite, MySQL and PostgreSQL; BIRD train only in SQLite.
`scripts/dialect_servers.sh` runs MySQL 8.4 and PostgreSQL 14 (the versions BIRD made its
dumps with) in Docker on 127.0.0.1, loads BIRD's two Mini-Dev dumps, and copies the 9 train
databases into both servers with the conventions of those dumps
(`scripts/sqlite_to_server.py`; a foreign key that the data violate is left out and
reported). Every statement of a dump must succeed; `scripts/verify_dump.py` compares the
row count of each table and the keys with the dump itself, and
`work/dialect-servers/state.json` records what each namespace was loaded from and its
content hash, which is reloaded when it no longer matches. The same content hash is the
bundle's `snapshotSha256`.

**One semantic layer.** What a table, column, code or concept means does not depend on the
dialect; BIRD gives one documentation for all three. Built independently, the dialects
would still differ, because every model step sees its dialect's DDL and type names and the
model words its answers differently, which carries into every later step. A server build
therefore takes the answer the SQLite build of the same database got for the same request
(`--twin-run`, `pipeline/twin.py`): a unit answer only for the same tables, columns or
candidates; per-column answers one column at a time; a Critic verdict only for the same
dossier, ignoring the declared schema, stored-value summary and case. Names are mapped to
the server's spelling. Every check of the server build runs on the taken answer as on a
model answer (quotes against the passages, codes against the server's data, columns against
its schema); what fails goes to the model as a repair, unless the SQLite build had the same
finding. Deterministic steps that read words from names (name similarity in key discovery,
alias and trivial-description checks, predicate names) read them in the spelling of the
SQLite file, so that PostgreSQL's folded `transactionid` is read as `TransactionID`.

What still differs between the dialects are facts of the dialect: types, nullability and
the cardinalities derived from them, declared versus original foreign keys, the query
templates and the measurements. The checked differences on Mini-Dev (76 SQLite tables):

- the empty table `element` (toxicology) is missing from both dumps;
- PostgreSQL has the same row counts as SQLite in all other 75 tables; BIRD's MySQL dump
  itself has fewer rows in 11 tables (codebase_community: comments, postHistory, postLinks,
  posts, tags; european_football_2: Player_Attributes, Team, Team_Attributes; formula_1:
  constructorResults, constructorStandings, driverStandings), and the MySQL bundles describe
  that state;
- PostgreSQL writes simple column names in lower case (`cdscode`), MySQL keeps them;
- the dumps declare fewer foreign keys than the SQLite files they were made from
  (european_football_2: 31 in SQLite, 26 in PostgreSQL, 5 in MySQL). A server bundle reads
  the CREATE TABLE statements of its SQLite file (`references/original-schema`) and takes
  every foreign key declared there and missing on the server as a relationship of source
  `original-schema`, documented by that passage and measured on the server's data;
- the PostgreSQL dump also leaves out primary keys (california_schools `schools` and `frpm`,
  debit_card_specializing `yearmonth`, thrombosis_prediction `laboratory`) and unique keys
  (`cards.uuid`, `sets.code`, `Player.player_api_id`, `Team.team_api_id`). A server build
  takes such a key from the original when the server's data hold it (no duplicate, and no
  NULL in a primary key) and names it on the table page;
- date and time columns are typed on the servers and read as ISO 8601 text;
- MySQL compares text under `utf8mb4_0900_ai_ci`, which ignores case and accents; the
  profile still counts stored spellings apart (`COLLATE utf8mb4_0900_bin`) and also reports
  how many values MySQL's `=` distinguishes (`collationDistinctCount`);
- all 500 Mini-Dev gold queries return a non-empty result on SQLite and PostgreSQL; on MySQL,
  question 486 (toxicology) takes 35.8 s and exceeds BIRD's 30-second limit with its own gold
  query.

## 11. Method freeze and the evaluation boundary

The method fingerprint covers code, prompts, profile, model and endpoint (without
credentials), the requested generation settings, policies, limits and budgets. Only BIRD
train may be built without a freeze. `.venv/bin/python -m pipeline freeze` writes a freeze manifest
(`freeze/<name>.json`) from a train run in which every database froze with the current
method; every build on evaluation data (BIRD dev, Mini-Dev in each dialect, BIRD's hidden
test split) starts only if its method has the fingerprint of that freeze. The server
dialects use the SQLite train freeze, since the dialect is data, not method. Changing the
method requires a new train build and a new freeze.

The bundles are evaluated with the prompt proposed by BIRD on Mini-Dev (`evaluation/fixed_prompt.py`):
one model call per question with BIRD's prompt from its `baseline_inference/` files, once
unchanged, once with BIRD's description files of the database and once with the bundle's
`index.md` and page texts inserted between schema and question. The description files are the
documentation the builder starts from, so the second condition shows how much of the bundle's
effect that documentation alone carries. Scoring follows BIRD's evaluation (`evaluation/benchmark.py`): EX compares the sets
of rows of the submitted and the gold query on the same database, with BIRD's 30-second
limit; floats that differ only by a few representable steps stay wrong, as in BIRD, and are
listed apart. MySQL and PostgreSQL answers are scored on the database's server.

BIRD dev has no published prompts of this kind. Since it uses the same 11 databases as Mini-Dev,
`evaluation/fixed_prompt_dev.py` assembles them from BIRD's own Mini-Dev parts: the template, the
schema text of each database and the question block (evidence, newline, question). The assembly
reproduces all 500 of BIRD's Mini-Dev SQLite prompts byte for byte, and every dev database has the
tables, columns and types of its schema text; the one exception is the empty table `element` that
BIRD's 2026 text adds to toxicology, which is left out for dev. The example values in these schema
texts come from the Mini-Dev snapshots. The bundle is inserted at the same place as on Mini-Dev.

## 12. Reproduction

You can reproduce a publication using its recorded model responses.
`scripts/package_answers.py` collects the answers used by the published build and includes
a SHA-256 manifest. Replay then supplies these responses to the model stages while running
the deterministic construction steps again:

```bash
mkdir -p replay-work && tar -xzf kord-model-answers-<tag>.tar.gz -C replay-work
LLM=replay TAG=<tag> KORD_WORK_DIR="$PWD/replay-work" scripts/rebuild_all.sh
```

- `--llm replay` takes model and endpoint from the builder freeze named in
  `bundles/publication.json`, needs no key and makes no call; a request without a recorded
  answer stops the replay (`ReplayMissing`). Its method fingerprint is that of the live build
  it replays.
- Every deterministic step runs again: profiling, join discovery and measurement, all
  checks, the decision, rendering and validation.
- The build time of every bundle is `SOURCE_DATE_EPOCH` (reproducible-builds.org), recorded
  in `publication.json`, so the replayed files can be identical byte for byte.
- The graph files are written with canonical blank node labels (RGDA1,
  `rdflib.compare.to_canonical_graph`); otherwise the random labels of blank nodes would
  reorder the triples of `graph/context.ttl` and `graph/context.trig` in every build.
- Every example a measurement publishes (an unmatched key, a duplicate) is chosen by an
  explicit order of stored characters, the same in every dialect; and the builder's
  PostgreSQL session runs without parallel workers and synchronized scans, so that a statement
  without `ORDER BY` returns its rows in one fixed order.
- The last stage, `verify`, compares every rebuilt bundle with the published one
  (`bundleSha256` over every file but `log.md`, which records how a particular build ran).

Replay establishes how the published bundles follow from the recorded inputs and code.
The resulting claims can be examined through their source evidence and checks. Measurements
with time limits (§6, §7) also depend on the machine: a query that completes on one system
may time out on a slower system, producing `inconclusive` in place of a count.

The core tests (`.venv/bin/python -m unittest discover -s . -p 'test_*.py'`) run with prepared inputs
and responses. Inspect-mode integration tests use BIRD data when available and are otherwise
skipped. The suite covers cache identity, resume and a full build from prepared answers
(`pipeline/tests/test_replay.py`), rendering and parity counter-cases
(`pipeline/tests/test_render.py`), the deterministic checks of this document
(`pipeline/tests/test_base_quality.py`), the dialects (`pipeline/tests/test_engines.py`,
`pipeline/tests/test_twin.py`), the fixed-prompt evaluation (`evaluation/tests/`) and publication
(`pipeline/tests/test_publish.py`).

## 12a. Large databases

The model receives schema-based context, while deterministic steps handle the database rows
within the following limits:

- a table with more than 2,000,000 rows is profiled and its joins are measured on a
  deterministic sample of about 200,000 rows, matched against the full target: every k-th
  `rowid` in SQLite, every k-th value of an integer primary key in MySQL (else rows whose
  CRC-32 of the key is divisible by k), and `TABLESAMPLE BERNOULLI ... REPEATABLE (0)` in
  PostgreSQL; target uniqueness is never taken from a sample;
- every statement has a time limit (120 s); a measurement that does not finish is
  `inconclusive`, never a finding; key discovery has 600 s and reads at most 2,000,000 distinct
  values per column, join measurement 900 s and at most 400 measurements;
- the content hash of a server database streams the sorted row hashes through a server-side
  cursor, so no single value grows with the table.

Measured on 2026-11-22 (Apple silicon laptop, deterministic steps only): BIRD train's two largest
databases, bike_share_1 (4.9 GB, a table of 71,984,434 rows) and movie_platform (4.0 GB,
15,517,252 rows), built in 6.7 minutes together with at most 0.9 GB of memory; one join
measurement of a 15-million-row table did not finish in its 120 s and was published as
inconclusive. A synthetic table of 40,000,000 rows in PostgreSQL took 116 s for the content hash,
7 s to profile and 2.5 s to measure its join; 10,000,000 rows in MySQL 1 s, 13 s and 5 s.

## 13. Known limits

- The builder uses a fast model with its reasoning phase disabled. Its coverage depends on
  the concepts, rules and issues that model identifies. The checks then determine which
  proposals are published and how they are labelled.
- A rule is executed only on one table: a rule whose operands lie in several tables is not
  joined automatically, and code conversions are stated by the code lists, not as rules.
- Concepts and relationship meanings from a model stay candidates unless a passage supports
  them. A concept never licenses a join.
- Lookup policies and the thresholds of the aggregation check are uncalibrated development
  settings.
- An undeclared self-reference is not recovered from the data (§6), and a column that
  misses more than 5 % of the referenced key values yields no data proposal for that reference.
- Validation establishes structural conformance and agreement between the headers and page
  text. Interpreting free-text claims also requires their source evidence and assessments.
- A column's aggregation class (additive or not) is the model's reading and is not checked against
  the kind of quantity: in `2026-11-23b`, thrombosis_prediction calls 23 laboratory concentrations
  additive, and three statements say `additive` with a reason that says a sum is not meaningful.
- Hypotheses are model proposals with the checks available for their content. Documented
  statements can be traced to their sources, which may themselves contain errors or conflict
  with the stored values.
- Text-to-SQL gains vary by model, database, dialect and hint setting, as shown in the
  [results tables](../README.md#results). A bundle describes the database as a whole, while
  BIRD's hints can supply additional definitions for an individual question.
- Bundle text adds about 54,000 prompt tokens per question on Mini-Dev. Supplying the YAML-LD
  headers alone takes more than twice as many. Prompt caching reduces the cost of repeated
  context, while its size still counts towards the context window.
