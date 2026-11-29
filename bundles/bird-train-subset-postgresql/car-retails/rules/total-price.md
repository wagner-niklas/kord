---
type: rule
title: total price
description: total price = quantityOrdered x priceEach
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
'@id': rules/total-price
'@type': Rule
isPartOf: ./
page: rules/total-price.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/order-line-item
inputGrain: concepts/order-line-item
operator: row-product
usesColumn: [tables/orderdetails#col-priceeach, tables/orderdetails#col-quantityordered]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"quantityordered" * "priceeach"'
executionCheck: Computed for 2996 of 2996 rows of `orderdetails`, from 481.5 to 11503.1
operand:
- '@id': rules/total-price#operand-1
  '@type': Operand
  position: 1
  role: quantity
  usesColumn: tables/orderdetails#col-quantityordered
- '@id': rules/total-price#operand-2
  '@type': Operand
  position: 2
  role: unit price
  usesColumn: tables/orderdetails#col-priceeach
claim:
- '@id': rules/total-price#documented
  '@type': Claim
  statement: 'Documented rule: total price = quantityOrdered x priceEach'
  about: rules/total-price
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#orderdetails-priceeach]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: total price = quantityOrdered x priceEach
  assessment: {'@type': Assessment, supportState: supported}
---

# total price

Documented rule: total price = quantityOrdered x priceEach

Operator: `row-product`. Columns: [`orderdetails.priceeach`](../tables/orderdetails.md), [`orderdetails.quantityordered`](../tables/orderdetails.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the value for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"quantityordered" * "priceeach"
```

Execution check: Computed for 2996 of 2996 rows of `orderdetails`, from 481.5 to 11503.1.

Operands: 1. quantity = [`orderdetails.quantityordered`](../tables/orderdetails.md); 2. unit price = [`orderdetails.priceeach`](../tables/orderdetails.md).

Computed per instance of [order line item](../concepts/order-line-item.md): one value per `orderdetails` row.

Documented in [`references/database-description#orderdetails-priceeach`](../references/database-description.md#orderdetails-priceeach): “total price = quantityOrdered x priceEach”
