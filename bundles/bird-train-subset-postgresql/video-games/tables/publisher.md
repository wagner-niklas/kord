---
type: table
title: publisher
description: PostgreSQL table publisher with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': tables/publisher
'@type': Table
isPartOf: ./
page: tables/publisher.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://video-games/publisher
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/publisher#col-id
    '@type': Column
    name: id
    belongsToTable: tables/publisher
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: publisher.id
    evidence: [references/database-schema#publisher]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 577
      nullCount: 0
      distinctCount: 577
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 577
    claim:
    - '@id': tables/publisher#col-id-description
      '@type': Claim
      statement: the unique identifier of the game publisher
      about: tables/publisher#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#publisher-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/publisher#col-publisher-name
    '@type': Column
    name: publisher_name
    belongsToTable: tables/publisher
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: publisher.publisher_name
    evidence: [references/database-schema#publisher]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 577
      nullCount: 0
      distinctCount: 577
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 10TACLE Studios
      maxValue: Zushi Games
    claim:
    - '@id': tables/publisher#col-publisher-name-description
      '@type': Claim
      statement: the name of the publisher
      about: tables/publisher#col-publisher-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#publisher-publisher-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 577
claim:
- '@id': tables/publisher#row-meaning
  '@type': Claim
  statement: A single row represents one game publisher, identified by a unique integer id and a publisher name.
  about: tables/publisher
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#publisher, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/publisher#table-description
  '@type': Claim
  statement: The table appears to be a lookup or dimension table listing game publishers. Each publisher has a unique identifier and a name. The table likely serves as a reference for publisher information used elsewhere in the database.
  about: tables/publisher
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#publisher, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `publisher`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one game publisher, identified by a unique integer id and a publisher name.
- **table description** (candidate, hypothesized, model-proposal): The table appears to be a lookup or dimension table listing game publishers. Each publisher has a unique identifier and a name. The table likely serves as a reference for publisher information used elsewhere in the database.

Each row is one [publisher](../concepts/publisher.md) (candidate): A game publisher identified by a unique id and named by publisher_name. Named by `publisher_name`.

Rows: 577.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 577 | 1 | 577 |  | the unique identifier of the game publisher (accepted, documented, verbatim) |
| `publisher_name` | text |  | 0 | 577 | 10TACLE Studios | Zushi Games |  | the name of the publisher (accepted, documented, verbatim) <br> names concept [publisher](../concepts/publisher.md): name of the publisher (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [game_publisher.publisher_id → publisher.id](../mappings/game-publisher-publisher-id-to-publisher.md) (accepted, declared): *publisher* (inverse *game_publishers*), the `publisher` row is the publisher assigned to a game ([publisher](../concepts/publisher.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`game_publisher`](../tables/game-publisher.md) to [`game`](../tables/game.md); `game_publisher` rows per `publisher` row that has any (`game_publisher.publisher_id`: 20.3 on average).
