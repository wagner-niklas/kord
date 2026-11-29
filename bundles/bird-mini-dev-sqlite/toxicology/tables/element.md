---
type: table
title: element
description: SQLite table element with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-sqlite/toxicology/
'@id': tables/element
'@type': Table
isPartOf: ./
page: tables/element.md
generated: {'@id': activities/build-bird-mini-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://toxicology/element
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/element#col-element-id
    '@type': Column
    name: element_id
    belongsToTable: tables/element
    sqlType: TEXT
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: element.element_id
    evidence: [references/database-schema#element]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 0
      nullCount: 0
      distinctCount: 0
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
    claim:
    - '@id': tables/element#col-element-id-description
      '@type': Claim
      statement: A unique identifier for an element, likely a code or abbreviation.
      about: tables/element#col-element-id
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#element, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/element#col-element-name
    '@type': Column
    name: element_name
    belongsToTable: tables/element
    sqlType: TEXT
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: element.element_name
    evidence: [references/database-schema#element]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 0
      nullCount: 0
      distinctCount: 0
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
    claim:
    - '@id': tables/element#col-element-name-description
      '@type': Claim
      statement: The name of the element.
      about: tables/element#col-element-name
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#element, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [element_id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 0
claim:
- '@id': tables/element#row-meaning
  '@type': Claim
  statement: A single row represents one chemical element identified by a unique element_id and its name.
  about: tables/element
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#element, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/element#table-description
  '@type': Claim
  statement: The table appears to store a list of chemical elements, each with a unique identifier and a name. It is a small reference table with no documented relationships to other tables.
  about: tables/element
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#element, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `element`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one chemical element identified by a unique element_id and its name.
- **table description** (candidate, hypothesized, model-proposal): The table appears to store a list of chemical elements, each with a unique identifier and a name. It is a small reference table with no documented relationships to other tables.

Each row is one [chemical element](../concepts/chemical-element.md) (candidate): A chemical element is a substance identified by a unique element identifier and a name.

Rows: 0.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `element_id` | TEXT | PK | 0 | 0 |  |  |  | A unique identifier for an element, likely a code or abbreviation. (candidate, hypothesized, model-proposal) |
| `element_name` | TEXT |  | 0 | 0 |  |  |  | The name of the element. (candidate, hypothesized, model-proposal) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.
