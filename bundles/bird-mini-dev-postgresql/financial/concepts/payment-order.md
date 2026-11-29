---
type: concept
title: payment order
description: A payment order is an order issued from an account to a recipient at another bank, identified by order_id and linked to account_id, with a bank_to, account_to, amount, and k_symbol.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': concepts/payment-order
'@type': Concept
isPartOf: ./
page: concepts/payment-order.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/order]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/payment-order#definition
  '@type': Claim
  statement: A payment order is an order issued from an account to a recipient at another bank, identified by order_id and linked to account_id, with a bank_to, account_to, amount, and k_symbol.
  about: concepts/payment-order
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# payment order

A payment order is an order issued from an account to a recipient at another bank, identified by order_id and linked to account_id, with a bank_to, account_to, amount, and k_symbol.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`order`](../tables/order.md); its other columns are on the table page.

## Relationships of its table

- [order.account_id → account.account_id](../mappings/order-account-id-to-account.md) (accepted)

## Code lists of its columns

- [`order.k_symbol`](../values/order-col-k-symbol.md)

## Open questions about its table

- Which unit does `order.amount` use? ([table page](../tables/order.md))
- What do the two-letter codes in `order.bank_to` and `trans.bank` stand for? ([table page](../tables/order.md))
