---
type: relationship
title: attendance.link_to_event → event.event_id
description: Rows of attendance refer to rows of event, the event that was attended; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': mappings/attendance-link-to-event-to-event
'@type': Relationship
isPartOf: ./
page: mappings/attendance-link-to-event-to-event.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/attendance
referencedTable: tables/event
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/attendance#col-link-to-event
  rightColumn: tables/event#col-event-id
profile:
  '@id': mappings/attendance-link-to-event-to-event#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 326
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 17
  matchedSourceRowCount: 326
  matchedDistinctKeyCount: 17
  orphanRowCount: 0
  targetRowCount: 42
  targetDistinctKeyCount: 42
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/attendance-link-to-event-to-event#predicate
  '@type': ObjectProperty
  label: attended event
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/attendance-link-to-event-to-event#inverse
    '@type': ObjectProperty
    label: attendance records
    namingBasis: concept-binding
  objectConcept: concepts/event
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/attendance-link-to-event-to-event
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/attendance-link-to-event-to-event#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/attendance-link-to-event-to-event
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/attendance-link-to-event-to-event#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/attendance-link-to-event-to-event#membership
  '@type': Claim
  statement: attendance rows refer to event rows through attendance.link_to_event = event.event_id.
  about: mappings/attendance-link-to-event-to-event
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#attendance]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship attendance.link_to_event → event.event_id

attendance rows refer to event rows through attendance.link_to_event = event.event_id.

Predicate *attended event* (`attendance` → `event`), inverse *attendance records* (`event` → `attendance`); named in the concept [event](../concepts/event.md). Measured: each `attendance` row has exactly one attended event; 17 of 42 `event` keys have attendance records, 19.2 on average.

Meaning: for a `attendance` row, the referenced `event` row is the event that was attended, as the concept [event](../concepts/event.md) (candidate) states for `attendance.link_to_event`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `attendance` row refers to exactly 1 `event` row; each `event` row is referred to by any number of `attendance` rows.

## What the data shows

- `attendance` has 326 rows; all have a value in `link_to_event`.
- 326 of the 326 rows with a value match a row in `event`; none is unmatched.
- `event_id` is unique in `event` (42 rows, 42 distinct values): the join returns at most one `event` row for each `attendance` row.
- The rows of `attendance` use 17 of these 42 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
