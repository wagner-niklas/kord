---
type: rule
title: net profit
description: net profit = Unit Price - Unit Cost
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/regional-sales/
'@id': rules/net-profit
'@type': Rule
isPartOf: ./
page: rules/net-profit.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/sales-order
inputGrain: concepts/sales-order
operator: row-difference
usesColumn: [tables/sales-orders#col-unit-cost, tables/sales-orders#col-unit-price]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CASE WHEN (REPLACE("Unit Price", ',', '') ~ '^[[:space:]]*[-+]?([0-9]+([.][0-9]*)?|[.][0-9]+)[[:space:]]*$') THEN CAST(REPLACE("Unit Price", ',', '') AS DOUBLE PRECISION) END - CASE WHEN (REPLACE("Unit Cost", ',', '') ~ '^[[:space:]]*[-+]?([0-9]+([.][0-9]*)?|[.][0-9]+)[[:space:]]*$') THEN CAST(REPLACE("Unit Cost", ',', '') AS DOUBLE PRECISION) END
executionCheck: Computed for 7991 of 7991 rows of `sales orders`, from 25.12 to 3863.22
operand:
- '@id': rules/net-profit#operand-1
  '@type': Operand
  position: 1
  role: minuend
  usesColumn: tables/sales-orders#col-unit-price
- '@id': rules/net-profit#operand-2
  '@type': Operand
  position: 2
  role: subtrahend
  usesColumn: tables/sales-orders#col-unit-cost
claim:
- '@id': rules/net-profit#documented
  '@type': Claim
  statement: 'Documented rule: net profit = Unit Price - Unit Cost'
  about: rules/net-profit
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#sales-orders-unit-cost]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: net profit = Unit Price - Unit Cost
  assessment: {'@type': Assessment, supportState: supported}
---

# net profit

Documented rule: net profit = Unit Price - Unit Cost

Operator: `row-difference`. Columns: [`sales orders.Unit Cost`](../tables/sales-orders.md), [`sales orders.Unit Price`](../tables/sales-orders.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the value for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CASE WHEN (REPLACE("Unit Price", ',', '') ~ '^[[:space:]]*[-+]?([0-9]+([.][0-9]*)?|[.][0-9]+)[[:space:]]*$') THEN CAST(REPLACE("Unit Price", ',', '') AS DOUBLE PRECISION) END - CASE WHEN (REPLACE("Unit Cost", ',', '') ~ '^[[:space:]]*[-+]?([0-9]+([.][0-9]*)?|[.][0-9]+)[[:space:]]*$') THEN CAST(REPLACE("Unit Cost", ',', '') AS DOUBLE PRECISION) END
```

Execution check: Computed for 7991 of 7991 rows of `sales orders`, from 25.12 to 3863.22.

Operands: 1. minuend = [`sales orders.Unit Price`](../tables/sales-orders.md); 2. subtrahend = [`sales orders.Unit Cost`](../tables/sales-orders.md).

Computed per instance of [sales order](../concepts/sales-order.md): one value per `sales orders` row.

Documented in [`references/database-description#sales-orders-unit-cost`](../references/database-description.md#sales-orders-unit-cost): “net profit = Unit Price - Unit Cost”
