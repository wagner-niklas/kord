---
type: relationship
title: disp.account_id → account.account_id
description: Rows of disp refer to rows of account, the account that the disposition relates to a client; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': mappings/disp-account-id-to-account
'@type': Relationship
isPartOf: ./
page: mappings/disp-account-id-to-account.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/disp
referencedTable: tables/account
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/disp#col-account-id
  rightColumn: tables/account#col-account-id
profile:
  '@id': mappings/disp-account-id-to-account#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 5369
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 4500
  matchedSourceRowCount: 5369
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
  '@id': mappings/disp-account-id-to-account#predicate
  '@type': ObjectProperty
  label: account
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/disp-account-id-to-account#inverse
    '@type': ObjectProperty
    label: dispositions
    namingBasis: concept-binding
  subjectConcept: concepts/disposition
  objectConcept: concepts/account
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/disp-account-id-to-account
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/disp-account-id-to-account#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/disp-account-id-to-account
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/disp-account-id-to-account#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/disp-account-id-to-account#membership
  '@type': Claim
  statement: disp rows refer to account rows through disp.account_id = account.account_id.
  about: mappings/disp-account-id-to-account
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#disp]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship disp.account_id → account.account_id

disp rows refer to account rows through disp.account_id = account.account_id.

Predicate *account* (`disp` → `account`), inverse *dispositions* (`account` → `disp`); named in the concept [account](../concepts/account.md). Measured: each `disp` row has exactly one account; 4500 of 4500 `account` keys have dispositions, 1.2 on average.

Meaning: for a `disp` row, the referenced `account` row is the account that the disposition relates to a client, as the concept [account](../concepts/account.md) (candidate) states for `disp.account_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `disp` row refers to 0 or 1 `account` row; each `account` row is referred to by any number of `disp` rows.

## What the data shows

- `disp` has 5369 rows; all have a value in `account_id`.
- 5369 of the 5369 rows with a value match a row in `account`; none is unmatched.
- `account_id` is unique in `account` (4500 rows, 4500 distinct values): the join returns at most one `account` row for each `disp` row.
- The rows of `disp` use 4500 of these 4500 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
