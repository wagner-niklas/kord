---
type: table
title: attribute
description: PostgreSQL table attribute with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': tables/attribute
'@type': Table
isPartOf: ./
page: tables/attribute.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://superhero/attribute
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/attribute#col-id
    '@type': Column
    name: id
    belongsToTable: tables/attribute
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: attribute.id
    evidence: [references/database-schema#attribute]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 6
      nullCount: 0
      distinctCount: 6
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 6
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/attribute#col-id-description
      '@type': Claim
      statement: the unique identifier of the attribute
      about: tables/attribute#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#attribute-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/attribute#col-attribute-name
    '@type': Column
    name: attribute_name
    belongsToTable: tables/attribute
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: attribute.attribute_name
    evidence: [references/database-schema#attribute]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 6
      nullCount: 0
      distinctCount: 6
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Combat
      maxValue: Strength
      frequentValue:
      - {'@type': ValueCount, storedValue: Combat, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Durability, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Intelligence, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Power, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Speed, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Strength, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/attribute#col-attribute-name-description
      '@type': Claim
      statement: the attribute
      about: tables/attribute#col-attribute-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#attribute-attribute-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 6
claim:
- '@id': tables/attribute#row-meaning
  '@type': Claim
  statement: A row represents one superhero attribute, such as Intelligence or Strength.
  about: tables/attribute
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#attribute, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/attribute#table-description
  '@type': Claim
  statement: The table lists distinct superhero attributes, each identified by a unique id and a name. It appears to be a lookup or reference table for attribute types used elsewhere in the database.
  about: tables/attribute
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#attribute, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `attribute`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents one superhero attribute, such as Intelligence or Strength.
- **table description** (candidate, hypothesized, model-proposal): The table lists distinct superhero attributes, each identified by a unique id and a name. It appears to be a lookup or reference table for attribute types used elsewhere in the database.

Each row is one [attribute](../concepts/attribute.md) (candidate): A superhero attribute such as Intelligence or Strength. Named by `attribute_name`.

Rows: 6.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 6 | 1 | 6 | all 6 values: `1` (1), `2` (1), `3` (1), `4` (1), `5` (1), `6` (1) | the unique identifier of the attribute (accepted, documented, verbatim) |
| `attribute_name` | text |  | 0 | 6 | Combat | Strength | all 6 values: `Combat` (1), `Durability` (1), `Intelligence` (1), `Power` (1), `Speed` (1), `Strength` (1) | the attribute (accepted, documented, verbatim) <br> names concept [attribute](../concepts/attribute.md): the attribute (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [hero_attribute.attribute_id → attribute.id](../mappings/hero-attribute-attribute-id-to-attribute.md) (accepted, declared): *attribute* (inverse *hero attribute values*), the `attribute` row is the attribute whose value is recorded for the hero ([attribute](../concepts/attribute.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`hero_attribute`](../tables/hero-attribute.md) to [`superhero`](../tables/superhero.md); `hero_attribute` rows per `attribute` row that has any (`hero_attribute.attribute_id`: 623.0 on average).
