---
type: concept
title: customer
description: A customer is identified by a unique CustomerID and is associated with a segment and a currency.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/debit-card-specializing/
'@id': concepts/customer
'@type': Concept
isPartOf: ./
page: concepts/customer.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/customers]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/transactions-1k#col-customerid
  scopeTable: tables/transactions-1k
  role: reference
  description: customer who made the transaction
  label: transactions_1k.customerid
- '@type': Mapping
  mapsColumn: tables/yearmonth#col-customerid
  scopeTable: tables/yearmonth
  role: reference
  description: customer for whom the consumption is recorded
  label: yearmonth.customerid
claim:
- '@id': concepts/customer#definition
  '@type': Claim
  statement: A customer is identified by a unique CustomerID and is associated with a segment and a currency.
  about: concepts/customer
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#customers-customerid]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: identification of the customer
  assessment: {'@type': Assessment, supportState: supported}
---

# customer

A customer is identified by a unique CustomerID and is associated with a segment and a currency.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#customers-customerid`](../references/database-description.md#customers-customerid): “identification of the customer”

Instances: rows of [`customers`](../tables/customers.md); its other columns are on the table page.

## Columns

- [`transactions_1k.customerid`](../tables/transactions-1k.md) (reference): customer who made the transaction. Refers to `customers` through [mappings/transactions-1k-customerid-to-customers](../mappings/transactions-1k-customerid-to-customers.md) (candidate).
- [`yearmonth.customerid`](../tables/yearmonth.md) (reference): customer for whom the consumption is recorded. Refers to `customers` through [mappings/yearmonth-customerid-to-customers](../mappings/yearmonth-customerid-to-customers.md) (accepted).

## Relationships of its table

- [transactions_1k.customerid → customers.customerid](../mappings/transactions-1k-customerid-to-customers.md) (candidate)
- [yearmonth.customerid → customers.customerid](../mappings/yearmonth-customerid-to-customers.md) (accepted)

## Open questions about its table

- What do the codes 'SME', 'LAM', and 'KAM' in `customers.segment` stand for? ([table page](../tables/customers.md))
- What do the codes 'CZK' and 'EUR' in `customers.currency` stand for? ([table page](../tables/customers.md))
