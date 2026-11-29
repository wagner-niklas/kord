---
type: table
title: game
description: PostgreSQL table game with 3 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': tables/game
'@type': Table
isPartOf: ./
page: tables/game.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://video-games/game
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/game#col-id
    '@type': Column
    name: id
    belongsToTable: tables/game
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: game.id
    evidence: [references/database-schema#game]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11317
      nullCount: 0
      distinctCount: 11317
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 44
      maxValue: 11364
    claim:
    - '@id': tables/game#col-id-description
      '@type': Claim
      statement: the unique identifier of the game
      about: tables/game#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#game-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/game#col-genre-id
    '@type': Column
    name: genre_id
    belongsToTable: tables/game
    sqlType: bigint
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: game.genre_id
    evidence: [references/database-schema#game]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11317
      nullCount: 0
      distinctCount: 12
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 12
    claim:
    - '@id': tables/game#col-genre-id-description
      '@type': Claim
      statement: the id of the game genre
      about: tables/game#col-genre-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#game-genre-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/game#col-game-name
    '@type': Column
    name: game_name
    belongsToTable: tables/game
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: game.game_name
    evidence: [references/database-schema#game]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11317
      nullCount: 0
      distinctCount: 11317
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 2002 FIFA World Cup
      maxValue: 'Zyuden Sentai Kyoryuger: Game de Gaburincho!!'
    claim:
    - '@id': tables/game#col-game-name-description
      '@type': Claim
      statement: the name of the game
      about: tables/game#col-game-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#game-game-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
foreignKey: [mappings/game-genre-id-to-genre]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 11317
claim:
- '@id': tables/game#row-meaning
  '@type': Claim
  statement: A single row represents one video game with its unique identifier, name, and genre.
  about: tables/game
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#game, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/game#table-description
  '@type': Claim
  statement: The table contains a catalog of video games, each identified by a unique id and associated with a genre via a foreign key to the genre table. The game_name column stores the display name of each game.
  about: tables/game
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#game, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `game`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one video game with its unique identifier, name, and genre.
- **table description** (candidate, hypothesized, model-proposal): The table contains a catalog of video games, each identified by a unique id and associated with a genre via a foreign key to the genre table. The game_name column stores the display name of each game.

Each row is one [game](../concepts/game.md) (candidate): A video game identified by a unique id and named by game_name. Named by `game_name`.

Rows: 11317.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 11317 | 44 | 11364 |  | the unique identifier of the game (accepted, documented, verbatim) |
| `genre_id` | bigint | FK | 0 | 12 | 1 | 12 |  | the id of the game genre (accepted, documented, verbatim) <br> refers to concept [genre](../concepts/genre.md): genre of the game (candidate); a genre is named by `genre.genre_name` |
| `game_name` | text |  | 0 | 11317 | 2002 FIFA World Cup | Zyuden Sentai Kyoryuger: Game de Gaburin… |  | the name of the game (accepted, documented, verbatim) <br> names concept [game](../concepts/game.md): name of the game (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [game.genre_id → genre.id](../mappings/game-genre-id-to-genre.md) (accepted, declared): *genre* (inverse *games*), the `genre` row is the genre of the game ([genre](../concepts/genre.md))
- [game_publisher.game_id → game.id](../mappings/game-publisher-game-id-to-game.md) (accepted, original-schema): *game* (inverse *game_publishers*), the `game` row is the game that is assigned to a publisher ([game](../concepts/game.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`game_publisher`](../tables/game-publisher.md) to [`publisher`](../tables/publisher.md); `game_publisher` rows per `game` row that has any (`game_publisher.game_id`: 1.0 on average).
