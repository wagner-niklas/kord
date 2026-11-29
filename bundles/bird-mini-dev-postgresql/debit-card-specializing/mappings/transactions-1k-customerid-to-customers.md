---
type: relationship
title: transactions_1k.customerid → customers.customerid
description: Rows of transactions_1k refer to rows of customers, the customer who made the transaction; proposed from the data.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/debit-card-specializing/
'@id': mappings/transactions-1k-customerid-to-customers
'@type': Relationship
isPartOf: ./
page: mappings/transactions-1k-customerid-to-customers.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/transactions-1k
referencedTable: tables/customers
candidateSource: data-proposal
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/transactions-1k#col-customerid
  rightColumn: tables/customers#col-customerid
profile:
  '@id': mappings/transactions-1k-customerid-to-customers#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 1000
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 517
  matchedSourceRowCount: 1000
  matchedDistinctKeyCount: 517
  orphanRowCount: 0
  targetRowCount: 32461
  targetDistinctKeyCount: 32461
  targetNullKeyRowCount: 0
lifecycle: candidate
predicate:
  '@id': mappings/transactions-1k-customerid-to-customers#predicate
  '@type': ObjectProperty
  label: customer
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/transactions-1k-customerid-to-customers#inverse
    '@type': ObjectProperty
    label: transactions
    namingBasis: concept-binding
  subjectConcept: concepts/debit-card-transaction
  objectConcept: concepts/customer
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/transactions-1k-customerid-to-customers
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/transactions-1k-customerid-to-customers#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/transactions-1k-customerid-to-customers
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/transactions-1k-customerid-to-customers#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
assessment:
  '@id': mappings/transactions-1k-customerid-to-customers#judgement
  '@type': Assessment
  judgement: plausible
  rationale: The source column has 100% row and distinct-key coverage with zero orphans, and the target column is unique, satisfying foreign-key-like lookup conditions. The source description states it is an identifier for the customer who made the transaction, and the target description identifies the customer, aligning semantically. No documentation passage explicitly names the reference, so no passage is cited.
claim:
- '@id': mappings/transactions-1k-customerid-to-customers#membership
  '@type': Claim
  statement: transactions_1k rows refer to customers rows through transactions_1k.customerid = customers.customerid.
  about: mappings/transactions-1k-customerid-to-customers
  scope: scopes/snapshot-v1
  evidenceBasis: observed
  evidence: [references/database-schema#transactions-1k, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  assessment: {'@type': Assessment, supportState: unknown}
---

# Relationship transactions_1k.customerid → customers.customerid

transactions_1k rows refer to customers rows through transactions_1k.customerid = customers.customerid.

Predicate *customer* (`transactions_1k` → `customers`), inverse *transactions* (`customers` → `transactions_1k`); named in the concept [customer](../concepts/customer.md). Measured: each `transactions_1k` row has exactly one customer; 517 of 32461 `customers` keys have transactions, 1.9 on average.

Meaning: for a `transactions_1k` row, the referenced `customers` row is the customer who made the transaction, as the concept [customer](../concepts/customer.md) (candidate) states for `transactions_1k.customerid`.

Status: candidate, observed, model-proposal; proposed from the data (`data-proposal`).

## What the data shows

- `transactions_1k` has 1000 rows; all have a value in `customerid`.
- 1000 of the 1000 rows with a value match a row in `customers`; none is unmatched.
- `customerid` is unique in `customers` (32461 rows, 32461 distinct values): the join returns at most one `customers` row for each `transactions_1k` row.
- The rows of `transactions_1k` use 517 of these 32461 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Model judgement

plausible: The source column has 100% row and distinct-key coverage with zero orphans, and the target column is unique, satisfying foreign-key-like lookup conditions. The source description states it is an identifier for the customer who made the transaction, and the target description identifies the customer, aligning semantically. No documentation passage explicitly names the reference, so no passage is cited.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
