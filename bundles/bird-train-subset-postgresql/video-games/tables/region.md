---
type: table
title: region
description: PostgreSQL table region with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': tables/region
'@type': Table
isPartOf: ./
page: tables/region.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://video-games/region
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/region#col-id
    '@type': Column
    name: id
    belongsToTable: tables/region
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: region.id
    evidence: [references/database-schema#region]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 4
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 4
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/region#col-id-description
      '@type': Claim
      statement: the unique identifier of the region
      about: tables/region#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#region-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/region#col-region-name
    '@type': Column
    name: region_name
    belongsToTable: tables/region
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: region.region_name
    evidence: [references/database-schema#region]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 4
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Europe
      maxValue: Other
      frequentValue:
      - {'@type': ValueCount, storedValue: Europe, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Japan, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: North America, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Other, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/region#col-region-name-description
      '@type': Claim
      statement: the region name
      about: tables/region#col-region-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#region-region-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 4
claim:
- '@id': tables/region#row-meaning
  '@type': Claim
  statement: A single row represents one geographic region for video game sales.
  about: tables/region
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#region, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/region#table-description
  '@type': Claim
  statement: The table lists distinct regions used to categorize video game sales. It contains a small set of region names, each with a unique identifier.
  about: tables/region
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#region, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `region`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one geographic region for video game sales.
- **table description** (candidate, hypothesized, model-proposal): The table lists distinct regions used to categorize video game sales. It contains a small set of region names, each with a unique identifier.

Each row is one [region](../concepts/region.md) (candidate): A geographic region for video game sales, identified by a unique id and named by region_name. Named by `region_name`.

Rows: 4.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 4 | 1 | 4 | all 4 values: `1` (1), `2` (1), `3` (1), `4` (1) | the unique identifier of the region (accepted, documented, verbatim) |
| `region_name` | text |  | 0 | 4 | Europe | Other | all 4 values: `Europe` (1), `Japan` (1), `North America` (1), `Other` (1) | the region name (accepted, documented, verbatim) <br> names concept [region](../concepts/region.md): name of the region (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [region_sales.region_id → region.id](../mappings/region-sales-region-id-to-region.md) (accepted, declared): *region* (inverse *region sales*), the `region` row is the region in which sales are recorded ([region](../concepts/region.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`region_sales`](../tables/region-sales.md) to [`game_platform`](../tables/game-platform.md); `region_sales` rows per `region` row that has any (`region_sales.region_id`: 16330.0 on average).
