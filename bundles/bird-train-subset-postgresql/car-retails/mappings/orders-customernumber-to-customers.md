---
type: relationship
title: orders.customernumber → customers.customernumber
description: Rows of orders refer to rows of customers, the customer who placed the order; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
'@id': mappings/orders-customernumber-to-customers
'@type': Relationship
isPartOf: ./
page: mappings/orders-customernumber-to-customers.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/orders
referencedTable: tables/customers
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/orders#col-customernumber
  rightColumn: tables/customers#col-customernumber
profile:
  '@id': mappings/orders-customernumber-to-customers#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 326
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 98
  matchedSourceRowCount: 326
  matchedDistinctKeyCount: 98
  orphanRowCount: 0
  targetRowCount: 122
  targetDistinctKeyCount: 122
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/orders-customernumber-to-customers#predicate
  '@type': ObjectProperty
  label: customer
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/orders-customernumber-to-customers#inverse
    '@type': ObjectProperty
    label: orders
    namingBasis: concept-binding
  subjectConcept: concepts/order
  objectConcept: concepts/customer
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/orders-customernumber-to-customers
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/orders-customernumber-to-customers#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/orders-customernumber-to-customers
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/orders-customernumber-to-customers#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/orders-customernumber-to-customers#membership
  '@type': Claim
  statement: orders rows refer to customers rows through orders.customernumber = customers.customernumber.
  about: mappings/orders-customernumber-to-customers
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#orders]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship orders.customernumber → customers.customernumber

orders rows refer to customers rows through orders.customernumber = customers.customernumber.

Predicate *customer* (`orders` → `customers`), inverse *orders* (`customers` → `orders`); named in the concept [customer](../concepts/customer.md). Measured: each `orders` row has exactly one customer; 98 of 122 `customers` keys have orders, 3.3 on average.

Meaning: for a `orders` row, the referenced `customers` row is the customer who placed the order, as the concept [customer](../concepts/customer.md) (candidate) states for `orders.customernumber`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `orders` row refers to exactly 1 `customers` row; each `customers` row is referred to by any number of `orders` rows.

## What the data shows

- `orders` has 326 rows; all have a value in `customernumber`.
- 326 of the 326 rows with a value match a row in `customers`; none is unmatched.
- `customernumber` is unique in `customers` (122 rows, 122 distinct values): the join returns at most one `customers` row for each `orders` row.
- The rows of `orders` use 98 of these 122 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
