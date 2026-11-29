---
type: relationship
title: sales orders._storeid → store locations.storeid
description: Rows of sales orders refer to rows of store locations, the store associated with the order; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/regional-sales/
'@id': mappings/sales-orders-storeid-to-store-locations
'@type': Relationship
isPartOf: ./
page: mappings/sales-orders-storeid-to-store-locations.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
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
  profileTemplate: kordp:join-coverage-postgresql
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
  statement: sales orders rows refer to store locations rows through sales orders._storeid = store locations.storeid.
  about: mappings/sales-orders-storeid-to-store-locations
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#sales-orders]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship sales orders._storeid → store locations.storeid

sales orders rows refer to store locations rows through sales orders._storeid = store locations.storeid.

Predicate *store* (`sales orders` → `store locations`), inverse *orders* (`store locations` → `sales orders`); named in the concept [store location](../concepts/store-location.md). Measured: each `sales orders` row has exactly one store; 367 of 367 `store locations` keys have orders, 21.8 on average.

Meaning: for a `sales orders` row, the referenced `store locations` row is the store associated with the order, as the concept [store location](../concepts/store-location.md) (candidate) states for `sales orders._storeid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `sales orders` row refers to 0 or 1 `store locations` row; each `store locations` row is referred to by any number of `sales orders` rows.

## What the data shows

- `sales orders` has 7991 rows; all have a value in `_storeid`.
- 7991 of the 7991 rows with a value match a row in `store locations`; none is unmatched.
- `storeid` is unique in `store locations` (367 rows, 367 distinct values): the join returns at most one `store locations` row for each `sales orders` row.
- The rows of `sales orders` use 367 of these 367 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
