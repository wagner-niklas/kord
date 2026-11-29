---
type: table
title: alignment
description: PostgreSQL table alignment with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': tables/alignment
'@type': Table
isPartOf: ./
page: tables/alignment.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://superhero/alignment
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/alignment#col-id
    '@type': Column
    name: id
    belongsToTable: tables/alignment
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: alignment.id
    evidence: [references/database-schema#alignment]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 4
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 4
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/alignment#col-id-description
      '@type': Claim
      statement: the unique identifier of the alignment
      about: tables/alignment#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#alignment-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/alignment#col-alignment
    '@type': Column
    name: alignment
    belongsToTable: tables/alignment
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: alignment.alignment
    evidence: [references/database-schema#alignment]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 4
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Bad
      maxValue: Neutral
      frequentValue:
      - {'@type': ValueCount, storedValue: Bad, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Good, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: N/A, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Neutral, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/alignment#col-alignment-description
      '@type': Claim
      statement: the alignment of the superhero
      about: tables/alignment#col-alignment
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#alignment-alignment]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 4
claim:
- '@id': tables/alignment#row-meaning
  '@type': Claim
  statement: A single row represents one alignment category for a superhero, identified by a unique id and a text label.
  about: tables/alignment
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#alignment, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/alignment#table-description
  '@type': Claim
  statement: The alignment table appears to be a lookup table that lists possible moral or ethical alignments for superheroes, such as Good, Bad, Neutral, and N/A. Each row pairs a unique identifier with a text alignment value. The table likely serves as a reference for other tables that store superhero alignment information.
  about: tables/alignment
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#alignment, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `alignment`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one alignment category for a superhero, identified by a unique id and a text label.
- **table description** (candidate, hypothesized, model-proposal): The alignment table appears to be a lookup table that lists possible moral or ethical alignments for superheroes, such as Good, Bad, Neutral, and N/A. Each row pairs a unique identifier with a text alignment value. The table likely serves as a reference for other tables that store superhero alignment information.

Each row is one [alignment](../concepts/alignment.md) (candidate): An alignment category for a superhero, identified by a unique id and a text label. Named by `alignment`.

Rows: 4.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 4 | 1 | 4 | all 4 values: `1` (1), `2` (1), `3` (1), `4` (1) | the unique identifier of the alignment (accepted, documented, verbatim) |
| `alignment` | text |  | 0 | 4 | Bad | Neutral | all 4 values: `Bad` (1), `Good` (1), `N/A` (1), `Neutral` (1) | the alignment of the superhero (accepted, documented, verbatim) <br> documented codes: `Good` = These superheroes are typically kind, selfless, and dedicated to protecting others and upholding justice.; `Neutral` = These superheroes may not always prioritize the greater good, but they are not necessarily evil either. They may act in their own self-interest or make decisions based on their own moral code.; `Bad` = These superheroes are typically selfish, manipulative, and willing to harm others in pursuit of their own goals. ([codes with quotes](../values/alignment-col-alignment.md)) <br> names concept [alignment](../concepts/alignment.md): the alignment of the superhero (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [superhero.alignment_id → alignment.id](../mappings/superhero-alignment-id-to-alignment.md) (accepted, declared): *alignment* (inverse *superheroes*), the `alignment` row is the alignment of the superhero ([alignment](../concepts/alignment.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`superhero`](../tables/superhero.md) to [`colour`](../tables/colour.md), [`gender`](../tables/gender.md), [`publisher`](../tables/publisher.md), [`race`](../tables/race.md); `superhero` rows per `alignment` row that has any (`superhero.alignment_id`: 248.0 on average).

## Values and rules

- Values: [Codes of alignment.alignment](../values/alignment-col-alignment.md)
