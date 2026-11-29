---
type: rule
title: Order quantity range 1-8
description: 1 - 8
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/regional-sales/
'@id': rules/order-quantity-range-1-8
'@type': Rule
isPartOf: ./
page: rules/order-quantity-range-1-8.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/sales-order
inputGrain: concepts/sales-order
operator: range-classification
usesColumn: [tables/sales-orders#col-order-quantity]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"Order Quantity" >= 1 AND "Order Quantity" <= 8'
executionCheck: Holds for 7991 of 7991 non-NULL rows of `sales orders`
operand:
- '@id': rules/order-quantity-range-1-8#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/sales-orders#col-order-quantity
bound:
- '@id': rules/order-quantity-range-1-8#bound-1
  comparison: from
  threshold: '1.0'
- '@id': rules/order-quantity-range-1-8#bound-2
  comparison: to
  threshold: '8.0'
claim:
- '@id': rules/order-quantity-range-1-8#documented
  '@type': Claim
  statement: 'Documented rule: 1 - 8'
  about: rules/order-quantity-range-1-8
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#sales-orders-order-quantity]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: '1 - 8:'
  assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The rule interprets ''1 - 8'' as a range bound for Order Quantity, but the passage only lists ''1 - 8:'' as a heading followed by a description; it does not state that values are restricted to that range.'}
---

# Order quantity range 1-8

Documented rule: 1 - 8

Note: Critic: The rule interprets '1 - 8' as a range bound for Order Quantity, but the passage only lists '1 - 8:' as a heading followed by a description; it does not state that values are restricted to that range.

Operator: `range-classification`. Columns: [`sales orders.Order Quantity`](../tables/sales-orders.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"Order Quantity" >= 1 AND "Order Quantity" <= 8
```

Execution check: Holds for 7991 of 7991 non-NULL rows of `sales orders`. The Critic disputes this rule (see the note above); the SQL implements the rule as it is structured here.

Operands: 1. value = [`sales orders.Order Quantity`](../tables/sales-orders.md).

Computed per instance of [sales order](../concepts/sales-order.md): one value per `sales orders` row.

Bounds: value from 1; value to 8.

Documented in [`references/database-description#sales-orders-order-quantity`](../references/database-description.md#sales-orders-order-quantity): “1 - 8:”
