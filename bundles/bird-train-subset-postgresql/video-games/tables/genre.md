---
type: table
title: genre
description: PostgreSQL table genre with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': tables/genre
'@type': Table
isPartOf: ./
page: tables/genre.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://video-games/genre
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/genre#col-id
    '@type': Column
    name: id
    belongsToTable: tables/genre
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: genre.id
    evidence: [references/database-schema#genre]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 12
      nullCount: 0
      distinctCount: 12
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 12
    claim:
    - '@id': tables/genre#col-id-description
      '@type': Claim
      statement: the unique identifier of the game genre
      about: tables/genre#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#genre-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/genre#col-genre-name
    '@type': Column
    name: genre_name
    belongsToTable: tables/genre
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: genre.genre_name
    evidence: [references/database-schema#genre]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 12
      nullCount: 0
      distinctCount: 12
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Action
      maxValue: Strategy
    claim:
    - '@id': tables/genre#col-genre-name-description
      '@type': Claim
      statement: the game genre
      about: tables/genre#col-genre-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#genre-genre-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 12
claim:
- '@id': tables/genre#row-meaning
  '@type': Claim
  statement: A single row represents one game genre, identified by its unique id and named by genre_name.
  about: tables/genre
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#genre, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/genre#table-description
  '@type': Claim
  statement: The table appears to be a lookup table that lists distinct game genres. Each genre has a unique identifier and a text name. The documented description for genre_name indicates that the genre refers to the category or type of game, such as action, adventure, strategy, or role-playing.
  about: tables/genre
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#genre, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `genre`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one game genre, identified by its unique id and named by genre_name.
- **table description** (candidate, hypothesized, model-proposal): The table appears to be a lookup table that lists distinct game genres. Each genre has a unique identifier and a text name. The documented description for genre_name indicates that the genre refers to the category or type of game, such as action, adventure, strategy, or role-playing.

Each row is one [genre](../concepts/genre.md) (candidate): A game genre identified by a unique id and named by genre_name. Named by `genre_name`.

Rows: 12.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 12 | 1 | 12 |  | the unique identifier of the game genre (accepted, documented, verbatim) |
| `genre_name` | text |  | 0 | 12 | Action | Strategy |  | the game genre (accepted, documented, verbatim) <br> documented codes: `Action`; `Adventure`; `Strategy`; `Role-Playing` (candidate) (meaning disputed, see the values page) ([codes with quotes](../values/genre-col-genre-name.md)) <br> names concept [genre](../concepts/genre.md): name of the genre (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [game.genre_id → genre.id](../mappings/game-genre-id-to-genre.md) (accepted, declared): *genre* (inverse *games*), the `genre` row is the genre of the game ([genre](../concepts/genre.md))

## Values and rules

- Values: [Codes of genre.genre_name](../values/genre-col-genre-name.md)
