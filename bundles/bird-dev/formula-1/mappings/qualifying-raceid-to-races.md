---
type: relationship
title: qualifying.raceId → races.raceId
description: Rows of qualifying refer to rows of races, the race for which the qualifying result is recorded; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/formula-1/
'@id': mappings/qualifying-raceid-to-races
'@type': Relationship
isPartOf: ./
page: mappings/qualifying-raceid-to-races.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/qualifying
referencedTable: tables/races
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/qualifying#col-raceid
  rightColumn: tables/races#col-raceid
profile:
  '@id': mappings/qualifying-raceid-to-races#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-sqlite
  sourceRowCount: 7397
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 339
  matchedSourceRowCount: 7397
  matchedDistinctKeyCount: 339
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
  '@id': mappings/qualifying-raceid-to-races#predicate
  '@type': ObjectProperty
  label: race
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/qualifying-raceid-to-races#inverse
    '@type': ObjectProperty
    label: qualifying entries
    namingBasis: concept-binding
  subjectConcept: concepts/qualifying-result
  objectConcept: concepts/race
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/qualifying-raceid-to-races
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/qualifying-raceid-to-races#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/qualifying-raceid-to-races
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/qualifying-raceid-to-races#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/qualifying-raceid-to-races#membership
  '@type': Claim
  statement: qualifying rows refer to races rows through qualifying.raceId = races.raceId.
  about: mappings/qualifying-raceid-to-races
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#qualifying]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship qualifying.raceId → races.raceId

qualifying rows refer to races rows through qualifying.raceId = races.raceId.

Predicate *race* (`qualifying` → `races`), inverse *qualifying entries* (`races` → `qualifying`); named in the concept [race](../concepts/race.md). Measured: each `qualifying` row has exactly one race; 339 of 976 `races` keys have qualifying entries, 21.8 on average.

Meaning: for a `qualifying` row, the referenced `races` row is the race for which the qualifying result is recorded, as the concept [race](../concepts/race.md) (candidate) states for `qualifying.raceId`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `qualifying` row refers to exactly 1 `races` row; each `races` row is referred to by any number of `qualifying` rows.

## What the data shows

- `qualifying` has 7397 rows; all have a value in `raceId`.
- 7397 of the 7397 rows with a value match a row in `races`; none is unmatched.
- `raceId` is unique in `races` (976 rows, 976 distinct values): the join returns at most one `races` row for each `qualifying` row.
- The rows of `qualifying` use 339 of these 976 values.

Measured on the full tables with the query template `kordp:join-coverage-sqlite` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
