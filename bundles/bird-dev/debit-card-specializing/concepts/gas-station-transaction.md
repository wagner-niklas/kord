---
type: concept
title: gas station transaction
description: A gas station transaction is a purchase of a product at a gas station by a customer using a card, recorded with an amount and price at a date and time.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/debit-card-specializing/
'@id': concepts/gas-station-transaction
'@type': Concept
isPartOf: ./
page: concepts/gas-station-transaction.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/transactions-1k]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/gas-station-transaction#definition
  '@type': Claim
  statement: A gas station transaction is a purchase of a product at a gas station by a customer using a card, recorded with an amount and price at a date and time.
  about: concepts/gas-station-transaction
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# gas station transaction

A gas station transaction is a purchase of a product at a gas station by a customer using a card, recorded with an amount and price at a date and time.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`transactions_1k`](../tables/transactions-1k.md); its other columns are on the table page.

## Rules computed per gas station transaction

- [total price](../rules/total-price.md) (candidate): total price = Amount x Price

## Relationships of its table

- [transactions_1k.CustomerID → customers.CustomerID](../mappings/transactions-1k-customerid-to-customers.md) (candidate)
- [transactions_1k.GasStationID → gasstations.GasStationID](../mappings/transactions-1k-gasstationid-to-gasstations.md) (candidate)
- [transactions_1k.ProductID → products.ProductID](../mappings/transactions-1k-productid-to-products.md) (candidate)

## Open questions about its table

- Which unit does `transactions_1k.Price` use? ([table page](../tables/transactions-1k.md))
