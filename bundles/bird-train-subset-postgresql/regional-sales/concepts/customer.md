---
type: concept
title: customer
description: A customer is identified by a unique customer ID and has a name.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/regional-sales/
'@id': concepts/customer
'@type': Concept
isPartOf: ./
page: concepts/customer.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/customers]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/customers#col-customer-names
  scopeTable: tables/customers
  role: label
  description: name of the customer
  label: customers.Customer Names
- '@type': Mapping
  mapsColumn: tables/sales-orders#col-customerid
  scopeTable: tables/sales-orders
  role: reference
  description: customer who placed the order
  label: sales orders._customerid
claim:
- '@id': concepts/customer#definition
  '@type': Claim
  statement: A customer is identified by a unique customer ID and has a name.
  about: concepts/customer
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#customers-customerid]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique id number indicating which customer
  assessment: {'@type': Assessment, supportState: supported}
---

# customer

A customer is identified by a unique customer ID and has a name.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#customers-customerid`](../references/database-description.md#customers-customerid): “unique id number indicating which customer”

Instances: rows of [`customers`](../tables/customers.md), named by `Customer Names`; its other columns are on the table page.

## Columns

- [`customers.Customer Names`](../tables/customers.md) (label): name of the customer. Reached from `sales orders` via `_customerid` ([mappings/sales-orders-customerid-to-customers](../mappings/sales-orders-customerid-to-customers.md), accepted).
- [`sales orders._customerid`](../tables/sales-orders.md) (reference): customer who placed the order. Refers to `customers` through [mappings/sales-orders-customerid-to-customers](../mappings/sales-orders-customerid-to-customers.md) (accepted).

## Relationships of its table

- [sales orders._customerid → customers.customerid](../mappings/sales-orders-customerid-to-customers.md) (accepted)
