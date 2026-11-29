---
type: relationship
title: driverStandings.raceId → races.raceId
description: Rows of driverStandings refer to rows of races, the race for which the driver standing is recorded; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/formula-1/
'@id': mappings/driverstandings-raceid-to-races
'@type': Relationship
isPartOf: ./
page: mappings/driverstandings-raceid-to-races.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/driverstandings
referencedTable: tables/races
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/driverstandings#col-raceid
  rightColumn: tables/races#col-raceid
profile:
  '@id': mappings/driverstandings-raceid-to-races#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-mysql
  sourceRowCount: 31236
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 948
  matchedSourceRowCount: 31236
  matchedDistinctKeyCount: 948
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
  '@id': mappings/driverstandings-raceid-to-races#predicate
  '@type': ObjectProperty
  label: race
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/driverstandings-raceid-to-races#inverse
    '@type': ObjectProperty
    label: driver standings
    namingBasis: concept-binding
  subjectConcept: concepts/driver-standing
  objectConcept: concepts/race
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/driverstandings-raceid-to-races
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/driverstandings-raceid-to-races#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/driverstandings-raceid-to-races
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/driverstandings-raceid-to-races#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/driverstandings-raceid-to-races#membership
  '@type': Claim
  statement: driverStandings rows refer to races rows through driverStandings.raceId = races.raceId.
  about: mappings/driverstandings-raceid-to-races
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#driverstandings]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship driverStandings.raceId → races.raceId

driverStandings rows refer to races rows through driverStandings.raceId = races.raceId.

Predicate *race* (`driverStandings` → `races`), inverse *driver standings* (`races` → `driverStandings`); named in the concept [race](../concepts/race.md). Measured: each `driverStandings` row has exactly one race; 948 of 954 `races` keys have driver standings, 32.9 on average.

Meaning: for a `driverStandings` row, the referenced `races` row is the race for which the driver standing is recorded, as the concept [race](../concepts/race.md) (candidate) states for `driverStandings.raceId`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `driverStandings` row refers to exactly 1 `races` row; each `races` row is referred to by any number of `driverStandings` rows.

## What the data shows

- `driverStandings` has 31236 rows; all have a value in `raceId`.
- 31236 of the 31236 rows with a value match a row in `races`; none is unmatched.
- `raceId` is unique in `races` (954 rows, 954 distinct values): the join returns at most one `races` row for each `driverStandings` row.
- The rows of `driverStandings` use 948 of these 954 values.

Measured on the full tables with the query template `kordp:join-coverage-mysql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
