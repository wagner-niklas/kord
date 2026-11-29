---
type: relationship
title: pitstops.driverid → drivers.driverid
description: Rows of pitstops refer to rows of drivers, the driver who made the pit stop; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': mappings/pitstops-driverid-to-drivers
'@type': Relationship
isPartOf: ./
page: mappings/pitstops-driverid-to-drivers.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/pitstops
referencedTable: tables/drivers
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/pitstops#col-driverid
  rightColumn: tables/drivers#col-driverid
profile:
  '@id': mappings/pitstops-driverid-to-drivers#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 5815
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 54
  matchedSourceRowCount: 5815
  matchedDistinctKeyCount: 54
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
  '@id': mappings/pitstops-driverid-to-drivers#predicate
  '@type': ObjectProperty
  label: driver
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/pitstops-driverid-to-drivers#inverse
    '@type': ObjectProperty
    label: pit stops
    namingBasis: concept-binding
  subjectConcept: concepts/pit-stop
  objectConcept: concepts/driver
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/pitstops-driverid-to-drivers
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/pitstops-driverid-to-drivers#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/pitstops-driverid-to-drivers
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/pitstops-driverid-to-drivers#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/pitstops-driverid-to-drivers#membership
  '@type': Claim
  statement: pitstops rows refer to drivers rows through pitstops.driverid = drivers.driverid.
  about: mappings/pitstops-driverid-to-drivers
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#pitstops]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship pitstops.driverid → drivers.driverid

pitstops rows refer to drivers rows through pitstops.driverid = drivers.driverid.

Predicate *driver* (`pitstops` → `drivers`), inverse *pit stops* (`drivers` → `pitstops`); named in the concept [driver](../concepts/driver.md). Measured: each `pitstops` row has exactly one driver; 54 of 840 `drivers` keys have pit stops, 107.7 on average.

Meaning: for a `pitstops` row, the referenced `drivers` row is the driver who made the pit stop, as the concept [driver](../concepts/driver.md) (candidate) states for `pitstops.driverid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `pitstops` row refers to exactly 1 `drivers` row; each `drivers` row is referred to by any number of `pitstops` rows.

## What the data shows

- `pitstops` has 5815 rows; all have a value in `driverid`.
- 5815 of the 5815 rows with a value match a row in `drivers`; none is unmatched.
- `driverid` is unique in `drivers` (840 rows, 840 distinct values): the join returns at most one `drivers` row for each `pitstops` row.
- The rows of `pitstops` use 54 of these 840 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
