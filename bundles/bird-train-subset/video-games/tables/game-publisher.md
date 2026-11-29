---
type: table
title: game_publisher
description: SQLite table game_publisher with 3 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset/video-games/
'@id': tables/game-publisher
'@type': Table
isPartOf: ./
page: tables/game-publisher.md
generated: {'@id': activities/build-bird-train-subset-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://video-games/game_publisher
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/game-publisher#col-id
    '@type': Column
    name: id
    belongsToTable: tables/game-publisher
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: game_publisher.id
    evidence: [references/database-schema#game-publisher]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11732
      nullCount: 0
      distinctCount: 11732
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 11732
    claim:
    - '@id': tables/game-publisher#col-id-description
      '@type': Claim
      statement: the unique identifier of the game publisher
      about: tables/game-publisher#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#game-publisher-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/game-publisher#col-game-id
    '@type': Column
    name: game_id
    belongsToTable: tables/game-publisher
    sqlType: INTEGER
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: game_publisher.game_id
    evidence: [references/database-schema#game-publisher]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11732
      nullCount: 0
      distinctCount: 11360
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 11364
    claim:
    - '@id': tables/game-publisher#col-game-id-description
      '@type': Claim
      statement: the id of the game
      about: tables/game-publisher#col-game-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#game-publisher-game-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/game-publisher#col-publisher-id
    '@type': Column
    name: publisher_id
    belongsToTable: tables/game-publisher
    sqlType: INTEGER
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: game_publisher.publisher_id
    evidence: [references/database-schema#game-publisher]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11732
      nullCount: 0
      distinctCount: 577
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 577
    claim:
    - '@id': tables/game-publisher#col-publisher-id-description
      '@type': Claim
      statement: the id of the publisher
      about: tables/game-publisher#col-publisher-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#game-publisher-publisher-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
foreignKey: [mappings/game-publisher-game-id-to-game, mappings/game-publisher-publisher-id-to-publisher]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 11732
claim:
- '@id': tables/game-publisher#row-meaning
  '@type': Claim
  statement: A row represents the assignment of a publisher to a game, linking a specific game to a specific publisher.
  about: tables/game-publisher
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#game-publisher, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/game-publisher#table-description
  '@type': Claim
  statement: This table appears to be a junction table that records which publisher published which game. It contains only foreign keys to the game and publisher tables, along with a unique identifier for each association. The table likely supports many-to-many relationships between games and publishers.
  about: tables/game-publisher
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#game-publisher, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `game_publisher`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents the assignment of a publisher to a game, linking a specific game to a specific publisher.
- **table description** (candidate, hypothesized, model-proposal): This table appears to be a junction table that records which publisher published which game. It contains only foreign keys to the game and publisher tables, along with a unique identifier for each association. The table likely supports many-to-many relationships between games and publishers.

Each row is one [game publisher assignment](../concepts/game-publisher-assignment.md) (candidate): An assignment of a publisher to a game, identified by a unique id.

Rows: 11732.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | INTEGER | PK | 0 | 11732 | 1 | 11732 |  | the unique identifier of the game publisher (accepted, documented, verbatim) |
| `game_id` | INTEGER | FK | 0 | 11360 | 1 | 11364 |  | the id of the game (accepted, documented, verbatim) <br> refers to concept [game](../concepts/game.md): game that is assigned to a publisher (candidate); a game is named by `game.game_name` |
| `publisher_id` | INTEGER | FK | 0 | 577 | 1 | 577 |  | the id of the publisher (accepted, documented, verbatim) <br> refers to concept [publisher](../concepts/publisher.md): publisher assigned to a game (candidate); a publisher is named by `publisher.publisher_name` |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [game_platform.game_publisher_id → game_publisher.id](../mappings/game-platform-game-publisher-id-to-game-publisher.md) (accepted, declared): *game publisher assignment* (inverse *game platform releases*), the `game_publisher` row is the game publisher assignment for a specific release ([game publisher assignment](../concepts/game-publisher-assignment.md))
- [game_publisher.game_id → game.id](../mappings/game-publisher-game-id-to-game.md) (accepted, declared): *game* (inverse *game_publishers*), the `game` row is the game that is assigned to a publisher ([game](../concepts/game.md))
- [game_publisher.publisher_id → publisher.id](../mappings/game-publisher-publisher-id-to-publisher.md) (accepted, declared): *publisher* (inverse *game_publishers*), the `publisher` row is the publisher assigned to a game ([publisher](../concepts/publisher.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`game_platform`](../tables/game-platform.md) to [`platform`](../tables/platform.md); `game_platform` rows per `game_publisher` row that has any (`game_platform.game_publisher_id`: 1.4 on average).
