---
type: concept
title: order
description: A customer order, identified by a unique order number.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
'@id': concepts/order
'@type': Concept
isPartOf: ./
page: concepts/order.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/orders]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/orderdetails#col-ordernumber
  scopeTable: tables/orderdetails
  role: reference
  description: order to which the line item belongs
  label: orderdetails.ordernumber
claim:
- '@id': concepts/order#definition
  '@type': Claim
  statement: A customer order, identified by a unique order number.
  about: concepts/order
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#orders-ordernumber]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique order number
  assessment: {'@type': Assessment, supportState: supported}
---

# order

A customer order, identified by a unique order number.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#orders-ordernumber`](../references/database-description.md#orders-ordernumber): “unique order number”

Instances: rows of [`orders`](../tables/orders.md); its other columns are on the table page.

## Columns

- [`orderdetails.ordernumber`](../tables/orderdetails.md) (reference): order to which the line item belongs. Refers to `orders` through [mappings/orderdetails-ordernumber-to-orders](../mappings/orderdetails-ordernumber-to-orders.md) (accepted).

## Relationships of its table

- [orderdetails.ordernumber → orders.ordernumber](../mappings/orderdetails-ordernumber-to-orders.md) (accepted)
- [orders.customernumber → customers.customernumber](../mappings/orders-customernumber-to-customers.md) (accepted)

## Open questions about its table

- Which of `orders.orderdate`, `orders.requireddate`, and `orders.shippeddate` is the business date of an order? ([table page](../tables/orders.md))
