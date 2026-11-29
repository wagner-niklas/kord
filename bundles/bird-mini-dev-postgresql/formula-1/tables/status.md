---
type: table
title: status
description: PostgreSQL table status with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': tables/status
'@type': Table
isPartOf: ./
page: tables/status.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://formula-1/status
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/status#col-statusid
    '@type': Column
    name: statusid
    belongsToTable: tables/status
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: status.statusid
    evidence: [references/database-schema#status]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 134
      nullCount: 0
      distinctCount: 134
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 136
    claim:
    - '@id': tables/status#col-statusid-description
      '@type': Claim
      statement: the unique identification number identifying status
      about: tables/status#col-statusid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#status-statusid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/status#col-status
    '@type': Column
    name: status
    belongsToTable: tables/status
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: status.status
    evidence: [references/database-schema#status]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 134
      nullCount: 0
      distinctCount: 134
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 107% Rule
      maxValue: Withdrew
    claim:
    - '@id': tables/status#col-status-description
      '@type': Claim
      statement: full name of status
      about: tables/status#col-status
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#status-status]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [statusid]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 134
claim:
- '@id': tables/status#row-meaning
  '@type': Claim
  statement: A single row represents a distinct status that can be assigned to a race result or event.
  about: tables/status
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#status, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/status#table-description
  '@type': Claim
  statement: The table contains a list of statuses, each identified by a unique status ID and described by a full status name. It appears to be a lookup or reference table for statuses used elsewhere in the database.
  about: tables/status
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#status, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `status`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents a distinct status that can be assigned to a race result or event.
- **table description** (candidate, hypothesized, model-proposal): The table contains a list of statuses, each identified by a unique status ID and described by a full status name. It appears to be a lookup or reference table for statuses used elsewhere in the database.

Each row is one [status](../concepts/status.md) (candidate): A distinct status that can be assigned to a race result or event, identified by statusId and described by its full name. Named by `status`.

Rows: 134.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `statusid` | bigint | PK | 0 | 134 | 1 | 136 |  | the unique identification number identifying status (accepted, documented, verbatim) |
| `status` | text |  | 0 | 134 | 107% Rule | Withdrew |  | full name of status (accepted, documented, verbatim) <br> names concept [status](../concepts/status.md): full name of the status (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [results.statusid → status.statusid](../mappings/results-statusid-to-status.md) (accepted, declared): *status* (inverse *results*), the `status` row is the status of the race result ([status](../concepts/status.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`results`](../tables/results.md) to [`constructors`](../tables/constructors.md), [`drivers`](../tables/drivers.md), [`races`](../tables/races.md); `results` rows per `status` row that has any (`results.statusid`: 176.9 on average).
