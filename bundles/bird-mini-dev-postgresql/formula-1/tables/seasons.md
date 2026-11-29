---
type: table
title: seasons
description: PostgreSQL table seasons with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': tables/seasons
'@type': Table
isPartOf: ./
page: tables/seasons.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://formula-1/seasons
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/seasons#col-year
    '@type': Column
    name: year
    belongsToTable: tables/seasons
    sqlType: bigint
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
      profileTemplate: kordp:column-profile-postgresql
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
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The description ''the unique identification number identifying the race'' is attached to seasons.year, which identifies a season, not a race.'}
  - '@id': tables/seasons#col-url
    '@type': Column
    name: url
    belongsToTable: tables/seasons
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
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
      profileTemplate: kordp:column-profile-postgresql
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
  statement: A row represents a Formula One season, identified by its year and a link to its Wikipedia introduction page.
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
  statement: The table lists Formula One seasons, one row per year, with a unique year as primary key and a unique URL pointing to the season's Wikipedia page. The data covers a range of years from 1950 to 2017, with each year appearing exactly once.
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

- **row meaning** (candidate, hypothesized, model-proposal): A row represents a Formula One season, identified by its year and a link to its Wikipedia introduction page.
- **table description** (candidate, hypothesized, model-proposal): The table lists Formula One seasons, one row per year, with a unique year as primary key and a unique URL pointing to the season's Wikipedia page. The data covers a range of years from 1950 to 2017, with each year appearing exactly once.

Each row is one [season](../concepts/season.md) (candidate): A Formula One season identified by its year and a link to its Wikipedia introduction page.

Rows: 68.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `year` | bigint | PK | 0 | 68 | 1950 | 2017 |  | the unique identification number identifying the race (accepted, documented, verbatim) Note: Critic: The description 'the unique identification number identifying the race' is attached to seasons.year, which identifies a season, not a race. |
| `url` | text |  | 0 | 68 | http://en.wikipedia.org/wiki/1950_Formul… | https://en.wikipedia.org/wiki/2017_Formu… |  | website link of season race introduction (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `year`: race ID

Declared unique keys: url

## Relationships

- [races.year → seasons.year](../mappings/races-year-to-seasons.md) (accepted, declared): *season* (inverse *races*), the `seasons` row is the season in which the race took place ([season](../concepts/season.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`races`](../tables/races.md) to [`circuits`](../tables/circuits.md); `races` rows per `seasons` row that has any (`races.year`: 14.0 on average).
