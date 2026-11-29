---
type: relationship
title: trans.account_id → account.account_id
description: Rows of trans refer to rows of account, the account on which the transaction occurred; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': mappings/trans-account-id-to-account
'@type': Relationship
isPartOf: ./
page: mappings/trans-account-id-to-account.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/trans
referencedTable: tables/account
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/trans#col-account-id
  rightColumn: tables/account#col-account-id
profile:
  '@id': mappings/trans-account-id-to-account#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 1056320
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 4500
  matchedSourceRowCount: 1056320
  matchedDistinctKeyCount: 4500
  orphanRowCount: 0
  targetRowCount: 4500
  targetDistinctKeyCount: 4500
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/trans-account-id-to-account#predicate
  '@type': ObjectProperty
  label: account
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/trans-account-id-to-account#inverse
    '@type': ObjectProperty
    label: transactions
    namingBasis: concept-binding
  subjectConcept: concepts/transaction
  objectConcept: concepts/account
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/trans-account-id-to-account
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/trans-account-id-to-account#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/trans-account-id-to-account
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/trans-account-id-to-account#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/trans-account-id-to-account#membership
  '@type': Claim
  statement: trans rows refer to account rows through trans.account_id = account.account_id.
  about: mappings/trans-account-id-to-account
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#trans]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship trans.account_id → account.account_id

trans rows refer to account rows through trans.account_id = account.account_id.

Predicate *account* (`trans` → `account`), inverse *transactions* (`account` → `trans`); named in the concept [account](../concepts/account.md). Measured: each `trans` row has exactly one account; 4500 of 4500 `account` keys have transactions, 234.7 on average.

Meaning: for a `trans` row, the referenced `account` row is the account on which the transaction occurred, as the concept [account](../concepts/account.md) (candidate) states for `trans.account_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `trans` row refers to 0 or 1 `account` row; each `account` row is referred to by any number of `trans` rows.

## What the data shows

- `trans` has 1056320 rows; all have a value in `account_id`.
- 1056320 of the 1056320 rows with a value match a row in `account`; none is unmatched.
- `account_id` is unique in `account` (4500 rows, 4500 distinct values): the join returns at most one `account` row for each `trans` row.
- The rows of `trans` use 4500 of these 4500 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
