---
type: relationship
title: Sales Orders._CustomerID → Customers.CustomerID
description: Rows of Sales Orders refer to rows of Customers, the customer who placed the order; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/regional-sales/
'@id': mappings/sales-orders-customerid-to-customers
'@type': Relationship
isPartOf: ./
page: mappings/sales-orders-customerid-to-customers.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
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
  profileTemplate: kordp:join-coverage-mysql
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
  statement: Sales Orders rows refer to Customers rows through Sales Orders._CustomerID = Customers.CustomerID.
  about: mappings/sales-orders-customerid-to-customers
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#sales-orders]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship Sales Orders._CustomerID → Customers.CustomerID

Sales Orders rows refer to Customers rows through Sales Orders._CustomerID = Customers.CustomerID.

Predicate *customer* (`Sales Orders` → `Customers`), inverse *orders* (`Customers` → `Sales Orders`); named in the concept [customer](../concepts/customer.md). Measured: each `Sales Orders` row has exactly one customer; 50 of 50 `Customers` keys have orders, 159.8 on average.

Meaning: for a `Sales Orders` row, the referenced `Customers` row is the customer who placed the order, as the concept [customer](../concepts/customer.md) (candidate) states for `Sales Orders._CustomerID`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `Sales Orders` row refers to 0 or 1 `Customers` row; each `Customers` row is referred to by any number of `Sales Orders` rows.

## What the data shows

- `Sales Orders` has 7991 rows; all have a value in `_CustomerID`.
- 7991 of the 7991 rows with a value match a row in `Customers`; none is unmatched.
- `CustomerID` is unique in `Customers` (50 rows, 50 distinct values): the join returns at most one `Customers` row for each `Sales Orders` row.
- The rows of `Sales Orders` use 50 of these 50 values.

Measured on the full tables with the query template `kordp:join-coverage-mysql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
