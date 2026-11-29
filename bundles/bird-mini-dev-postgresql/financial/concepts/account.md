---
type: concept
title: account
description: A bank account identified by account_id, with its associated district, issuance frequency, and creation date.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': concepts/account
'@type': Concept
isPartOf: ./
page: concepts/account.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/account]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/disp#col-account-id
  scopeTable: tables/disp
  role: reference
  description: account that the disposition relates to a client
  label: disp.account_id
- '@type': Mapping
  mapsColumn: tables/loan#col-account-id
  scopeTable: tables/loan
  role: reference
  description: account to which the loan is granted
  label: loan.account_id
- '@type': Mapping
  mapsColumn: tables/order#col-account-id
  scopeTable: tables/order
  role: reference
  description: account from which the order is issued
  label: order.account_id
- '@type': Mapping
  mapsColumn: tables/trans#col-account-id
  scopeTable: tables/trans
  role: reference
  description: account on which the transaction occurred
  label: trans.account_id
claim:
- '@id': concepts/account#definition
  '@type': Claim
  statement: A bank account identified by account_id, with its associated district, issuance frequency, and creation date.
  about: concepts/account
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#account-account-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the id of the account
  assessment: {'@type': Assessment, supportState: supported}
---

# account

A bank account identified by account_id, with its associated district, issuance frequency, and creation date.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#account-account-id`](../references/database-description.md#account-account-id): “the id of the account”

Instances: rows of [`account`](../tables/account.md); its other columns are on the table page.

## Columns

- [`disp.account_id`](../tables/disp.md) (reference): account that the disposition relates to a client. Refers to `account` through [mappings/disp-account-id-to-account](../mappings/disp-account-id-to-account.md) (accepted).
- [`loan.account_id`](../tables/loan.md) (reference): account to which the loan is granted. Refers to `account` through [mappings/loan-account-id-to-account](../mappings/loan-account-id-to-account.md) (accepted).
- [`order.account_id`](../tables/order.md) (reference): account from which the order is issued. Refers to `account` through [mappings/order-account-id-to-account](../mappings/order-account-id-to-account.md) (accepted).
- [`trans.account_id`](../tables/trans.md) (reference): account on which the transaction occurred. Refers to `account` through [mappings/trans-account-id-to-account](../mappings/trans-account-id-to-account.md) (accepted).

## Relationships of its table

- [account.district_id → district.district_id](../mappings/account-district-id-to-district.md) (accepted)
- [disp.account_id → account.account_id](../mappings/disp-account-id-to-account.md) (accepted)
- [loan.account_id → account.account_id](../mappings/loan-account-id-to-account.md) (accepted)
- [order.account_id → account.account_id](../mappings/order-account-id-to-account.md) (accepted)
- [trans.account_id → account.account_id](../mappings/trans-account-id-to-account.md) (accepted)

## Code lists of its columns

- [`account.frequency`](../values/account-col-frequency.md)
