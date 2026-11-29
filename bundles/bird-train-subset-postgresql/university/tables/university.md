---
type: table
title: university
description: PostgreSQL table university with 3 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/university/
'@id': tables/university
'@type': Table
isPartOf: ./
page: tables/university.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://university/university
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/university#col-id
    '@type': Column
    name: id
    belongsToTable: tables/university
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: university.id
    evidence: [references/database-schema#university]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1247
      nullCount: 0
      distinctCount: 1247
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 1247
    claim:
    - '@id': tables/university#col-id-description
      '@type': Claim
      statement: unique id number identifying university
      about: tables/university#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#university-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/university#col-country-id
    '@type': Column
    name: country_id
    belongsToTable: tables/university
    sqlType: bigint
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: university.country_id
    evidence: [references/database-schema#university]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1247
      nullCount: 0
      distinctCount: 74
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 74
    claim:
    - '@id': tables/university#col-country-id-description
      '@type': Claim
      statement: the country where the university locates
      about: tables/university#col-country-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#university-country-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage states ''data format: text'' but the column is declared INTEGER and stored values are integers; the description is fine but the format claim is wrong.'}
  - '@id': tables/university#col-university-name
    '@type': Column
    name: university_name
    belongsToTable: tables/university
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: university.university_name
    evidence: [references/database-schema#university]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1247
      nullCount: 0
      distinctCount: 1247
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Aalborg University
      maxValue: Zhengzhou University
    claim:
    - '@id': tables/university#col-university-name-description
      '@type': Claim
      statement: name of the university
      about: tables/university#col-university-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#university-university-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
foreignKey: [mappings/university-country-id-to-country]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 1247
claim:
- '@id': tables/university#row-meaning
  '@type': Claim
  statement: Each row represents a university with a unique identifier, its country, and its name.
  about: tables/university
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#university, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/university#table-description
  '@type': Claim
  statement: The table lists universities and associates each with a country via a foreign key to the country table. It contains basic identifying information for each university.
  about: tables/university
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#university, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `university`

- **row meaning** (candidate, hypothesized, model-proposal): Each row represents a university with a unique identifier, its country, and its name.
- **table description** (candidate, hypothesized, model-proposal): The table lists universities and associates each with a country via a foreign key to the country table. It contains basic identifying information for each university.

Each row is one [university](../concepts/university.md) (candidate): A university is identified by a unique id, has a name, and is located in a country; it has annual statistics and ranking scores. Named by `university_name`.

Rows: 1247.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 1247 | 1 | 1247 |  | unique id number identifying university (accepted, documented, verbatim) |
| `country_id` | bigint | FK | 0 | 74 | 1 | 74 |  | the country where the university locates (accepted, documented, verbatim) Note: Critic: The passage states 'data format: text' but the column is declared INTEGER and stored values are integers; the description is fine but the format claim is wrong. <br> refers to concept [country](../concepts/country.md): country where the university is located (candidate); a country is named by `country.country_name` |
| `university_name` | text |  | 0 | 1247 | Aalborg University | Zhengzhou University |  | name of the university (accepted, documented, verbatim) <br> names concept [university](../concepts/university.md): name of the university (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [university.country_id → country.id](../mappings/university-country-id-to-country.md) (accepted, declared): *country* (inverse *universities*), the `country` row is the country where the university is located ([country](../concepts/country.md))
- [university_ranking_year.university_id → university.id](../mappings/university-ranking-year-university-id-to-university.md) (accepted, declared): *university* (inverse *ranking scores*), the `university` row is the university that received a ranking score in a given year ([university](../concepts/university.md))
- [university_year.university_id → university.id](../mappings/university-year-university-id-to-university.md) (accepted, declared): *university* (inverse *annual statistics*), the `university` row is the university to which the annual statistics apply ([university](../concepts/university.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`university_ranking_year`](../tables/university-ranking-year.md) to [`ranking_criteria`](../tables/ranking-criteria.md); `university_ranking_year` rows per `university` row that has any (`university_ranking_year.university_id`: 27.8 on average).
