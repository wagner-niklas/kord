---
type: table
title: country
description: PostgreSQL table country with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': tables/country
'@type': Table
isPartOf: ./
page: tables/country.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://european-football-2/country
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/country#col-id
    '@type': Column
    name: id
    belongsToTable: tables/country
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: country.id
    evidence: [references/database-schema#country]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11
      nullCount: 0
      distinctCount: 11
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 24558
    claim:
    - '@id': tables/country#col-id-description
      '@type': Claim
      statement: the unique id for countries
      about: tables/country#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#country-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/country#col-name
    '@type': Column
    name: name
    belongsToTable: tables/country
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: country.name
    evidence: [references/database-schema#country]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 11
      nullCount: 0
      distinctCount: 11
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Belgium
      maxValue: Switzerland
    claim:
    - '@id': tables/country#col-name-description
      '@type': Claim
      statement: country name
      about: tables/country#col-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#country-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 11
alternateKey:
- '@id': tables/country#key-1
  '@type': Key
  label: Declared unique key name
  keyKind: alternate
  keyColumn: [tables/country#col-name]
  declared: true
  evidence: [references/database-schema#country]
claim:
- '@id': tables/country#row-meaning
  '@type': Claim
  statement: A single row represents one country participating in the European football database.
  about: tables/country
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#country, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/country#table-description
  '@type': Claim
  statement: The table lists countries, each with a unique identifier and a unique name. It appears to be a small reference table of European countries.
  about: tables/country
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#country, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `country`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one country participating in the European football database.
- **table description** (candidate, hypothesized, model-proposal): The table lists countries, each with a unique identifier and a unique name. It appears to be a small reference table of European countries.

Each row is one [country](../concepts/country.md) (candidate): A country participating in the European football database, identified by its unique id and name. Named by `name`.

Rows: 11.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 11 | 1 | 24558 |  | the unique id for countries (accepted, documented, verbatim) |
| `name` | text |  | 0 | 11 | Belgium | Switzerland |  | country name (accepted, documented, verbatim) <br> names concept [country](../concepts/country.md): name of the country (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

Declared unique keys: name

## Relationships

- [league.country_id → country.id](../mappings/league-country-id-to-country.md) (accepted, original-schema): *country* (inverse *leagues*), the `country` row is the country of the league ([country](../concepts/country.md))
- [match.country_id → country.id](../mappings/match-country-id-to-country.md) (accepted, original-schema): *country* (inverse *matches*), the `country` row is the country where the match took place ([country](../concepts/country.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`match`](../tables/match.md) to [`league`](../tables/league.md), [`player`](../tables/player.md), [`team`](../tables/team.md); `match` rows per `country` row that has any (`match.country_id`: 2361.7 on average).
