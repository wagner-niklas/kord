---
type: relationship
title: pitStops.raceId → races.raceId
description: Rows of pitStops refer to rows of races, the race in which the pit stop occurred; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/formula-1/
'@id': mappings/pitstops-raceid-to-races
'@type': Relationship
isPartOf: ./
page: mappings/pitstops-raceid-to-races.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/pitstops
referencedTable: tables/races
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/pitstops#col-raceid
  rightColumn: tables/races#col-raceid
profile:
  '@id': mappings/pitstops-raceid-to-races#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-sqlite
  sourceRowCount: 6070
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 131
  matchedSourceRowCount: 6070
  matchedDistinctKeyCount: 131
  orphanRowCount: 0
  targetRowCount: 976
  targetDistinctKeyCount: 976
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/pitstops-raceid-to-races#predicate
  '@type': ObjectProperty
  label: race
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/pitstops-raceid-to-races#inverse
    '@type': ObjectProperty
    label: pit stops
    namingBasis: concept-binding
  subjectConcept: concepts/pit-stop
  objectConcept: concepts/race
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/pitstops-raceid-to-races
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/pitstops-raceid-to-races#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/pitstops-raceid-to-races
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/pitstops-raceid-to-races#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/pitstops-raceid-to-races#membership
  '@type': Claim
  statement: pitStops rows refer to races rows through pitStops.raceId = races.raceId.
  about: mappings/pitstops-raceid-to-races
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#pitstops]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship pitStops.raceId → races.raceId

pitStops rows refer to races rows through pitStops.raceId = races.raceId.

Predicate *race* (`pitStops` → `races`), inverse *pit stops* (`races` → `pitStops`); named in the concept [race](../concepts/race.md). Measured: each `pitStops` row has exactly one race; 131 of 976 `races` keys have pit stops, 46.3 on average.

Meaning: for a `pitStops` row, the referenced `races` row is the race in which the pit stop occurred, as the concept [race](../concepts/race.md) (candidate) states for `pitStops.raceId`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `pitStops` row refers to exactly 1 `races` row; each `races` row is referred to by any number of `pitStops` rows.

## What the data shows

- `pitStops` has 6070 rows; all have a value in `raceId`.
- 6070 of the 6070 rows with a value match a row in `races`; none is unmatched.
- `raceId` is unique in `races` (976 rows, 976 distinct values): the join returns at most one `races` row for each `pitStops` row.
- The rows of `pitStops` use 131 of these 976 values.

Measured on the full tables with the query template `kordp:join-coverage-sqlite` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
