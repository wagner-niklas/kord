---
type: concept
title: debit card transaction
description: A debit card transaction is a purchase at a gas station recorded with its date, time, customer, card, station, product, amount, and total price.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/debit-card-specializing/
'@id': concepts/debit-card-transaction
'@type': Concept
isPartOf: ./
page: concepts/debit-card-transaction.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/transactions-1k]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/debit-card-transaction#definition
  '@type': Claim
  statement: A debit card transaction is a purchase at a gas station recorded with its date, time, customer, card, station, product, amount, and total price.
  about: concepts/debit-card-transaction
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# debit card transaction

A debit card transaction is a purchase at a gas station recorded with its date, time, customer, card, station, product, amount, and total price.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`transactions_1k`](../tables/transactions-1k.md); its other columns are on the table page.

## Rules computed per debit card transaction

- [total price](../rules/total-price.md) (candidate): total price = Amount x Price

## Relationships of its table

- [transactions_1k.customerid → customers.customerid](../mappings/transactions-1k-customerid-to-customers.md) (candidate)
- [transactions_1k.gasstationid → gasstations.gasstationid](../mappings/transactions-1k-gasstationid-to-gasstations.md) (candidate)
- [transactions_1k.productid → products.productid](../mappings/transactions-1k-productid-to-products.md) (candidate)

## Open questions about its table

- Which unit does `transactions_1k.price` use? ([table page](../tables/transactions-1k.md))
