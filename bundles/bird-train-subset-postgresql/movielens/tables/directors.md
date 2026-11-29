---
type: table
title: directors
description: PostgreSQL table directors with 3 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': tables/directors
'@type': Table
isPartOf: ./
page: tables/directors.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://movielens/directors
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/directors#col-directorid
    '@type': Column
    name: directorid
    belongsToTable: tables/directors
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: directors.directorid
    evidence: [references/database-schema#directors]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2201
      nullCount: 0
      distinctCount: 2201
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 67
      maxValue: 306351
    claim:
    - '@id': tables/directors#col-directorid-description
      '@type': Claim
      statement: unique identification number of actors directors
      about: tables/directors#col-directorid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#directors-directorid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The description ''unique identification number of actors directors'' is a garbled combination of actor and director; the passage for directorid should describe directors only, not actors.'}
  - '@id': tables/directors#col-d-quality
    '@type': Column
    name: d_quality
    belongsToTable: tables/directors
    sqlType: bigint
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: directors.d_quality
    evidence: [references/database-schema#directors]
    altLabel: director quality
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2201
      nullCount: 0
      distinctCount: 6
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 5
      frequentValue:
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 1000}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 983}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 158}
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 48}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 2}
      frequentValuesComplete: true
    claim:
    - '@id': tables/directors#col-d-quality-description
      '@type': Claim
      statement: Director quality, where a higher value indicates better quality and a lower value indicates worse quality.
      about: tables/directors#col-d-quality
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#directors-d-quality]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: higher value is better, lower is the worse
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/directors#col-d-quality-scale
      '@type': Claim
      statement: 'Scale: higher value is better, lower is the worse'
      about: tables/directors#col-d-quality
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#directors-d-quality]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: higher value is better, lower is the worse
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/directors#col-d-quality-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. d_quality is a rating on a 0-5 scale, so summing ratings across directors is not meaningful.'
      about: tables/directors#col-d-quality
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#directors, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/directors#col-avg-revenue
    '@type': Column
    name: avg_revenue
    belongsToTable: tables/directors
    sqlType: bigint
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: directors.avg_revenue
    evidence: [references/database-schema#directors]
    altLabel: average revenue
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2201
      nullCount: 0
      distinctCount: 5
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 4
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 552}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 413}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 412}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 412}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 412}
      frequentValuesComplete: true
    claim:
    - '@id': tables/directors#col-avg-revenue-description
      '@type': Claim
      statement: Average revenue, where a higher value indicates higher revenue and a lower value indicates lower revenue.
      about: tables/directors#col-avg-revenue
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#directors-avg-revenue]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: higher value is the higher, lower is the lower
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/directors#col-avg-revenue-scale
      '@type': Claim
      statement: 'Scale: higher value is the higher, lower is the lower'
      about: tables/directors#col-avg-revenue
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#directors-avg-revenue]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: higher value is the higher, lower is the lower
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/directors#col-avg-revenue-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. avg_revenue is an average rating on a 0-4 scale, so summing averages across directors is not meaningful.'
      about: tables/directors#col-avg-revenue
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#directors, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [directorid]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 2201
claim:
- '@id': tables/directors#row-meaning
  '@type': Claim
  statement: A row represents a director identified by a unique director ID, with a quality rating and an average revenue rating.
  about: tables/directors
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#directors, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/directors#table-description
  '@type': Claim
  statement: The table stores information about directors, including a unique identifier, a quality score, and an average revenue score. The quality and revenue values appear to be ordinal ratings, with higher values indicating better quality and higher revenue.
  about: tables/directors
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#directors, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `directors`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents a director identified by a unique director ID, with a quality rating and an average revenue rating.
- **table description** (candidate, hypothesized, model-proposal): The table stores information about directors, including a unique identifier, a quality score, and an average revenue score. The quality and revenue values appear to be ordinal ratings, with higher values indicating better quality and higher revenue.

Each row is one [director](../concepts/director.md) (candidate): A director identified by a unique director ID, with quality rating and average revenue.

Rows: 2201.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `directorid` | bigint | PK | 0 | 2201 | 67 | 306351 |  | unique identification number of actors directors (accepted, documented, verbatim) Note: Critic: The description 'unique identification number of actors directors' is a garbled combination of actor and director; the passage for directorid should describe directors only, not actors. |
| `d_quality` | bigint |  | 0 | 6 | 0 | 5 | all 6 values: `3` (1000), `4` (983), `2` (158), `0` (48), `1` (10), `5` (2) | Director quality, where a higher value indicates better quality and a lower value indicates worse quality. (candidate, documented, model-extraction, data check not-possible) Quote: “higher value is better, lower is the worse” <br> Scale: higher value is better, lower is the worse (candidate, documented, model-extraction, data check not-possible) Quote: “higher value is better, lower is the worse” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. d_quality is a rating on a 0-5 scale, so summing ratings across directors is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `avg_revenue` | bigint |  | 0 | 5 | 0 | 4 | all 5 values: `0` (552), `4` (413), `1` (412), `2` (412), `3` (412) | Average revenue, where a higher value indicates higher revenue and a lower value indicates lower revenue. (candidate, documented, model-extraction, data check not-possible) Quote: “higher value is the higher, lower is the lower” <br> Scale: higher value is the higher, lower is the lower (candidate, documented, model-extraction, data check not-possible) Quote: “higher value is the higher, lower is the lower” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. avg_revenue is an average rating on a 0-4 scale, so summing averages across directors is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `d_quality`: director quality; `avg_revenue`: average revenue

## Relationships

- [movies2directors.directorid → directors.directorid](../mappings/movies2directors-directorid-to-directors.md) (accepted, declared): *director* (inverse *movie assignments*), the `directors` row is the director assigned to the movie ([director](../concepts/director.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`movies2directors`](../tables/movies2directors.md) to [`movies`](../tables/movies.md); `movies2directors` rows per `directors` row that has any (`movies2directors.directorid`: 1.9 on average).
