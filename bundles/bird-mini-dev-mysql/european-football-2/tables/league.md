---
type: table
title: League
description: MySQL table League with 3 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/european-football-2/
'@id': tables/league
'@type': Table
isPartOf: ./
page: tables/league.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: mysql://european-football-2/League
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/league#col-id
    '@type': Column
    name: id
    belongsToTable: tables/league
    sqlType: int
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: League.id
    evidence: [references/database-schema#league]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11
      nullCount: 0
      distinctCount: 11
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 1
      maxValue: 24558
    claim:
    - '@id': tables/league#col-id-description
      '@type': Claim
      statement: the unique id for leagues
      about: tables/league#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#league-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/league#col-country-id
    '@type': Column
    name: country_id
    belongsToTable: tables/league
    sqlType: int
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: League.country_id
    evidence: [references/database-schema#league]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11
      nullCount: 0
      distinctCount: 11
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 1
      maxValue: 24558
    claim:
    - '@id': tables/league#col-country-id-description
      '@type': Claim
      statement: the unique id for countries
      about: tables/league#col-country-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#league-country-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/league#col-name
    '@type': Column
    name: name
    belongsToTable: tables/league
    sqlType: varchar(256)
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: League.name
    evidence: [references/database-schema#league]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11
      nullCount: 0
      distinctCount: 11
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Belgium Jupiler League
      maxValue: Switzerland Super League
    claim:
    - '@id': tables/league#col-name-description
      '@type': Claim
      statement: league name
      about: tables/league#col-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#league-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
foreignKey: [mappings/league-country-id-to-country]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 11
alternateKey:
- '@id': tables/league#key-1
  '@type': Key
  label: Declared unique key name
  keyKind: alternate
  keyColumn: [tables/league#col-name]
  declared: true
  evidence: [references/database-schema#league]
claim:
- '@id': tables/league#row-meaning
  '@type': Claim
  statement: A row represents a single football league, identified by a unique id and associated with a country.
  about: tables/league
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#league, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/league#table-description
  '@type': Claim
  statement: The League table stores information about football leagues, including a unique identifier, the country to which the league belongs, and the league's name. Each league is uniquely named and linked to a country via a foreign key.
  about: tables/league
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#league, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `League`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents a single football league, identified by a unique id and associated with a country.
- **table description** (candidate, hypothesized, model-proposal): The League table stores information about football leagues, including a unique identifier, the country to which the league belongs, and the league's name. Each league is uniquely named and linked to a country via a foreign key.

Each row is one [league](../concepts/league.md) (candidate): A football league, identified by a unique id and associated with a country. Named by `name`.

Rows: 11.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | int | PK | 0 | 11 | 1 | 24558 |  | the unique id for leagues (accepted, documented, verbatim) |
| `country_id` | int | FK | 0 | 11 | 1 | 24558 |  | the unique id for countries (accepted, documented, verbatim) <br> refers to concept [country](../concepts/country.md): country of the league (candidate); a country is named by `Country.name` |
| `name` | varchar(256) |  | 0 | 11 | Belgium Jupiler League | Switzerland Super League |  | league name (accepted, documented, verbatim) <br> names concept [league](../concepts/league.md): name of the league (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

Declared unique keys: name

## Relationships

- [League.country_id → Country.id](../mappings/league-country-id-to-country.md) (accepted, declared): *country* (inverse *leagues*), the `Country` row is the country of the league ([country](../concepts/country.md))
- [Match.league_id → League.id](../mappings/match-league-id-to-league.md) (accepted, original-schema): *league* (inverse *matches*), the `League` row is the league in which the match was played ([league](../concepts/league.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`Match`](../tables/match.md) to [`Country`](../tables/country.md), [`Player`](../tables/player.md), [`Team`](../tables/team.md); `Match` rows per `League` row that has any (`Match.league_id`: 2361.7 on average).
