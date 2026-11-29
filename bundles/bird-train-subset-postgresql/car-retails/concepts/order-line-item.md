---
type: concept
title: order line item
description: An order line item is a product with a quantity and unit price that is part of a customer order.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
'@id': concepts/order-line-item
'@type': Concept
isPartOf: ./
page: concepts/order-line-item.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/orderdetails]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/order-line-item#definition
  '@type': Claim
  statement: An order line item is a product with a quantity and unit price that is part of a customer order.
  about: concepts/order-line-item
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# order line item

An order line item is a product with a quantity and unit price that is part of a customer order.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`orderdetails`](../tables/orderdetails.md); its other columns are on the table page.

## Rules computed per order line item

- [total price](../rules/total-price.md) (candidate): total price = quantityOrdered x priceEach

## Relationships of its table

- [orderdetails.ordernumber → orders.ordernumber](../mappings/orderdetails-ordernumber-to-orders.md) (accepted)
- [orderdetails.productcode → products.productcode](../mappings/orderdetails-productcode-to-products.md) (accepted)

## Open questions about its table

- What does `orderdetails.orderlinenumber` represent? Is it a sequence number within an order, a line item identifier, or something else? ([table page](../tables/orderdetails.md))
