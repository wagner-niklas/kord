---
type: relationship
title: budget.link_to_event → event.event_id
description: Rows of budget refer to rows of event, the event to which the budget line applies; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': mappings/budget-link-to-event-to-event
'@type': Relationship
isPartOf: ./
page: mappings/budget-link-to-event-to-event.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/budget
referencedTable: tables/event
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/budget#col-link-to-event
  rightColumn: tables/event#col-event-id
profile:
  '@id': mappings/budget-link-to-event-to-event#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 52
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 23
  matchedSourceRowCount: 52
  matchedDistinctKeyCount: 23
  orphanRowCount: 0
  targetRowCount: 42
  targetDistinctKeyCount: 42
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/budget-link-to-event-to-event#predicate
  '@type': ObjectProperty
  label: budgeted event
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/budget-link-to-event-to-event#inverse
    '@type': ObjectProperty
    label: budget entries
    namingBasis: concept-binding
  subjectConcept: concepts/budget-entry
  objectConcept: concepts/event
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/budget-link-to-event-to-event
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/budget-link-to-event-to-event#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/budget-link-to-event-to-event
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/budget-link-to-event-to-event#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/budget-link-to-event-to-event#membership
  '@type': Claim
  statement: budget rows refer to event rows through budget.link_to_event = event.event_id.
  about: mappings/budget-link-to-event-to-event
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#budget]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship budget.link_to_event → event.event_id

budget rows refer to event rows through budget.link_to_event = event.event_id.

Predicate *budgeted event* (`budget` → `event`), inverse *budget entries* (`event` → `budget`); named in the concept [event](../concepts/event.md). Measured: each `budget` row has exactly one budgeted event; 23 of 42 `event` keys have budget entries, 2.3 on average.

Meaning: for a `budget` row, the referenced `event` row is the event to which the budget line applies, as the concept [event](../concepts/event.md) (candidate) states for `budget.link_to_event`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `budget` row refers to 0 or 1 `event` row; each `event` row is referred to by any number of `budget` rows.

## What the data shows

- `budget` has 52 rows; all have a value in `link_to_event`.
- 52 of the 52 rows with a value match a row in `event`; none is unmatched.
- `event_id` is unique in `event` (42 rows, 42 distinct values): the join returns at most one `event` row for each `budget` row.
- The rows of `budget` use 23 of these 42 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
