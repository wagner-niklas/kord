---
type: relationship
title: Store Locations.StateCode → Regions.StateCode
description: Rows of Store Locations refer to rows of Regions, the state where the store is located; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/regional-sales/
'@id': mappings/store-locations-statecode-to-regions
'@type': Relationship
isPartOf: ./
page: mappings/store-locations-statecode-to-regions.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/store-locations
referencedTable: tables/regions
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/store-locations#col-statecode
  rightColumn: tables/regions#col-statecode
profile:
  '@id': mappings/store-locations-statecode-to-regions#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-mysql
  sourceRowCount: 367
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 45
  matchedSourceRowCount: 367
  matchedDistinctKeyCount: 45
  orphanRowCount: 0
  targetRowCount: 48
  targetDistinctKeyCount: 48
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/store-locations-statecode-to-regions#predicate
  '@type': ObjectProperty
  label: state
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/store-locations-statecode-to-regions#inverse
    '@type': ObjectProperty
    label: store locations
    namingBasis: concept-binding
  subjectConcept: concepts/store-location
  objectConcept: concepts/state
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/store-locations-statecode-to-regions
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/store-locations-statecode-to-regions#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/store-locations-statecode-to-regions
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/store-locations-statecode-to-regions#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/store-locations-statecode-to-regions#membership
  '@type': Claim
  statement: Store Locations rows refer to Regions rows through Store Locations.StateCode = Regions.StateCode.
  about: mappings/store-locations-statecode-to-regions
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#store-locations]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship Store Locations.StateCode → Regions.StateCode

Store Locations rows refer to Regions rows through Store Locations.StateCode = Regions.StateCode.

Predicate *state* (`Store Locations` → `Regions`), inverse *store locations* (`Regions` → `Store Locations`); named in the concept [state](../concepts/state.md). Measured: each `Store Locations` row has exactly one state; 45 of 48 `Regions` keys have store locations, 8.2 on average.

Meaning: for a `Store Locations` row, the referenced `Regions` row is the state where the store is located, as the concept [state](../concepts/state.md) (candidate) states for `Store Locations.StateCode`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `Store Locations` row refers to 0 or 1 `Regions` row; each `Regions` row is referred to by any number of `Store Locations` rows.

## What the data shows

- `Store Locations` has 367 rows; all have a value in `StateCode`.
- 367 of the 367 rows with a value match a row in `Regions`; none is unmatched.
- `StateCode` is unique in `Regions` (48 rows, 48 distinct values): the join returns at most one `Regions` row for each `Store Locations` row.
- The rows of `Store Locations` use 45 of these 48 values.

Measured on the full tables with the query template `kordp:join-coverage-mysql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
