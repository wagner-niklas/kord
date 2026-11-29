---
type: concept
title: customer
description: A customer of the car retail business, identified by a unique customer number.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/car-retails/
'@id': concepts/customer
'@type': Concept
isPartOf: ./
page: concepts/customer.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/customers]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/customers#col-customername
  scopeTable: tables/customers
  role: label
  description: the name when the customer registered
  label: customers.customerName
- '@type': Mapping
  mapsColumn: tables/orders#col-customernumber
  scopeTable: tables/orders
  role: reference
  description: customer who placed the order
  label: orders.customerNumber
- '@type': Mapping
  mapsColumn: tables/payments#col-customernumber
  scopeTable: tables/payments
  role: reference
  description: customer who made the payment
  label: payments.customerNumber
claim:
- '@id': concepts/customer#definition
  '@type': Claim
  statement: A customer of the car retail business, identified by a unique customer number.
  about: concepts/customer
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#customers-customernumber]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique id number of customer
  assessment: {'@type': Assessment, supportState: supported}
---

# customer

A customer of the car retail business, identified by a unique customer number.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#customers-customernumber`](../references/database-description.md#customers-customernumber): “unique id number of customer”

Instances: rows of [`customers`](../tables/customers.md), named by `customerName`; its other columns are on the table page.

## Columns

- [`customers.customerName`](../tables/customers.md) (label): the name when the customer registered. Reached from `orders` via `customerNumber` ([mappings/orders-customernumber-to-customers](../mappings/orders-customernumber-to-customers.md), accepted); `payments` via `customerNumber` ([mappings/payments-customernumber-to-customers](../mappings/payments-customernumber-to-customers.md), accepted).
- [`orders.customerNumber`](../tables/orders.md) (reference): customer who placed the order. Refers to `customers` through [mappings/orders-customernumber-to-customers](../mappings/orders-customernumber-to-customers.md) (accepted).
- [`payments.customerNumber`](../tables/payments.md) (reference): customer who made the payment. Refers to `customers` through [mappings/payments-customernumber-to-customers](../mappings/payments-customernumber-to-customers.md) (accepted).

## Relationships of its table

- [customers.salesRepEmployeeNumber → employees.employeeNumber](../mappings/customers-salesrepemployeenumber-to-employees.md) (accepted)
- [orders.customerNumber → customers.customerNumber](../mappings/orders-customernumber-to-customers.md) (accepted)
- [payments.customerNumber → customers.customerNumber](../mappings/payments-customernumber-to-customers.md) (accepted)

## Open questions about its table

- Which currency and unit do the monetary columns `customers.creditLimit`, `orderdetails.priceEach`, `payments.amount`, `products.buyPrice`, and `products.MSRP` use? ([table page](../tables/customers.md))
- What do the values in `customers.state` and `offices.state` represent? Are they state abbreviations, province codes, or other administrative region codes? ([table page](../tables/customers.md))
