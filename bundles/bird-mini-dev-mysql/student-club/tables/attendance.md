---
type: table
title: attendance
description: MySQL table attendance with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/student-club/
'@id': tables/attendance
'@type': Table
isPartOf: ./
page: tables/attendance.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: mysql://student-club/attendance
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/attendance#col-link-to-event
    '@type': Column
    name: link_to_event
    belongsToTable: tables/attendance
    sqlType: varchar(256)
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: attendance.link_to_event
    evidence: [references/database-schema#attendance]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 326
      nullCount: 0
      distinctCount: 17
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: rec2N69DMcrqN9PJC
      maxValue: reczhS8wix6Kzbp9P
    claim:
    - '@id': tables/attendance#col-link-to-event-description
      '@type': Claim
      statement: The unique identifier of the event which was attended
      about: tables/attendance#col-link-to-event
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#attendance-link-to-event]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/attendance#col-link-to-member
    '@type': Column
    name: link_to_member
    belongsToTable: tables/attendance
    sqlType: varchar(256)
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: attendance.link_to_member
    evidence: [references/database-schema#attendance]
    primaryKeyPosition: 2
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 326
      nullCount: 0
      distinctCount: 30
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: rec280Sk7o31iG0Tx
      maxValue: recxBj3tjKTGHqucS
    claim:
    - '@id': tables/attendance#col-link-to-member-description
      '@type': Claim
      statement: The unique identifier of the member who attended the event
      about: tables/attendance#col-link-to-member
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#attendance-link-to-member]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [link_to_event, link_to_member]
foreignKey: [mappings/attendance-link-to-event-to-event, mappings/attendance-link-to-member-to-member]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 326
claim:
- '@id': tables/attendance#row-meaning
  '@type': Claim
  statement: A row records that a specific member attended a specific event.
  about: tables/attendance
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#attendance, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/attendance#table-description
  '@type': Claim
  statement: This table links events to members who attended them, using a composite primary key of event and member identifiers. Each row represents one attendance instance, and the foreign keys reference the event and member tables.
  about: tables/attendance
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#attendance, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/attendance#conceptual-role
  '@type': Claim
  statement: 'Links `member` and `event`: a row states that one member *attends* one event (inverse: *is attended by*). A row records only that a specific member attended a specific event, with no additional properties, so it is a relationship between member and event.'
  about: tables/attendance
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#attendance, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `attendance`

- **row meaning** (candidate, hypothesized, model-proposal): A row records that a specific member attended a specific event.
- **table description** (candidate, hypothesized, model-proposal): This table links events to members who attended them, using a composite primary key of event and member identifiers. Each row represents one attendance instance, and the foreign keys reference the event and member tables.
- **conceptual role** (candidate, hypothesized, model-proposal): Links `member` and `event`: a row states that one member *attends* one event (inverse: *is attended by*). A row records only that a specific member attended a specific event, with no additional properties, so it is a relationship between member and event.

Rows: 326.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `link_to_event` | varchar(256) | PK, FK | 0 | 17 | rec2N69DMcrqN9PJC | reczhS8wix6Kzbp9P |  | The unique identifier of the event which was attended (accepted, documented, verbatim) <br> refers to concept [event](../concepts/event.md): event that was attended (candidate); a event is named by `event.event_name` |
| `link_to_member` | varchar(256) | PK, FK | 0 | 30 | rec280Sk7o31iG0Tx | recxBj3tjKTGHqucS |  | The unique identifier of the member who attended the event (accepted, documented, verbatim) <br> refers to concept [member](../concepts/member.md): member who attended the event (candidate); a member is named by `member.first_name`, `member.last_name` |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [attendance.link_to_event → event.event_id](../mappings/attendance-link-to-event-to-event.md) (accepted, declared): *attended event* (inverse *attendance records*), the `event` row is the event that was attended ([event](../concepts/event.md))
- [attendance.link_to_member → member.member_id](../mappings/attendance-link-to-member-to-member.md) (accepted, declared): *attendee* (inverse *attendance records*), the `member` row is the member who attended the event ([member](../concepts/member.md))
