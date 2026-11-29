---
type: relationship
title: Sales Orders._StoreID → Store Locations.StoreID
description: Rows of Sales Orders refer to rows of Store Locations, the store associated with the order; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/regional-sales/
'@id': mappings/sales-orders-storeid-to-store-locations
'@type': Relationship
isPartOf: ./
page: mappings/sales-orders-storeid-to-store-locations.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/sales-orders
referencedTable: tables/store-locations
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/sales-orders#col-storeid
  rightColumn: tables/store-locations#col-storeid
profile:
  '@id': mappings/sales-orders-storeid-to-store-locations#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-mysql
  sourceRowCount: 7991
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 367
  matchedSourceRowCount: 7991
  matchedDistinctKeyCount: 367
  orphanRowCount: 0
  targetRowCount: 367
  targetDistinctKeyCount: 367
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/sales-orders-storeid-to-store-locations#predicate
  '@type': ObjectProperty
  label: store
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/sales-orders-storeid-to-store-locations#inverse
    '@type': ObjectProperty
    label: orders
    namingBasis: concept-binding
  subjectConcept: concepts/sales-order
  objectConcept: concepts/store-location
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/sales-orders-storeid-to-store-locations
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/sales-orders-storeid-to-store-locations#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/sales-orders-storeid-to-store-locations
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/sales-orders-storeid-to-store-locations#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/sales-orders-storeid-to-store-locations#membership
  '@type': Claim
  statement: Sales Orders rows refer to Store Locations rows through Sales Orders._StoreID = Store Locations.StoreID.
  about: mappings/sales-orders-storeid-to-store-locations
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#sales-orders]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship Sales Orders._StoreID → Store Locations.StoreID

Sales Orders rows refer to Store Locations rows through Sales Orders._StoreID = Store Locations.StoreID.

Predicate *store* (`Sales Orders` → `Store Locations`), inverse *orders* (`Store Locations` → `Sales Orders`); named in the concept [store location](../concepts/store-location.md). Measured: each `Sales Orders` row has exactly one store; 367 of 367 `Store Locations` keys have orders, 21.8 on average.

Meaning: for a `Sales Orders` row, the referenced `Store Locations` row is the store associated with the order, as the concept [store location](../concepts/store-location.md) (candidate) states for `Sales Orders._StoreID`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `Sales Orders` row refers to 0 or 1 `Store Locations` row; each `Store Locations` row is referred to by any number of `Sales Orders` rows.

## What the data shows

- `Sales Orders` has 7991 rows; all have a value in `_StoreID`.
- 7991 of the 7991 rows with a value match a row in `Store Locations`; none is unmatched.
- `StoreID` is unique in `Store Locations` (367 rows, 367 distinct values): the join returns at most one `Store Locations` row for each `Sales Orders` row.
- The rows of `Sales Orders` use 367 of these 367 values.

Measured on the full tables with the query template `kordp:join-coverage-mysql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
