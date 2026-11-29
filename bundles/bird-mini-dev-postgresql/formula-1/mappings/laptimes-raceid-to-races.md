---
type: relationship
title: laptimes.raceid → races.raceid
description: Rows of laptimes refer to rows of races, the race in which the lap time was recorded; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': mappings/laptimes-raceid-to-races
'@type': Relationship
isPartOf: ./
page: mappings/laptimes-raceid-to-races.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/laptimes
referencedTable: tables/races
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/laptimes#col-raceid
  rightColumn: tables/races#col-raceid
profile:
  '@id': mappings/laptimes-raceid-to-races#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 400524
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 367
  matchedSourceRowCount: 400524
  matchedDistinctKeyCount: 367
  orphanRowCount: 0
  targetRowCount: 954
  targetDistinctKeyCount: 954
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/laptimes-raceid-to-races#predicate
  '@type': ObjectProperty
  label: race
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/laptimes-raceid-to-races#inverse
    '@type': ObjectProperty
    label: lap times
    namingBasis: concept-binding
  subjectConcept: concepts/lap-time-2
  objectConcept: concepts/race
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/laptimes-raceid-to-races
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/laptimes-raceid-to-races#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/laptimes-raceid-to-races
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/laptimes-raceid-to-races#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/laptimes-raceid-to-races#membership
  '@type': Claim
  statement: laptimes rows refer to races rows through laptimes.raceid = races.raceid.
  about: mappings/laptimes-raceid-to-races
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#laptimes]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship laptimes.raceid → races.raceid

laptimes rows refer to races rows through laptimes.raceid = races.raceid.

Predicate *race* (`laptimes` → `races`), inverse *lap times* (`races` → `laptimes`); named in the concept [race](../concepts/race.md). Measured: each `laptimes` row has exactly one race; 367 of 954 `races` keys have lap times, 1091.3 on average.

Meaning: for a `laptimes` row, the referenced `races` row is the race in which the lap time was recorded, as the concept [race](../concepts/race.md) (candidate) states for `laptimes.raceid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `laptimes` row refers to exactly 1 `races` row; each `races` row is referred to by any number of `laptimes` rows.

## What the data shows

- `laptimes` has 400524 rows; all have a value in `raceid`.
- 400524 of the 400524 rows with a value match a row in `races`; none is unmatched.
- `raceid` is unique in `races` (954 rows, 954 distinct values): the join returns at most one `races` row for each `laptimes` row.
- The rows of `laptimes` use 367 of these 954 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
