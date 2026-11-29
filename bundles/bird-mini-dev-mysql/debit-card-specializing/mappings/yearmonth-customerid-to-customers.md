---
type: relationship
title: yearmonth.CustomerID → customers.CustomerID
description: Rows of yearmonth refer to rows of customers, the customer for whom the consumption is recorded; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/debit-card-specializing/
'@id': mappings/yearmonth-customerid-to-customers
'@type': Relationship
isPartOf: ./
page: mappings/yearmonth-customerid-to-customers.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/yearmonth
referencedTable: tables/customers
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/yearmonth#col-customerid
  rightColumn: tables/customers#col-customerid
profile:
  '@id': mappings/yearmonth-customerid-to-customers#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-mysql
  sourceRowCount: 383282
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 30566
  matchedSourceRowCount: 383282
  matchedDistinctKeyCount: 30566
  orphanRowCount: 0
  targetRowCount: 32461
  targetDistinctKeyCount: 32461
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/yearmonth-customerid-to-customers#predicate
  '@type': ObjectProperty
  label: customer
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/yearmonth-customerid-to-customers#inverse
    '@type': ObjectProperty
    label: consumption records
    namingBasis: concept-binding
  subjectConcept: concepts/monthly-consumption-record
  objectConcept: concepts/customer
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/yearmonth-customerid-to-customers
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/yearmonth-customerid-to-customers#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/yearmonth-customerid-to-customers
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/yearmonth-customerid-to-customers#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/yearmonth-customerid-to-customers#membership
  '@type': Claim
  statement: yearmonth rows refer to customers rows through yearmonth.CustomerID = customers.CustomerID.
  about: mappings/yearmonth-customerid-to-customers
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#yearmonth]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship yearmonth.CustomerID → customers.CustomerID

yearmonth rows refer to customers rows through yearmonth.CustomerID = customers.CustomerID.

Predicate *customer* (`yearmonth` → `customers`), inverse *consumption records* (`customers` → `yearmonth`); named in the concept [customer](../concepts/customer.md). Measured: each `yearmonth` row has exactly one customer; 30566 of 32461 `customers` keys have consumption records, 12.5 on average.

Meaning: for a `yearmonth` row, the referenced `customers` row is the customer for whom the consumption is recorded, as the concept [customer](../concepts/customer.md) (candidate) states for `yearmonth.CustomerID`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `yearmonth` row refers to exactly 1 `customers` row; each `customers` row is referred to by any number of `yearmonth` rows.

## What the data shows

- `yearmonth` has 383282 rows; all have a value in `CustomerID`.
- 383282 of the 383282 rows with a value match a row in `customers`; none is unmatched.
- `CustomerID` is unique in `customers` (32461 rows, 32461 distinct values): the join returns at most one `customers` row for each `yearmonth` row.
- The rows of `yearmonth` use 30566 of these 32461 values.

Measured on the full tables with the query template `kordp:join-coverage-mysql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
