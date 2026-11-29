---
type: table
title: superpower
description: PostgreSQL table superpower with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': tables/superpower
'@type': Table
isPartOf: ./
page: tables/superpower.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://superhero/superpower
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/superpower#col-id
    '@type': Column
    name: id
    belongsToTable: tables/superpower
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: superpower.id
    evidence: [references/database-schema#superpower]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 167
      nullCount: 0
      distinctCount: 167
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 167
    claim:
    - '@id': tables/superpower#col-id-description
      '@type': Claim
      statement: the unique identifier of the superpower
      about: tables/superpower#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#superpower-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/superpower#col-power-name
    '@type': Column
    name: power_name
    belongsToTable: tables/superpower
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: superpower.power_name
    evidence: [references/database-schema#superpower]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 167
      nullCount: 0
      distinctCount: 167
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Accelerated Healing
      maxValue: Wind Control
    claim:
    - '@id': tables/superpower#col-power-name-description
      '@type': Claim
      statement: the superpower name
      about: tables/superpower#col-power-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#superpower-power-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 167
claim:
- '@id': tables/superpower#row-meaning
  '@type': Claim
  statement: A single row represents one superpower, identified by a unique id and named by power_name.
  about: tables/superpower
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#superpower, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/superpower#table-description
  '@type': Claim
  statement: The table appears to be a catalog of superpowers, each with a unique identifier and a name. It likely serves as a lookup or reference table for superpowers used elsewhere in the database.
  about: tables/superpower
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#superpower, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `superpower`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one superpower, identified by a unique id and named by power_name.
- **table description** (candidate, hypothesized, model-proposal): The table appears to be a catalog of superpowers, each with a unique identifier and a name. It likely serves as a lookup or reference table for superpowers used elsewhere in the database.

Each row is one [superpower](../concepts/superpower.md) (candidate): A superpower identified by a unique id and named by power_name. Named by `power_name`.

Rows: 167.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 167 | 1 | 167 |  | the unique identifier of the superpower (accepted, documented, verbatim) |
| `power_name` | text |  | 0 | 167 | Accelerated Healing | Wind Control |  | the superpower name (accepted, documented, verbatim) <br> names concept [superpower](../concepts/superpower.md): the superpower name (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [hero_power.power_id → superpower.id](../mappings/hero-power-power-id-to-superpower.md) (accepted, declared): *power* (inverse *heroes with this power*), the `superpower` row is the power assigned to the hero ([superpower](../concepts/superpower.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`hero_power`](../tables/hero-power.md) to [`superhero`](../tables/superhero.md); `hero_power` rows per `superpower` row that has any (`hero_power.power_id`: 34.9 on average).
