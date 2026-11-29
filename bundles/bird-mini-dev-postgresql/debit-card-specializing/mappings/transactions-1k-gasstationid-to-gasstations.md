---
type: relationship
title: transactions_1k.gasstationid → gasstations.gasstationid
description: Rows of transactions_1k refer to rows of gasstations, the gas station where the transaction took place; proposed from the data.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/debit-card-specializing/
'@id': mappings/transactions-1k-gasstationid-to-gasstations
'@type': Relationship
isPartOf: ./
page: mappings/transactions-1k-gasstationid-to-gasstations.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/transactions-1k
referencedTable: tables/gasstations
candidateSource: data-proposal
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/transactions-1k#col-gasstationid
  rightColumn: tables/gasstations#col-gasstationid
profile:
  '@id': mappings/transactions-1k-gasstationid-to-gasstations#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 1000
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 437
  matchedSourceRowCount: 1000
  matchedDistinctKeyCount: 437
  orphanRowCount: 0
  targetRowCount: 5716
  targetDistinctKeyCount: 5716
  targetNullKeyRowCount: 0
lifecycle: candidate
predicate:
  '@id': mappings/transactions-1k-gasstationid-to-gasstations#predicate
  '@type': ObjectProperty
  label: gas station
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/transactions-1k-gasstationid-to-gasstations#inverse
    '@type': ObjectProperty
    label: transactions
    namingBasis: concept-binding
  subjectConcept: concepts/debit-card-transaction
  objectConcept: concepts/gas-station
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/transactions-1k-gasstationid-to-gasstations
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/transactions-1k-gasstationid-to-gasstations#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/transactions-1k-gasstationid-to-gasstations
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/transactions-1k-gasstationid-to-gasstations#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
assessment:
  '@id': mappings/transactions-1k-gasstationid-to-gasstations#judgement
  '@type': Assessment
  judgement: plausible
  rationale: The source column has 1000 non-null rows, all 1000 rows match a target key value, and all 437 distinct source values are present in the target column, with zero orphan rows. The target column is unique and declared as a unique identifier, and the source column description explicitly states it is an identifier for the gas station where the transaction took place, matching the target's role.
claim:
- '@id': mappings/transactions-1k-gasstationid-to-gasstations#membership
  '@type': Claim
  statement: transactions_1k rows refer to gasstations rows through transactions_1k.gasstationid = gasstations.gasstationid.
  about: mappings/transactions-1k-gasstationid-to-gasstations
  scope: scopes/snapshot-v1
  evidenceBasis: observed
  evidence: [references/database-schema#transactions-1k, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  assessment: {'@type': Assessment, supportState: unknown}
---

# Relationship transactions_1k.gasstationid → gasstations.gasstationid

transactions_1k rows refer to gasstations rows through transactions_1k.gasstationid = gasstations.gasstationid.

Predicate *gas station* (`transactions_1k` → `gasstations`), inverse *transactions* (`gasstations` → `transactions_1k`); named in the concept [gas station](../concepts/gas-station.md). Measured: each `transactions_1k` row has exactly one gas station; 437 of 5716 `gasstations` keys have transactions, 2.3 on average.

Meaning: for a `transactions_1k` row, the referenced `gasstations` row is the gas station where the transaction took place, as the concept [gas station](../concepts/gas-station.md) (candidate) states for `transactions_1k.gasstationid`.

Status: candidate, observed, model-proposal; proposed from the data (`data-proposal`).

## What the data shows

- `transactions_1k` has 1000 rows; all have a value in `gasstationid`.
- 1000 of the 1000 rows with a value match a row in `gasstations`; none is unmatched.
- `gasstationid` is unique in `gasstations` (5716 rows, 5716 distinct values): the join returns at most one `gasstations` row for each `transactions_1k` row.
- The rows of `transactions_1k` use 437 of these 5716 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Model judgement

plausible: The source column has 1000 non-null rows, all 1000 rows match a target key value, and all 437 distinct source values are present in the target column, with zero orphan rows. The target column is unique and declared as a unique identifier, and the source column description explicitly states it is an identifier for the gas station where the transaction took place, matching the target's role.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
