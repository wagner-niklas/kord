---
type: table
title: country
description: PostgreSQL table country with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/university/
'@id': tables/country
'@type': Table
isPartOf: ./
page: tables/country.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://university/country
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
      populationSize: 74
      nullCount: 0
      distinctCount: 74
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 74
    claim:
    - '@id': tables/country#col-id-description
      '@type': Claim
      statement: unique id number identifying country
      about: tables/country#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#country-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/country#col-country-name
    '@type': Column
    name: country_name
    belongsToTable: tables/country
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: country.country_name
    evidence: [references/database-schema#country]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 74
      nullCount: 0
      distinctCount: 74
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Argentina
      maxValue: Uruguay
    claim:
    - '@id': tables/country#col-country-name-description
      '@type': Claim
      statement: the name of the country
      about: tables/country#col-country-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#country-country-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 74
claim:
- '@id': tables/country#row-meaning
  '@type': Claim
  statement: A single row represents one country, identified by a unique id and its name.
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
  statement: The table appears to be a lookup table of countries, each with a unique identifier and a country name. It likely serves as a reference for other tables that need to associate records with a country.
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

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one country, identified by a unique id and its name.
- **table description** (candidate, hypothesized, model-proposal): The table appears to be a lookup table of countries, each with a unique identifier and a country name. It likely serves as a reference for other tables that need to associate records with a country.

Each row is one [country](../concepts/country.md) (candidate): A country is identified by a unique id and has a name; universities are located in a country. Named by `country_name`.

Rows: 74.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 74 | 1 | 74 |  | unique id number identifying country (accepted, documented, verbatim) |
| `country_name` | text |  | 0 | 74 | Argentina | Uruguay |  | the name of the country (accepted, documented, verbatim) <br> names concept [country](../concepts/country.md): name of the country (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [university.country_id → country.id](../mappings/university-country-id-to-country.md) (accepted, declared): *country* (inverse *universities*), the `country` row is the country where the university is located ([country](../concepts/country.md))
