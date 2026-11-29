---
type: relationship
title: orderdetails.productcode → products.productcode
description: Rows of orderdetails refer to rows of products, the product being ordered in the line item; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
'@id': mappings/orderdetails-productcode-to-products
'@type': Relationship
isPartOf: ./
page: mappings/orderdetails-productcode-to-products.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/orderdetails
referencedTable: tables/products
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/orderdetails#col-productcode
  rightColumn: tables/products#col-productcode
profile:
  '@id': mappings/orderdetails-productcode-to-products#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 2996
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 109
  matchedSourceRowCount: 2996
  matchedDistinctKeyCount: 109
  orphanRowCount: 0
  targetRowCount: 110
  targetDistinctKeyCount: 110
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/orderdetails-productcode-to-products#predicate
  '@type': ObjectProperty
  label: product
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/orderdetails-productcode-to-products#inverse
    '@type': ObjectProperty
    label: order line items
    namingBasis: concept-binding
  subjectConcept: concepts/order-line-item
  objectConcept: concepts/product
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/orderdetails-productcode-to-products
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/orderdetails-productcode-to-products#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/orderdetails-productcode-to-products
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/orderdetails-productcode-to-products#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/orderdetails-productcode-to-products#membership
  '@type': Claim
  statement: orderdetails rows refer to products rows through orderdetails.productcode = products.productcode.
  about: mappings/orderdetails-productcode-to-products
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#orderdetails]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship orderdetails.productcode → products.productcode

orderdetails rows refer to products rows through orderdetails.productcode = products.productcode.

Predicate *product* (`orderdetails` → `products`), inverse *order line items* (`products` → `orderdetails`); named in the concept [product](../concepts/product.md). Measured: each `orderdetails` row has exactly one product; 109 of 110 `products` keys have order line items, 27.5 on average.

Meaning: for a `orderdetails` row, the referenced `products` row is the product being ordered in the line item, as the concept [product](../concepts/product.md) (candidate) states for `orderdetails.productcode`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `orderdetails` row refers to exactly 1 `products` row; each `products` row is referred to by any number of `orderdetails` rows.

## What the data shows

- `orderdetails` has 2996 rows; all have a value in `productcode`.
- 2996 of the 2996 rows with a value match a row in `products`; none is unmatched.
- `productcode` is unique in `products` (110 rows, 110 distinct values): the join returns at most one `products` row for each `orderdetails` row.
- The rows of `orderdetails` use 109 of these 110 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
