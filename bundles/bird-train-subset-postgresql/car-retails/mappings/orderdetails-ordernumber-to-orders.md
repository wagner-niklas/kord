---
type: relationship
title: orderdetails.ordernumber → orders.ordernumber
description: Rows of orderdetails refer to rows of orders, the order to which the line item belongs; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
'@id': mappings/orderdetails-ordernumber-to-orders
'@type': Relationship
isPartOf: ./
page: mappings/orderdetails-ordernumber-to-orders.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/orderdetails
referencedTable: tables/orders
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/orderdetails#col-ordernumber
  rightColumn: tables/orders#col-ordernumber
profile:
  '@id': mappings/orderdetails-ordernumber-to-orders#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 2996
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 326
  matchedSourceRowCount: 2996
  matchedDistinctKeyCount: 326
  orphanRowCount: 0
  targetRowCount: 326
  targetDistinctKeyCount: 326
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/orderdetails-ordernumber-to-orders#predicate
  '@type': ObjectProperty
  label: order
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/orderdetails-ordernumber-to-orders#inverse
    '@type': ObjectProperty
    label: order line items
    namingBasis: concept-binding
  subjectConcept: concepts/order-line-item
  objectConcept: concepts/order
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/orderdetails-ordernumber-to-orders
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/orderdetails-ordernumber-to-orders#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/orderdetails-ordernumber-to-orders
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/orderdetails-ordernumber-to-orders#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/orderdetails-ordernumber-to-orders#membership
  '@type': Claim
  statement: orderdetails rows refer to orders rows through orderdetails.ordernumber = orders.ordernumber.
  about: mappings/orderdetails-ordernumber-to-orders
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#orderdetails]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship orderdetails.ordernumber → orders.ordernumber

orderdetails rows refer to orders rows through orderdetails.ordernumber = orders.ordernumber.

Predicate *order* (`orderdetails` → `orders`), inverse *order line items* (`orders` → `orderdetails`); named in the concept [order](../concepts/order.md). Measured: each `orderdetails` row has exactly one order; 326 of 326 `orders` keys have order line items, 9.2 on average.

Meaning: for a `orderdetails` row, the referenced `orders` row is the order to which the line item belongs, as the concept [order](../concepts/order.md) (candidate) states for `orderdetails.ordernumber`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `orderdetails` row refers to exactly 1 `orders` row; each `orders` row is referred to by any number of `orderdetails` rows.

## What the data shows

- `orderdetails` has 2996 rows; all have a value in `ordernumber`.
- 2996 of the 2996 rows with a value match a row in `orders`; none is unmatched.
- `ordernumber` is unique in `orders` (326 rows, 326 distinct values): the join returns at most one `orders` row for each `orderdetails` row.
- The rows of `orderdetails` use 326 of these 326 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
