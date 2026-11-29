---
type: table
title: gender
description: PostgreSQL table gender with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': tables/gender
'@type': Table
isPartOf: ./
page: tables/gender.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://superhero/gender
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/gender#col-id
    '@type': Column
    name: id
    belongsToTable: tables/gender
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: gender.id
    evidence: [references/database-schema#gender]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 3
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/gender#col-id-description
      '@type': Claim
      statement: the unique identifier of the gender
      about: tables/gender#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#gender-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/gender#col-gender
    '@type': Column
    name: gender
    belongsToTable: tables/gender
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: gender.gender
    evidence: [references/database-schema#gender]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Female
      maxValue: N/A
      frequentValue:
      - {'@type': ValueCount, storedValue: Female, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Male, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: N/A, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/gender#col-gender-description
      '@type': Claim
      statement: the gender of the superhero
      about: tables/gender#col-gender
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#gender-gender]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 3
claim:
- '@id': tables/gender#row-meaning
  '@type': Claim
  statement: A single row represents one gender category for superheroes.
  about: tables/gender
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#gender, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/gender#table-description
  '@type': Claim
  statement: The table appears to be a lookup table listing possible gender values for superheroes, with a unique identifier for each gender. It contains three distinct gender entries, including a value for cases where gender is not applicable.
  about: tables/gender
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#gender, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `gender`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one gender category for superheroes.
- **table description** (candidate, hypothesized, model-proposal): The table appears to be a lookup table listing possible gender values for superheroes, with a unique identifier for each gender. It contains three distinct gender entries, including a value for cases where gender is not applicable.

Each row is one [gender](../concepts/gender.md) (candidate): A gender category for superheroes. Named by `gender`.

Rows: 3.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 3 | 1 | 3 | all 3 values: `1` (1), `2` (1), `3` (1) | the unique identifier of the gender (accepted, documented, verbatim) |
| `gender` | text |  | 0 | 3 | Female | N/A | all 3 values: `Female` (1), `Male` (1), `N/A` (1) | the gender of the superhero (accepted, documented, verbatim) <br> names concept [gender](../concepts/gender.md): the gender of the superhero (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [superhero.gender_id → gender.id](../mappings/superhero-gender-id-to-gender.md) (accepted, declared): *gender* (inverse *superheroes*), the `gender` row is the gender of the superhero ([gender](../concepts/gender.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`superhero`](../tables/superhero.md) to [`alignment`](../tables/alignment.md), [`colour`](../tables/colour.md), [`publisher`](../tables/publisher.md), [`race`](../tables/race.md); `superhero` rows per `gender` row that has any (`superhero.gender_id`: 250.0 on average).
