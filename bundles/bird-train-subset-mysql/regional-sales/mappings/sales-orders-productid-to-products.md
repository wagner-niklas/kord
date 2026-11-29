---
type: relationship
title: Sales Orders._ProductID → Products.ProductID
description: Rows of Sales Orders refer to rows of Products, the product ordered in the sales order; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/regional-sales/
'@id': mappings/sales-orders-productid-to-products
'@type': Relationship
isPartOf: ./
page: mappings/sales-orders-productid-to-products.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/sales-orders
referencedTable: tables/products
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/sales-orders#col-productid
  rightColumn: tables/products#col-productid
profile:
  '@id': mappings/sales-orders-productid-to-products#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-mysql
  sourceRowCount: 7991
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 47
  matchedSourceRowCount: 7991
  matchedDistinctKeyCount: 47
  orphanRowCount: 0
  targetRowCount: 47
  targetDistinctKeyCount: 47
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/sales-orders-productid-to-products#predicate
  '@type': ObjectProperty
  label: product
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/sales-orders-productid-to-products#inverse
    '@type': ObjectProperty
    label: orders
    namingBasis: concept-binding
  subjectConcept: concepts/sales-order
  objectConcept: concepts/product
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/sales-orders-productid-to-products
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/sales-orders-productid-to-products#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/sales-orders-productid-to-products
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/sales-orders-productid-to-products#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/sales-orders-productid-to-products#membership
  '@type': Claim
  statement: Sales Orders rows refer to Products rows through Sales Orders._ProductID = Products.ProductID.
  about: mappings/sales-orders-productid-to-products
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#sales-orders]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship Sales Orders._ProductID → Products.ProductID

Sales Orders rows refer to Products rows through Sales Orders._ProductID = Products.ProductID.

Predicate *product* (`Sales Orders` → `Products`), inverse *orders* (`Products` → `Sales Orders`); named in the concept [product](../concepts/product.md). Measured: each `Sales Orders` row has exactly one product; 47 of 47 `Products` keys have orders, 170.0 on average.

Meaning: for a `Sales Orders` row, the referenced `Products` row is the product ordered in the sales order, as the concept [product](../concepts/product.md) (candidate) states for `Sales Orders._ProductID`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `Sales Orders` row refers to 0 or 1 `Products` row; each `Products` row is referred to by any number of `Sales Orders` rows.

## What the data shows

- `Sales Orders` has 7991 rows; all have a value in `_ProductID`.
- 7991 of the 7991 rows with a value match a row in `Products`; none is unmatched.
- `ProductID` is unique in `Products` (47 rows, 47 distinct values): the join returns at most one `Products` row for each `Sales Orders` row.
- The rows of `Sales Orders` use 47 of these 47 values.

Measured on the full tables with the query template `kordp:join-coverage-mysql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
