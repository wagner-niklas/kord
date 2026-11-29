---
type: relationship
title: sales orders._customerid → customers.customerid
description: Rows of sales orders refer to rows of customers, the customer who placed the order; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/regional-sales/
'@id': mappings/sales-orders-customerid-to-customers
'@type': Relationship
isPartOf: ./
page: mappings/sales-orders-customerid-to-customers.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/sales-orders
referencedTable: tables/customers
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/sales-orders#col-customerid
  rightColumn: tables/customers#col-customerid
profile:
  '@id': mappings/sales-orders-customerid-to-customers#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 7991
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 50
  matchedSourceRowCount: 7991
  matchedDistinctKeyCount: 50
  orphanRowCount: 0
  targetRowCount: 50
  targetDistinctKeyCount: 50
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/sales-orders-customerid-to-customers#predicate
  '@type': ObjectProperty
  label: customer
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/sales-orders-customerid-to-customers#inverse
    '@type': ObjectProperty
    label: orders
    namingBasis: concept-binding
  subjectConcept: concepts/sales-order
  objectConcept: concepts/customer
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/sales-orders-customerid-to-customers
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/sales-orders-customerid-to-customers#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/sales-orders-customerid-to-customers
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/sales-orders-customerid-to-customers#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/sales-orders-customerid-to-customers#membership
  '@type': Claim
  statement: sales orders rows refer to customers rows through sales orders._customerid = customers.customerid.
  about: mappings/sales-orders-customerid-to-customers
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#sales-orders]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship sales orders._customerid → customers.customerid

sales orders rows refer to customers rows through sales orders._customerid = customers.customerid.

Predicate *customer* (`sales orders` → `customers`), inverse *orders* (`customers` → `sales orders`); named in the concept [customer](../concepts/customer.md). Measured: each `sales orders` row has exactly one customer; 50 of 50 `customers` keys have orders, 159.8 on average.

Meaning: for a `sales orders` row, the referenced `customers` row is the customer who placed the order, as the concept [customer](../concepts/customer.md) (candidate) states for `sales orders._customerid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `sales orders` row refers to 0 or 1 `customers` row; each `customers` row is referred to by any number of `sales orders` rows.

## What the data shows

- `sales orders` has 7991 rows; all have a value in `_customerid`.
- 7991 of the 7991 rows with a value match a row in `customers`; none is unmatched.
- `customerid` is unique in `customers` (50 rows, 50 distinct values): the join returns at most one `customers` row for each `sales orders` row.
- The rows of `sales orders` use 50 of these 50 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
