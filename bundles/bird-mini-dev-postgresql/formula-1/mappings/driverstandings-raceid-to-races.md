---
type: relationship
title: driverstandings.raceid → races.raceid
description: Rows of driverstandings refer to rows of races, the race for which the driver standing is recorded; declared in the original SQLite schema of the database, not in this server's.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': mappings/driverstandings-raceid-to-races
'@type': Relationship
isPartOf: ./
page: mappings/driverstandings-raceid-to-races.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/driverstandings
referencedTable: tables/races
candidateSource: original-schema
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
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 31578
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 970
  matchedSourceRowCount: 31236
  matchedDistinctKeyCount: 948
  orphanRowCount: 342
  targetRowCount: 954
  targetDistinctKeyCount: 954
  targetNullKeyRowCount: 0
  counterexample: ['Example of a value without a match: 1.']
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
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
  checkResult: incompatible
  rowCoverage: '0.98917'
  distinctKeyCoverage: '0.97732'
  observation: [unmatched-nonnull-source-keys]
  violation: [row-coverage-below-policy, distinct-key-coverage-below-policy]
- '@type': LookupAssessment
  binding: mappings/driverstandings-raceid-to-races
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/driverstandings-raceid-to-races#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '0.98917'
  distinctKeyCoverage: '0.97732'
  observation: [unmatched-nonnull-source-keys]
claim:
- '@id': mappings/driverstandings-raceid-to-races#membership
  '@type': Claim
  statement: driverstandings rows refer to races rows through driverstandings.raceid = races.raceid.
  about: mappings/driverstandings-raceid-to-races
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/original-schema#driverstandings]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship driverstandings.raceid → races.raceid

driverstandings rows refer to races rows through driverstandings.raceid = races.raceid.

Predicate *race* (`driverstandings` → `races`), inverse *driver standings* (`races` → `driverstandings`); named in the concept [race](../concepts/race.md). Measured: each `driverstandings` row has at most one race; 948 of 954 `races` keys have driver standings, 32.6 on average.

Meaning: for a `driverstandings` row, the referenced `races` row is the race for which the driver standing is recorded, as the concept [race](../concepts/race.md) (candidate) states for `driverstandings.raceid`.

Status: accepted, documented, verbatim; declared in the original SQLite schema of the database, not in this server's (`original-schema`).

Declared cardinality: each `driverstandings` row refers to 0 or 1 `races` row; each `races` row is referred to by any number of `driverstandings` rows.

## What the data shows

- `driverstandings` has 31578 rows; all have a value in `raceid`.
- 31236 of the 31578 rows with a value match a row in `races`; 342 do not, so an inner join drops them.
- `raceid` is unique in `races` (954 rows, 954 distinct values): the join returns at most one `races` row for each `driverstandings` row.
- The rows of `driverstandings` use 948 of these 954 values; 22 further values of `raceid` have no match.

Example of a value without a match: `1`.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): too few referring rows find a match (`row-coverage-below-policy`); too few distinct keys find a match (`distinct-key-coverage-below-policy`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
