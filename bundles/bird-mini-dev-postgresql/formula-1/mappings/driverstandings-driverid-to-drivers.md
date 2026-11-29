---
type: relationship
title: driverstandings.driverid → drivers.driverid
description: Rows of driverstandings refer to rows of drivers, the driver whose standing is recorded; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': mappings/driverstandings-driverid-to-drivers
'@type': Relationship
isPartOf: ./
page: mappings/driverstandings-driverid-to-drivers.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/driverstandings
referencedTable: tables/drivers
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/driverstandings#col-driverid
  rightColumn: tables/drivers#col-driverid
profile:
  '@id': mappings/driverstandings-driverid-to-drivers#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 31578
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 833
  matchedSourceRowCount: 31578
  matchedDistinctKeyCount: 833
  orphanRowCount: 0
  targetRowCount: 840
  targetDistinctKeyCount: 840
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/driverstandings-driverid-to-drivers#predicate
  '@type': ObjectProperty
  label: driver
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/driverstandings-driverid-to-drivers#inverse
    '@type': ObjectProperty
    label: driver standings
    namingBasis: concept-binding
  subjectConcept: concepts/driver-standing
  objectConcept: concepts/driver
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/driverstandings-driverid-to-drivers
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/driverstandings-driverid-to-drivers#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/driverstandings-driverid-to-drivers
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/driverstandings-driverid-to-drivers#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/driverstandings-driverid-to-drivers#membership
  '@type': Claim
  statement: driverstandings rows refer to drivers rows through driverstandings.driverid = drivers.driverid.
  about: mappings/driverstandings-driverid-to-drivers
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#driverstandings]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship driverstandings.driverid → drivers.driverid

driverstandings rows refer to drivers rows through driverstandings.driverid = drivers.driverid.

Predicate *driver* (`driverstandings` → `drivers`), inverse *driver standings* (`drivers` → `driverstandings`); named in the concept [driver](../concepts/driver.md). Measured: each `driverstandings` row has exactly one driver; 833 of 840 `drivers` keys have driver standings, 37.9 on average.

Meaning: for a `driverstandings` row, the referenced `drivers` row is the driver whose standing is recorded, as the concept [driver](../concepts/driver.md) (candidate) states for `driverstandings.driverid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `driverstandings` row refers to 0 or 1 `drivers` row; each `drivers` row is referred to by any number of `driverstandings` rows.

## What the data shows

- `driverstandings` has 31578 rows; all have a value in `driverid`.
- 31578 of the 31578 rows with a value match a row in `drivers`; none is unmatched.
- `driverid` is unique in `drivers` (840 rows, 840 distinct values): the join returns at most one `drivers` row for each `driverstandings` row.
- The rows of `driverstandings` use 833 of these 840 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
