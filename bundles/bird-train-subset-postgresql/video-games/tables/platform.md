---
type: table
title: platform
description: PostgreSQL table platform with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': tables/platform
'@type': Table
isPartOf: ./
page: tables/platform.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://video-games/platform
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/platform#col-id
    '@type': Column
    name: id
    belongsToTable: tables/platform
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: platform.id
    evidence: [references/database-schema#platform]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 31
      nullCount: 0
      distinctCount: 31
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 31
    claim:
    - '@id': tables/platform#col-id-description
      '@type': Claim
      statement: the unique identifier of the game platform
      about: tables/platform#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#platform-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/platform#col-platform-name
    '@type': Column
    name: platform_name
    belongsToTable: tables/platform
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: platform.platform_name
    evidence: [references/database-schema#platform]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 31
      nullCount: 0
      distinctCount: 31
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '2600'
      maxValue: XOne
    claim:
    - '@id': tables/platform#col-platform-name-description
      '@type': Claim
      statement: the name of the platform
      about: tables/platform#col-platform-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#platform-platform-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 31
claim:
- '@id': tables/platform#row-meaning
  '@type': Claim
  statement: A single row represents one game platform, identified by a unique integer id and a platform name.
  about: tables/platform
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#platform, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/platform#table-description
  '@type': Claim
  statement: The table lists distinct game platforms, each with a unique identifier and a name. It appears to be a reference table used to categorize games by the platform on which they are played.
  about: tables/platform
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#platform, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `platform`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one game platform, identified by a unique integer id and a platform name.
- **table description** (candidate, hypothesized, model-proposal): The table lists distinct game platforms, each with a unique identifier and a name. It appears to be a reference table used to categorize games by the platform on which they are played.

Each row is one [platform](../concepts/platform.md) (candidate): A game platform identified by a unique id and named by platform_name. Named by `platform_name`.

Rows: 31.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 31 | 1 | 31 |  | the unique identifier of the game platform (accepted, documented, verbatim) |
| `platform_name` | text |  | 0 | 31 | 2600 | XOne |  | the name of the platform (accepted, documented, verbatim) <br> names concept [platform](../concepts/platform.md): name of the platform (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [game_platform.platform_id → platform.id](../mappings/game-platform-platform-id-to-platform.md) (accepted, declared): *platform* (inverse *game platform releases*), the `platform` row is the platform on which the game is released ([platform](../concepts/platform.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`game_platform`](../tables/game-platform.md) to [`game_publisher`](../tables/game-publisher.md); `game_platform` rows per `platform` row that has any (`game_platform.platform_id`: 526.6 on average).
