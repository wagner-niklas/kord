---
type: table
title: seasons
description: SQLite table seasons with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/formula-1/
'@id': tables/seasons
'@type': Table
isPartOf: ./
page: tables/seasons.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://formula-1/seasons
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/seasons#col-year
    '@type': Column
    name: year
    belongsToTable: tables/seasons
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: seasons.year
    evidence: [references/database-schema#seasons]
    primaryKeyPosition: 1
    semanticRole: identifier
    altLabel: race ID
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 68
      nullCount: 0
      distinctCount: 68
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1950
      maxValue: 2017
    claim:
    - '@id': tables/seasons#col-year-description
      '@type': Claim
      statement: the unique identification number identifying the race
      about: tables/seasons#col-year
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#seasons-year]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The description ''the unique identification number identifying the race'' is attached to seasons.year, which stores season years (1950-2017), not race identifiers.'}
  - '@id': tables/seasons#col-url
    '@type': Column
    name: url
    belongsToTable: tables/seasons
    sqlType: TEXT
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: seasons.url
    evidence: [references/database-schema#seasons]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 68
      nullCount: 0
      distinctCount: 68
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: http://en.wikipedia.org/wiki/1950_Formula_One_season
      maxValue: https://en.wikipedia.org/wiki/2017_Formula_One_season
    claim:
    - '@id': tables/seasons#col-url-description
      '@type': Claim
      statement: website link of season race introduction
      about: tables/seasons#col-url
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#seasons-url]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [year]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 68
alternateKey:
- '@id': tables/seasons#key-1
  '@type': Key
  label: Declared unique key url
  keyKind: alternate
  keyColumn: [tables/seasons#col-url]
  declared: true
  evidence: [references/database-schema#seasons]
claim:
- '@id': tables/seasons#row-meaning
  '@type': Claim
  statement: A row represents a Formula One season identified by its year, with a link to its Wikipedia introduction page.
  about: tables/seasons
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#seasons, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/seasons#table-description
  '@type': Claim
  statement: The table lists Formula One seasons, one per year, from 1950 to 2017. Each season has a unique year and a unique URL pointing to the season's Wikipedia page. The table appears to serve as a reference for season-level information in the database.
  about: tables/seasons
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#seasons, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `seasons`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents a Formula One season identified by its year, with a link to its Wikipedia introduction page.
- **table description** (candidate, hypothesized, model-proposal): The table lists Formula One seasons, one per year, from 1950 to 2017. Each season has a unique year and a unique URL pointing to the season's Wikipedia page. The table appears to serve as a reference for season-level information in the database.

Each row is one [season](../concepts/season.md) (candidate): A Formula One season identified by its year, with a link to its Wikipedia introduction page.

Rows: 68.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `year` | INTEGER | PK | 0 | 68 | 1950 | 2017 |  | the unique identification number identifying the race (accepted, documented, verbatim) Note: Critic: The description 'the unique identification number identifying the race' is attached to seasons.year, which stores season years (1950-2017), not race identifiers. |
| `url` | TEXT |  | 0 | 68 | http://en.wikipedia.org/wiki/1950_Formul… | https://en.wikipedia.org/wiki/2017_Formu… |  | website link of season race introduction (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `year`: race ID

Declared unique keys: url

## Relationships

- [races.year → seasons.year](../mappings/races-year-to-seasons.md) (accepted, declared): *season* (inverse *races*), the `seasons` row is the season to which the race belongs ([season](../concepts/season.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`races`](../tables/races.md) to [`circuits`](../tables/circuits.md); `races` rows per `seasons` row that has any (`races.year`: 14.4 on average).
