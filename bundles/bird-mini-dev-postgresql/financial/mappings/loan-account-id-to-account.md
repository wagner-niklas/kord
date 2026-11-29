---
type: relationship
title: loan.account_id → account.account_id
description: Rows of loan refer to rows of account, the account to which the loan is granted; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': mappings/loan-account-id-to-account
'@type': Relationship
isPartOf: ./
page: mappings/loan-account-id-to-account.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/loan
referencedTable: tables/account
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/loan#col-account-id
  rightColumn: tables/account#col-account-id
profile:
  '@id': mappings/loan-account-id-to-account#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 682
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 682
  matchedSourceRowCount: 682
  matchedDistinctKeyCount: 682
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
  '@id': mappings/loan-account-id-to-account#predicate
  '@type': ObjectProperty
  label: account
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/loan-account-id-to-account#inverse
    '@type': ObjectProperty
    label: loans
    namingBasis: concept-binding
  subjectConcept: concepts/loan
  objectConcept: concepts/account
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/loan-account-id-to-account
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/loan-account-id-to-account#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/loan-account-id-to-account
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/loan-account-id-to-account#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/loan-account-id-to-account#membership
  '@type': Claim
  statement: loan rows refer to account rows through loan.account_id = account.account_id.
  about: mappings/loan-account-id-to-account
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#loan]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship loan.account_id → account.account_id

loan rows refer to account rows through loan.account_id = account.account_id.

Predicate *account* (`loan` → `account`), inverse *loans* (`account` → `loan`); named in the concept [account](../concepts/account.md). Measured: each `loan` row has exactly one account; 682 of 4500 `account` keys have loans, 1.0 on average.

Meaning: for a `loan` row, the referenced `account` row is the account to which the loan is granted, as the concept [account](../concepts/account.md) (candidate) states for `loan.account_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `loan` row refers to 0 or 1 `account` row; each `account` row is referred to by any number of `loan` rows.

## What the data shows

- `loan` has 682 rows; all have a value in `account_id`.
- 682 of the 682 rows with a value match a row in `account`; none is unmatched.
- `account_id` is unique in `account` (4500 rows, 4500 distinct values): the join returns at most one `account` row for each `loan` row.
- The rows of `loan` use 682 of these 4500 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
