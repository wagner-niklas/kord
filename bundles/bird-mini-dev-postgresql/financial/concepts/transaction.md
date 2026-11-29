---
type: concept
title: transaction
description: A transaction is a transaction on a bank account, identified by trans_id and linked to account_id, recording the date, type, operation, amount, balance, and optionally the partner bank and account.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': concepts/transaction
'@type': Concept
isPartOf: ./
page: concepts/transaction.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/trans]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/transaction#definition
  '@type': Claim
  statement: A transaction is a transaction on a bank account, identified by trans_id and linked to account_id, recording the date, type, operation, amount, balance, and optionally the partner bank and account.
  about: concepts/transaction
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# transaction

A transaction is a transaction on a bank account, identified by trans_id and linked to account_id, recording the date, type, operation, amount, balance, and optionally the partner bank and account.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`trans`](../tables/trans.md); its other columns are on the table page.

## Relationships of its table

- [trans.account_id → account.account_id](../mappings/trans-account-id-to-account.md) (accepted)

## Code lists of its columns

- [`trans.k_symbol`](../values/trans-col-k-symbol.md)
- [`trans.operation`](../values/trans-col-operation.md)
- [`trans.type`](../values/trans-col-type.md)
