---
type: concept
title: sales order
description: A sales order is a request to sell a product to a customer, recording the order number, dates, channel, warehouse, currency, references to sales team, customer, store, and product, and the quantity, discount, unit price, and unit cost.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/regional-sales/
'@id': concepts/sales-order
'@type': Concept
isPartOf: ./
page: concepts/sales-order.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/sales-orders]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/sales-order#definition
  '@type': Claim
  statement: A sales order is a request to sell a product to a customer, recording the order number, dates, channel, warehouse, currency, references to sales team, customer, store, and product, and the quantity, discount, unit price, and unit cost.
  about: concepts/sales-order
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# sales order

A sales order is a request to sell a product to a customer, recording the order number, dates, channel, warehouse, currency, references to sales team, customer, store, and product, and the quantity, discount, unit price, and unit cost.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`sales orders`](../tables/sales-orders.md); its other columns are on the table page.

## Rules computed per sales order

- [ProcuredDate year interpretation](../rules/procureddate-year-interpretation.md) (candidate): 17--> 2017
- [Order quantity range 1-8](../rules/order-quantity-range-1-8.md) (candidate): 1 - 8
- [net profit](../rules/net-profit.md) (candidate): net profit = Unit Price - Unit Cost

## Relationships of its table

- [sales orders._customerid → customers.customerid](../mappings/sales-orders-customerid-to-customers.md) (accepted)
- [sales orders._productid → products.productid](../mappings/sales-orders-productid-to-products.md) (accepted)
- [sales orders._salesteamid → sales team.salesteamid](../mappings/sales-orders-salesteamid-to-sales-team.md) (accepted)
- [sales orders._storeid → store locations.storeid](../mappings/sales-orders-storeid-to-store-locations.md) (accepted)

## Code lists of its columns

- [`sales orders.currencycode`](../values/sales-orders-col-currencycode.md)
- [`sales orders.Discount Applied`](../values/sales-orders-col-discount-applied.md)
- [`sales orders.Sales Channel`](../values/sales-orders-col-sales-channel.md)

## Open questions about its table

- Which unit does `sales orders.Discount Applied` use? ([table page](../tables/sales-orders.md))
- Which currency does `sales orders.Unit Price` use? ([table page](../tables/sales-orders.md))
- What does each value of `sales orders.warehousecode` stand for? ([table page](../tables/sales-orders.md))
- Which of `procureddate`, `orderdate`, `shipdate`, and `deliverydate` is the business date of a sales order? ([table page](../tables/sales-orders.md))
