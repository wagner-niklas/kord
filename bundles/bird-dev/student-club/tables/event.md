---
type: table
title: event
description: SQLite table event with 7 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/student-club/
'@id': tables/event
'@type': Table
isPartOf: ./
page: tables/event.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://student-club/event
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/event#col-event-id
    '@type': Column
    name: event_id
    belongsToTable: tables/event
    sqlType: TEXT
    position: 1
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: event.event_id
    evidence: [references/database-schema#event]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 42
      nullCount: 0
      distinctCount: 42
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: rec0Si5cQ4rJRVzd6
      maxValue: reczhS8wix6Kzbp9P
    claim:
    - '@id': tables/event#col-event-id-description
      '@type': Claim
      statement: A unique identifier for the event
      about: tables/event#col-event-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#event-event-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/event#col-event-name
    '@type': Column
    name: event_name
    belongsToTable: tables/event
    sqlType: TEXT
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: event.event_name
    evidence: [references/database-schema#event]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 42
      nullCount: 0
      distinctCount: 39
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: April Meeting
      maxValue: Yearly Wrap-up
    claim:
    - '@id': tables/event#col-event-name-description
      '@type': Claim
      statement: The name of the event, as indicated by the column name and sample values.
      about: tables/event#col-event-name
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#event, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/event#col-event-date
    '@type': Column
    name: event_date
    belongsToTable: tables/event
    sqlType: TEXT
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: event.event_date
    evidence: [references/database-schema#event]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 42
      nullCount: 0
      distinctCount: 41
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '2019-09-01T07:00:00'
      maxValue: '2020-05-05T12:00:00'
      description: Stored as text in the date format YYYY-MM-DD hh:mm[:ss]; in the first 42 non-NULL values.
    claim:
    - '@id': tables/event#col-event-date-description
      '@type': Claim
      statement: The date the event took place or is scheduled to take place
      about: tables/event#col-event-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#event-event-date]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/event#col-event-date-format
      '@type': Claim
      statement: 'Format: e.g. 2020-03-10T12:00:00'
      about: tables/event#col-event-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#event-event-date]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: 'value description: e.g. 2020-03-10T12:00:00'
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/event#col-type
    '@type': Column
    name: type
    belongsToTable: tables/event
    sqlType: TEXT
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: event.type
    evidence: [references/database-schema#event]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 42
      nullCount: 0
      distinctCount: 8
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Budget
      maxValue: Social
      frequentValue:
      - {'@type': ValueCount, storedValue: Meeting, valueRowCount: 16}
      - {'@type': ValueCount, storedValue: Guest Speaker, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: Game, valueRowCount: 6}
      - {'@type': ValueCount, storedValue: Community Service, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: Social, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: Budget, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: Election, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: Registration, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/event#col-type-description
      '@type': Claim
      statement: The kind of event, such as game, social, election
      about: tables/event#col-type
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#event-type]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/event#col-notes
    '@type': Column
    name: notes
    belongsToTable: tables/event
    sqlType: TEXT
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: event.notes
    evidence: [references/database-schema#event]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 42
      nullCount: 22
      distinctCount: 15
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: All active members can vote for new officers between 4pm-8pm.
      maxValue: Volunteer opportunity to sort donations for distribution.
    claim:
    - '@id': tables/event#col-notes-description
      '@type': Claim
      statement: A free text field for any notes about the event
      about: tables/event#col-notes
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#event-notes]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/event#col-location
    '@type': Column
    name: location
    belongsToTable: tables/event
    sqlType: TEXT
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: event.location
    evidence: [references/database-schema#event]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 42
      nullCount: 6
      distinctCount: 12
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 100 W. Main Street
      maxValue: Various locations
      frequentValue:
      - {'@type': ValueCount, storedValue: MU 215, valueRowCount: 19}
      - {'@type': ValueCount, storedValue: Campus Soccer/Lacrosse stadium, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: 100 W. Main Street, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: 900 E. Washington St., valueRowCount: 2}
      - {'@type': ValueCount, storedValue: Campus Football stadium, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: Conference Room BA 452, valueRowCount: 2}
      frequentValuesComplete: false
    claim:
    - '@id': tables/event#col-location-description
      '@type': Claim
      statement: Address where the event was held or is to be held or the name of such a location
      about: tables/event#col-location
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#event-location]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/event#col-status
    '@type': Column
    name: status
    belongsToTable: tables/event
    sqlType: TEXT
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: event.status
    evidence: [references/database-schema#event]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 42
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Closed
      maxValue: Planning
      frequentValue:
      - {'@type': ValueCount, storedValue: Closed, valueRowCount: 18}
      - {'@type': ValueCount, storedValue: Open, valueRowCount: 13}
      - {'@type': ValueCount, storedValue: Planning, valueRowCount: 11}
      frequentValuesComplete: true
    claim:
    - '@id': tables/event#col-status-description
      '@type': Claim
      statement: One of three values indicating if the event is in planning, is opened, or is closed
      about: tables/event#col-status
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#event-status]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [event_id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 42
claim:
- '@id': tables/event#row-meaning
  '@type': Claim
  statement: A single row represents one event, such as a meeting, game, or election, with its name, date, type, notes, location, and status.
  about: tables/event
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#event, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/event#table-description
  '@type': Claim
  statement: The event table contains information about events organized by the student club. Each event has a unique identifier, a name, a date, a type, optional notes, a location, and a status indicating whether it is in planning, open, or closed. The table appears to cover events from around September 2019 to May 2020.
  about: tables/event
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#event, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/event#gap-1
  '@type': KnowledgeGap
  label: Meaning of event.location values
  description: 'What do the values in `event.location` represent: a physical address, a building/room code, a named venue, or a mix of these?'
  scope: scopes/snapshot-v1
  about: [tables/event#col-location]
---

# Table `event`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one event, such as a meeting, game, or election, with its name, date, type, notes, location, and status.
- **table description** (candidate, hypothesized, model-proposal): The event table contains information about events organized by the student club. Each event has a unique identifier, a name, a date, a type, optional notes, a location, and a status indicating whether it is in planning, open, or closed. The table appears to cover events from around September 2019 to May 2020.

Each row is one [event](../concepts/event.md) (candidate): An event such as a meeting, game, or election, with its name, date, type, notes, location, and status. Named by `event_name`.

Rows: 42.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `event_id` | TEXT | PK | 0 | 42 | rec0Si5cQ4rJRVzd6 | reczhS8wix6Kzbp9P |  | A unique identifier for the event (accepted, documented, verbatim) |
| `event_name` | TEXT |  | 0 | 39 | April Meeting | Yearly Wrap-up |  | The name of the event, as indicated by the column name and sample values. (candidate, hypothesized, model-proposal) <br> names concept [event](../concepts/event.md): name of the event (candidate) |
| `event_date` | TEXT |  | 0 | 41 | 2019-09-01T07:00:00 | 2020-05-05T12:00:00 |  | The date the event took place or is scheduled to take place (accepted, documented, verbatim) <br> Format: e.g. 2020-03-10T12:00:00 (candidate, documented, model-extraction, data check not-possible) Quote: “value description: e.g. 2020-03-10T12:00:00” |
| `type` | TEXT |  | 0 | 8 | Budget | Social | all 8 values: `Meeting` (16), `Guest Speaker` (7), `Game` (6), `Community Service` (4), `Social` (4), `Budget` (2), `Election` (2), `Registration` (1) | The kind of event, such as game, social, election (accepted, documented, verbatim) |
| `notes` | TEXT |  | 22 | 15 | All active members can vote for new offi… | Volunteer opportunity to sort donations… |  | A free text field for any notes about the event (accepted, documented, verbatim) |
| `location` | TEXT |  | 6 | 12 | 100 W. Main Street | Various locations | 6 most frequent of 12 values, 83% of the non-NULL rows: `MU 215` (19), `Campus Soccer/Lacrosse stadium` (3), `100 W. Main Street` (2), `900 E. Washington St.` (2), `Campus Football stadium` (2), `Conference Room BA 452` (2) | Address where the event was held or is to be held or the name of such a location (accepted, documented, verbatim) |
| `status` | TEXT |  | 0 | 3 | Closed | Planning | all 3 values: `Closed` (18), `Open` (13), `Planning` (11) | One of three values indicating if the event is in planning, is opened, or is closed (accepted, documented, verbatim) <br> documented codes: `Closed` = the event is closed; `Planning` = the event is in planning ([codes with quotes](../values/event-col-status.md)) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `event_date`: Stored as text in the date format YYYY-MM-DD hh:mm[:ss]; in the first 42 non-NULL values.

## Relationships

- [attendance.link_to_event → event.event_id](../mappings/attendance-link-to-event-to-event.md) (accepted, declared): *attended event* (inverse *attendances*), the `event` row is the event that was attended ([event](../concepts/event.md))
- [budget.link_to_event → event.event_id](../mappings/budget-link-to-event-to-event.md) (accepted, declared): *budgeted event* (inverse *budget lines*), the `event` row is the event to which the budget line applies ([event](../concepts/event.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`attendance`](../tables/attendance.md) to [`member`](../tables/member.md); `attendance` rows per `event` row that has any (`attendance.link_to_event`: 19.2 on average).

## Open questions

Raised by the builder model; the documentation does not answer them.

- What do the values in `event.location` represent: a physical address, a building/room code, a named venue, or a mix of these? Affects: event.location.

## Values and rules

- Values: [Codes of event.status](../values/event-col-status.md)
