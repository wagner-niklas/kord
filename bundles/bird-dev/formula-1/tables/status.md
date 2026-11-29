---
type: table
title: status
description: SQLite table status with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/formula-1/
'@id': tables/status
'@type': Table
isPartOf: ./
page: tables/status.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://formula-1/status
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/status#col-statusid
    '@type': Column
    name: statusId
    belongsToTable: tables/status
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: false
    datatype: xsd:integer
    label: status.statusId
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
      profileTemplate: kordp:column-profile-sqlite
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
    sqlType: TEXT
    position: 2
    required: true
    declaredNotNull: true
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
      profileTemplate: kordp:column-profile-sqlite
      minValue: +1 Lap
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
  primaryKey: [statusId]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 134
claim:
- '@id': tables/status#row-meaning
  '@type': Claim
  statement: A single row represents a distinct race result status, identified by a unique status ID and described by its full name.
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
  statement: The table appears to be a lookup or reference table that enumerates possible statuses for race results, such as 'Finished', 'Disqualified', 'Accident', 'Collision', and 'Engine'. Each status has a unique identifier and a text name. The table likely serves as a dimension for other tables that reference status IDs.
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

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents a distinct race result status, identified by a unique status ID and described by its full name.
- **table description** (candidate, hypothesized, model-proposal): The table appears to be a lookup or reference table that enumerates possible statuses for race results, such as 'Finished', 'Disqualified', 'Accident', 'Collision', and 'Engine'. Each status has a unique identifier and a text name. The table likely serves as a dimension for other tables that reference status IDs.

Each row is one [race result status](../concepts/race-result-status.md) (candidate): A distinct race result status identified by statusId and described by its full name. Named by `status`.

Rows: 134.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `statusId` | INTEGER | PK | 0 | 134 | 1 | 136 |  | the unique identification number identifying status (accepted, documented, verbatim) |
| `status` | TEXT |  | 0 | 134 | +1 Lap | Withdrew |  | full name of status (accepted, documented, verbatim) <br> names concept [race result status](../concepts/race-result-status.md): full name of the status (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [results.statusId → status.statusId](../mappings/results-statusid-to-status.md) (accepted, declared): *status* (inverse *results*), the `status` row is the status of the driver's race result ([race result status](../concepts/race-result-status.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`results`](../tables/results.md) to [`constructors`](../tables/constructors.md), [`drivers`](../tables/drivers.md), [`races`](../tables/races.md); `results` rows per `status` row that has any (`results.statusId`: 179.2 on average).
