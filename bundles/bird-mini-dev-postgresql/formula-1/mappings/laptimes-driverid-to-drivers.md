---
type: relationship
title: laptimes.driverid → drivers.driverid
description: Rows of laptimes refer to rows of drivers, the driver who set the lap time; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': mappings/laptimes-driverid-to-drivers
'@type': Relationship
isPartOf: ./
page: mappings/laptimes-driverid-to-drivers.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/laptimes
referencedTable: tables/drivers
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/laptimes#col-driverid
  rightColumn: tables/drivers#col-driverid
profile:
  '@id': mappings/laptimes-driverid-to-drivers#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 400524
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 121
  matchedSourceRowCount: 400524
  matchedDistinctKeyCount: 121
  orphanRowCount: 0
  targetRowCount: 840
  targetDistinctKeyCount: 840
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/laptimes-driverid-to-drivers#predicate
  '@type': ObjectProperty
  label: driver
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/laptimes-driverid-to-drivers#inverse
    '@type': ObjectProperty
    label: lap times
    namingBasis: concept-binding
  subjectConcept: concepts/lap-time-2
  objectConcept: concepts/driver
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/laptimes-driverid-to-drivers
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/laptimes-driverid-to-drivers#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/laptimes-driverid-to-drivers
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/laptimes-driverid-to-drivers#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/laptimes-driverid-to-drivers#membership
  '@type': Claim
  statement: laptimes rows refer to drivers rows through laptimes.driverid = drivers.driverid.
  about: mappings/laptimes-driverid-to-drivers
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#laptimes]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship laptimes.driverid → drivers.driverid

laptimes rows refer to drivers rows through laptimes.driverid = drivers.driverid.

Predicate *driver* (`laptimes` → `drivers`), inverse *lap times* (`drivers` → `laptimes`); named in the concept [driver](../concepts/driver.md). Measured: each `laptimes` row has exactly one driver; 121 of 840 `drivers` keys have lap times, 3310.1 on average.

Meaning: for a `laptimes` row, the referenced `drivers` row is the driver who set the lap time, as the concept [driver](../concepts/driver.md) (candidate) states for `laptimes.driverid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `laptimes` row refers to exactly 1 `drivers` row; each `drivers` row is referred to by any number of `laptimes` rows.

## What the data shows

- `laptimes` has 400524 rows; all have a value in `driverid`.
- 400524 of the 400524 rows with a value match a row in `drivers`; none is unmatched.
- `driverid` is unique in `drivers` (840 rows, 840 distinct values): the join returns at most one `drivers` row for each `laptimes` row.
- The rows of `laptimes` use 121 of these 840 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
