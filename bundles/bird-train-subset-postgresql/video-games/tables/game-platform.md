---
type: table
title: game_platform
description: PostgreSQL table game_platform with 4 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': tables/game-platform
'@type': Table
isPartOf: ./
page: tables/game-platform.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://video-games/game_platform
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/game-platform#col-id
    '@type': Column
    name: id
    belongsToTable: tables/game-platform
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: game_platform.id
    evidence: [references/database-schema#game-platform]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 16326
      nullCount: 0
      distinctCount: 16326
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 16326
    claim:
    - '@id': tables/game-platform#col-id-description
      '@type': Claim
      statement: the unique identifier of the record
      about: tables/game-platform#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#game-platform-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/game-platform#col-game-publisher-id
    '@type': Column
    name: game_publisher_id
    belongsToTable: tables/game-platform
    sqlType: bigint
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: game_platform.game_publisher_id
    evidence: [references/database-schema#game-platform]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 16326
      nullCount: 0
      distinctCount: 11732
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 11732
    claim:
    - '@id': tables/game-platform#col-game-publisher-id-description
      '@type': Claim
      statement: the id of the game publisher
      about: tables/game-platform#col-game-publisher-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#game-platform-game-publisher-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/game-platform#col-platform-id
    '@type': Column
    name: platform_id
    belongsToTable: tables/game-platform
    sqlType: bigint
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: game_platform.platform_id
    evidence: [references/database-schema#game-platform]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 16326
      nullCount: 0
      distinctCount: 31
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 31
    claim:
    - '@id': tables/game-platform#col-platform-id-description
      '@type': Claim
      statement: the id of the platform
      about: tables/game-platform#col-platform-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#game-platform-platform-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/game-platform#col-release-year
    '@type': Column
    name: release_year
    belongsToTable: tables/game-platform
    sqlType: bigint
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: game_platform.release_year
    evidence: [references/database-schema#game-platform]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 16326
      nullCount: 0
      distinctCount: 39
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1980
      maxValue: 2020
      frequentValue:
      - {'@type': ValueCount, storedValue: 2009, valueRowCount: 1431}
      - {'@type': ValueCount, storedValue: 2008, valueRowCount: 1428}
      - {'@type': ValueCount, storedValue: 2010, valueRowCount: 1259}
      - {'@type': ValueCount, storedValue: 2007, valueRowCount: 1202}
      - {'@type': ValueCount, storedValue: 2011, valueRowCount: 1139}
      - {'@type': ValueCount, storedValue: 2006, valueRowCount: 1008}
      - {'@type': ValueCount, storedValue: 2005, valueRowCount: 941}
      - {'@type': ValueCount, storedValue: 2002, valueRowCount: 829}
      - {'@type': ValueCount, storedValue: 2003, valueRowCount: 775}
      - {'@type': ValueCount, storedValue: 2004, valueRowCount: 763}
      frequentValuesComplete: false
    claim:
    - '@id': tables/game-platform#col-release-year-description
      '@type': Claim
      statement: the release year of the game
      about: tables/game-platform#col-release-year
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#game-platform-release-year]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
foreignKey: [mappings/game-platform-game-publisher-id-to-game-publisher, mappings/game-platform-platform-id-to-platform]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 16326
claim:
- '@id': tables/game-platform#row-meaning
  '@type': Claim
  statement: A row represents a specific release of a game (identified by its publisher) on a particular platform in a given year.
  about: tables/game-platform
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#game-platform, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/game-platform#table-description
  '@type': Claim
  statement: This table links game publishers to platforms and records the release year for each such combination. It serves as a junction table between game publishers and platforms, allowing a game to be released on multiple platforms and in different years.
  about: tables/game-platform
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#game-platform, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `game_platform`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents a specific release of a game (identified by its publisher) on a particular platform in a given year.
- **table description** (candidate, hypothesized, model-proposal): This table links game publishers to platforms and records the release year for each such combination. It serves as a junction table between game publishers and platforms, allowing a game to be released on multiple platforms and in different years.

Each row is one [game platform release](../concepts/game-platform-release.md) (candidate): A specific release of a game on a platform in a given year, identified by a unique id.

Rows: 16326.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 16326 | 1 | 16326 |  | the unique identifier of the record (accepted, documented, verbatim) |
| `game_publisher_id` | bigint | FK | 0 | 11732 | 1 | 11732 |  | the id of the game publisher (accepted, documented, verbatim) <br> refers to concept [game publisher assignment](../concepts/game-publisher-assignment.md): game publisher assignment for a specific release (candidate) |
| `platform_id` | bigint | FK | 0 | 31 | 1 | 31 |  | the id of the platform (accepted, documented, verbatim) <br> refers to concept [platform](../concepts/platform.md): platform on which the game is released (candidate); a platform is named by `platform.platform_name` |
| `release_year` | bigint |  | 0 | 39 | 1980 | 2020 | 10 most frequent of 39 values, 65% of the non-NULL rows: `2009` (1431), `2008` (1428), `2010` (1259), `2007` (1202), `2011` (1139), `2006` (1008), `2005` (941), `2002` (829), `2003` (775), `2004` (763) | the release year of the game (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [game_platform.game_publisher_id → game_publisher.id](../mappings/game-platform-game-publisher-id-to-game-publisher.md) (accepted, declared): *game publisher assignment* (inverse *game platform releases*), the `game_publisher` row is the game publisher assignment for a specific release ([game publisher assignment](../concepts/game-publisher-assignment.md))
- [game_platform.platform_id → platform.id](../mappings/game-platform-platform-id-to-platform.md) (accepted, declared): *platform* (inverse *game platform releases*), the `platform` row is the platform on which the game is released ([platform](../concepts/platform.md))
- [region_sales.game_platform_id → game_platform.id](../mappings/region-sales-game-platform-id-to-game-platform.md) (accepted, declared): *game platform release* (inverse *region sales*), the `game_platform` row is the game platform release for which sales are recorded ([game platform release](../concepts/game-platform-release.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`region_sales`](../tables/region-sales.md) to [`region`](../tables/region.md); `region_sales` rows per `game_platform` row that has any (`region_sales.game_platform_id`: 4.0 on average).
