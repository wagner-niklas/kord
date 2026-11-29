---
type: relationship
title: order.account_id → account.account_id
description: Rows of order refer to rows of account, the account from which the payment order is issued; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/financial/
'@id': mappings/order-account-id-to-account
'@type': Relationship
isPartOf: ./
page: mappings/order-account-id-to-account.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/order
referencedTable: tables/account
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/order#col-account-id
  rightColumn: tables/account#col-account-id
profile:
  '@id': mappings/order-account-id-to-account#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-sqlite
  sourceRowCount: 6471
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 3758
  matchedSourceRowCount: 6471
  matchedDistinctKeyCount: 3758
  orphanRowCount: 0
  targetRowCount: 4500
  targetDistinctKeyCount: 4500
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/order-account-id-to-account#predicate
  '@type': ObjectProperty
  label: source account
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/order-account-id-to-account#inverse
    '@type': ObjectProperty
    label: orders
    namingBasis: concept-binding
  subjectConcept: concepts/payment-order
  objectConcept: concepts/account
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/order-account-id-to-account
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/order-account-id-to-account#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/order-account-id-to-account
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/order-account-id-to-account#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/order-account-id-to-account#membership
  '@type': Claim
  statement: order rows refer to account rows through order.account_id = account.account_id.
  about: mappings/order-account-id-to-account
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#order]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship order.account_id → account.account_id

order rows refer to account rows through order.account_id = account.account_id.

Predicate *source account* (`order` → `account`), inverse *orders* (`account` → `order`); named in the concept [account](../concepts/account.md). Measured: each `order` row has exactly one source account; 3758 of 4500 `account` keys have orders, 1.7 on average.

Meaning: for a `order` row, the referenced `account` row is the account from which the payment order is issued, as the concept [account](../concepts/account.md) (candidate) states for `order.account_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `order` row refers to exactly 1 `account` row; each `account` row is referred to by any number of `order` rows.

## What the data shows

- `order` has 6471 rows; all have a value in `account_id`.
- 6471 of the 6471 rows with a value match a row in `account`; none is unmatched.
- `account_id` is unique in `account` (4500 rows, 4500 distinct values): the join returns at most one `account` row for each `order` row.
- The rows of `order` use 3758 of these 4500 values.

Measured on the full tables with the query template `kordp:join-coverage-sqlite` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
