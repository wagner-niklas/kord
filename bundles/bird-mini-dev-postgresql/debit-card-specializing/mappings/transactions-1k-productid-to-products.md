---
type: relationship
title: transactions_1k.productid → products.productid
description: Rows of transactions_1k refer to rows of products, the product purchased in the transaction; proposed from the data.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/debit-card-specializing/
'@id': mappings/transactions-1k-productid-to-products
'@type': Relationship
isPartOf: ./
page: mappings/transactions-1k-productid-to-products.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/transactions-1k
referencedTable: tables/products
candidateSource: data-proposal
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/transactions-1k#col-productid
  rightColumn: tables/products#col-productid
profile:
  '@id': mappings/transactions-1k-productid-to-products#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 1000
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 28
  matchedSourceRowCount: 1000
  matchedDistinctKeyCount: 28
  orphanRowCount: 0
  targetRowCount: 591
  targetDistinctKeyCount: 591
  targetNullKeyRowCount: 0
lifecycle: candidate
predicate:
  '@id': mappings/transactions-1k-productid-to-products#predicate
  '@type': ObjectProperty
  label: product
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/transactions-1k-productid-to-products#inverse
    '@type': ObjectProperty
    label: transactions
    namingBasis: concept-binding
  subjectConcept: concepts/debit-card-transaction
  objectConcept: concepts/product
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/transactions-1k-productid-to-products
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/transactions-1k-productid-to-products#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/transactions-1k-productid-to-products
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/transactions-1k-productid-to-products#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
assessment:
  '@id': mappings/transactions-1k-productid-to-products#judgement
  '@type': Assessment
  judgement: plausible
  rationale: The source column has 28 distinct values, all of which match target ProductID values, with 100% row and distinct-key coverage and zero orphans. The target column is declared unique and is described as the primary key, and the source description says it is an identifier for the product purchased, which aligns with a foreign-key reference. No conflicting evidence or declared foreign key is present, but the relationship is not explicitly stated in documentation.
claim:
- '@id': mappings/transactions-1k-productid-to-products#membership
  '@type': Claim
  statement: transactions_1k rows refer to products rows through transactions_1k.productid = products.productid.
  about: mappings/transactions-1k-productid-to-products
  scope: scopes/snapshot-v1
  evidenceBasis: observed
  evidence: [references/database-schema#transactions-1k, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  assessment: {'@type': Assessment, supportState: unknown}
---

# Relationship transactions_1k.productid → products.productid

transactions_1k rows refer to products rows through transactions_1k.productid = products.productid.

Predicate *product* (`transactions_1k` → `products`), inverse *transactions* (`products` → `transactions_1k`); named in the concept [product](../concepts/product.md). Measured: each `transactions_1k` row has exactly one product; 28 of 591 `products` keys have transactions, 35.7 on average.

Meaning: for a `transactions_1k` row, the referenced `products` row is the product purchased in the transaction, as the concept [product](../concepts/product.md) (candidate) states for `transactions_1k.productid`.

Status: candidate, observed, model-proposal; proposed from the data (`data-proposal`).

## What the data shows

- `transactions_1k` has 1000 rows; all have a value in `productid`.
- 1000 of the 1000 rows with a value match a row in `products`; none is unmatched.
- `productid` is unique in `products` (591 rows, 591 distinct values): the join returns at most one `products` row for each `transactions_1k` row.
- The rows of `transactions_1k` use 28 of these 591 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Model judgement

plausible: The source column has 28 distinct values, all of which match target ProductID values, with 100% row and distinct-key coverage and zero orphans. The target column is declared unique and is described as the primary key, and the source description says it is an identifier for the product purchased, which aligns with a foreign-key reference. No conflicting evidence or declared foreign key is present, but the relationship is not explicitly stated in documentation.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
