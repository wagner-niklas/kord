---
type: relationship
title: products.productline → productlines.productline
description: Rows of products refer to rows of productlines, the product line to which the product belongs; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
'@id': mappings/products-productline-to-productlines
'@type': Relationship
isPartOf: ./
page: mappings/products-productline-to-productlines.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/products
referencedTable: tables/productlines
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/products#col-productline
  rightColumn: tables/productlines#col-productline
profile:
  '@id': mappings/products-productline-to-productlines#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 110
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 7
  matchedSourceRowCount: 110
  matchedDistinctKeyCount: 7
  orphanRowCount: 0
  targetRowCount: 7
  targetDistinctKeyCount: 7
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/products-productline-to-productlines#predicate
  '@type': ObjectProperty
  label: product line
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/products-productline-to-productlines#inverse
    '@type': ObjectProperty
    label: products
    namingBasis: concept-binding
  subjectConcept: concepts/product
  objectConcept: concepts/product-line
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/products-productline-to-productlines
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/products-productline-to-productlines#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/products-productline-to-productlines
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/products-productline-to-productlines#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/products-productline-to-productlines#membership
  '@type': Claim
  statement: products rows refer to productlines rows through products.productline = productlines.productline.
  about: mappings/products-productline-to-productlines
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#products]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship products.productline → productlines.productline

products rows refer to productlines rows through products.productline = productlines.productline.

Predicate *product line* (`products` → `productlines`), inverse *products* (`productlines` → `products`); named in the concept [product line](../concepts/product-line.md). Measured: each `products` row has exactly one product line; 7 of 7 `productlines` keys have products, 15.7 on average.

Meaning: for a `products` row, the referenced `productlines` row is the product line to which the product belongs, as the concept [product line](../concepts/product-line.md) (candidate) states for `products.productline`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `products` row refers to exactly 1 `productlines` row; each `productlines` row is referred to by any number of `products` rows.

## What the data shows

- `products` has 110 rows; all have a value in `productline`.
- 110 of the 110 rows with a value match a row in `productlines`; none is unmatched.
- `productline` is unique in `productlines` (7 rows, 7 distinct values): the join returns at most one `productlines` row for each `products` row.
- The rows of `products` use 7 of these 7 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
