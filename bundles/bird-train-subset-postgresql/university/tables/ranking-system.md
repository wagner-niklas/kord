---
type: table
title: ranking_system
description: PostgreSQL table ranking_system with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/university/
'@id': tables/ranking-system
'@type': Table
isPartOf: ./
page: tables/ranking-system.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://university/ranking_system
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/ranking-system#col-id
    '@type': Column
    name: id
    belongsToTable: tables/ranking-system
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: ranking_system.id
    evidence: [references/database-schema#ranking-system]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 3
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/ranking-system#col-id-description
      '@type': Claim
      statement: unique id number identifying ranking system
      about: tables/ranking-system#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#ranking-system-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/ranking-system#col-system-name
    '@type': Column
    name: system_name
    belongsToTable: tables/ranking-system
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: ranking_system.system_name
    evidence: [references/database-schema#ranking-system]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Center for World University Rankings
      maxValue: Times Higher Education World University Ranking
      frequentValue:
      - {'@type': ValueCount, storedValue: Center for World University Rankings, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Shanghai Ranking, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Times Higher Education World University Ranking, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/ranking-system#col-system-name-description
      '@type': Claim
      statement: id number identifying ranking system
      about: tables/ranking-system#col-system-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#ranking-system-system-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The description ''id number identifying ranking system'' is copied from the id column and does not describe the system_name column, which stores names.'}
  primaryKey: [id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 3
claim:
- '@id': tables/ranking-system#row-meaning
  '@type': Claim
  statement: A row represents a single university ranking system, identified by a unique id and a system name.
  about: tables/ranking-system
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#ranking-system, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/ranking-system#table-description
  '@type': Claim
  statement: The table lists distinct university ranking systems, each with a unique identifier and a name. It appears to be a small reference table used to categorize or link ranking systems in the database.
  about: tables/ranking-system
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#ranking-system, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `ranking_system`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents a single university ranking system, identified by a unique id and a system name.
- **table description** (candidate, hypothesized, model-proposal): The table lists distinct university ranking systems, each with a unique identifier and a name. It appears to be a small reference table used to categorize or link ranking systems in the database.

Each row is one [ranking system](../concepts/ranking-system.md) (candidate): A ranking system is identified by a unique id and has a system name; it is used to define ranking criteria. Named by `system_name`.

Rows: 3.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 3 | 1 | 3 | all 3 values: `1` (1), `2` (1), `3` (1) | unique id number identifying ranking system (accepted, documented, verbatim) |
| `system_name` | text |  | 0 | 3 | Center for World University Rankings | Times Higher Education World University… | all 3 values: `Center for World University Rankings` (1), `Shanghai Ranking` (1), `Times Higher Education World University Ranking` (1) | id number identifying ranking system (accepted, documented, verbatim) Note: Critic: The description 'id number identifying ranking system' is copied from the id column and does not describe the system_name column, which stores names. <br> names concept [ranking system](../concepts/ranking-system.md): name of the ranking system (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [ranking_criteria.ranking_system_id → ranking_system.id](../mappings/ranking-criteria-ranking-system-id-to-ranking-system.md) (accepted, declared): *ranking system* (inverse *ranking criteria*), the `ranking_system` row is the ranking system that the criterion belongs to ([ranking system](../concepts/ranking-system.md))
