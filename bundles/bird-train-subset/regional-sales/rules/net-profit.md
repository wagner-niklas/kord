---
type: rule
title: net profit
description: net profit = Unit Price - Unit Cost
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset/regional-sales/
'@id': rules/net-profit
'@type': Rule
isPartOf: ./
page: rules/net-profit.md
generated: {'@id': activities/build-bird-train-subset-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/sales-order
inputGrain: concepts/sales-order
operator: row-difference
usesColumn: [tables/sales-orders#col-unit-cost, tables/sales-orders#col-unit-price]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CASE WHEN (TRIM(REPLACE("Unit Price", ',', '')) NOT GLOB '*[^0-9.+-]*' AND TRIM(REPLACE("Unit Price", ',', '')) GLOB '*[0-9]*' AND SUBSTR(TRIM(REPLACE("Unit Price", ',', '')), 2) NOT GLOB '*[+-]*' AND TRIM(REPLACE("Unit Price", ',', '')) NOT GLOB '*.*.*') THEN CAST(REPLACE("Unit Price", ',', '') AS REAL) END - CASE WHEN (TRIM(REPLACE("Unit Cost", ',', '')) NOT GLOB '*[^0-9.+-]*' AND TRIM(REPLACE("Unit Cost", ',', '')) GLOB '*[0-9]*' AND SUBSTR(TRIM(REPLACE("Unit Cost", ',', '')), 2) NOT GLOB '*[+-]*' AND TRIM(REPLACE("Unit Cost", ',', '')) NOT GLOB '*.*.*') THEN CAST(REPLACE("Unit Cost", ',', '') AS REAL) END
executionCheck: Computed for 7991 of 7991 rows of `Sales Orders`, from 25.12 to 3863.22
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

Operator: `row-difference`. Columns: [`Sales Orders.Unit Cost`](../tables/sales-orders.md), [`Sales Orders.Unit Price`](../tables/sales-orders.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This SQLite SQL computes the value for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CASE WHEN (TRIM(REPLACE("Unit Price", ',', '')) NOT GLOB '*[^0-9.+-]*' AND TRIM(REPLACE("Unit Price", ',', '')) GLOB '*[0-9]*' AND SUBSTR(TRIM(REPLACE("Unit Price", ',', '')), 2) NOT GLOB '*[+-]*' AND TRIM(REPLACE("Unit Price", ',', '')) NOT GLOB '*.*.*') THEN CAST(REPLACE("Unit Price", ',', '') AS REAL) END - CASE WHEN (TRIM(REPLACE("Unit Cost", ',', '')) NOT GLOB '*[^0-9.+-]*' AND TRIM(REPLACE("Unit Cost", ',', '')) GLOB '*[0-9]*' AND SUBSTR(TRIM(REPLACE("Unit Cost", ',', '')), 2) NOT GLOB '*[+-]*' AND TRIM(REPLACE("Unit Cost", ',', '')) NOT GLOB '*.*.*') THEN CAST(REPLACE("Unit Cost", ',', '') AS REAL) END
```

Execution check: Computed for 7991 of 7991 rows of `Sales Orders`, from 25.12 to 3863.22.

Operands: 1. minuend = [`Sales Orders.Unit Price`](../tables/sales-orders.md); 2. subtrahend = [`Sales Orders.Unit Cost`](../tables/sales-orders.md).

Computed per instance of [sales order](../concepts/sales-order.md): one value per `Sales Orders` row.

Documented in [`references/database-description#sales-orders-unit-cost`](../references/database-description.md#sales-orders-unit-cost): “net profit = Unit Price - Unit Cost”
