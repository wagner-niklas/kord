---
type: rule
title: total cost of products
description: total cost of products =  sales / (1- discount) * quantity - profit
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/superstore/
'@id': rules/total-cost-of-products
'@type': Rule
isPartOf: ./
page: rules/total-cost-of-products.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/order-line
inputGrain: concepts/order-line
operator: row-expression
usesColumn: [tables/central-superstore#col-discount, tables/central-superstore#col-profit, tables/central-superstore#col-quantity, tables/central-superstore#col-sales, tables/east-superstore#col-discount, tables/east-superstore#col-profit, tables/east-superstore#col-quantity, tables/east-superstore#col-sales, tables/south-superstore#col-discount, tables/south-superstore#col-profit, tables/south-superstore#col-quantity, tables/south-superstore#col-sales, tables/west-superstore#col-discount, tables/west-superstore#col-profit, tables/west-superstore#col-quantity, tables/west-superstore#col-sales]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CAST("sales" AS DOUBLE PRECISION) / (1 - CAST("discount" AS DOUBLE PRECISION)) * CAST("quantity" AS DOUBLE PRECISION) - CAST("profit" AS DOUBLE PRECISION)
executionCheck: Computed for 4646 of 4646 rows of `central_superstore`, from 1.1584 to 123659; Computed for 5696 of 5696 rows of `east_superstore`, from 0.6572 to 81599.7; Computed for 3240 of 3240 rows of `south_superstore`, from 1.176 to 273473; Computed for 6406 of 6406 rows of `west_superstore`, from 0.5544 to 54027.3
appliesToEachTable: [tables/central-superstore, tables/east-superstore, tables/south-superstore, tables/west-superstore]
operand:
- '@id': rules/total-cost-of-products#operand-1
  '@type': Operand
  position: 1
  role: sales
  usesColumn: [tables/central-superstore#col-sales, tables/east-superstore#col-sales, tables/south-superstore#col-sales, tables/west-superstore#col-sales]
- '@id': rules/total-cost-of-products#operand-2
  '@type': Operand
  position: 2
  role: discount
  usesColumn: [tables/central-superstore#col-discount, tables/east-superstore#col-discount, tables/south-superstore#col-discount, tables/west-superstore#col-discount]
- '@id': rules/total-cost-of-products#operand-3
  '@type': Operand
  position: 3
  role: quantity
  usesColumn: [tables/central-superstore#col-quantity, tables/east-superstore#col-quantity, tables/south-superstore#col-quantity, tables/west-superstore#col-quantity]
- '@id': rules/total-cost-of-products#operand-4
  '@type': Operand
  position: 4
  role: profit
  usesColumn: [tables/central-superstore#col-profit, tables/east-superstore#col-profit, tables/south-superstore#col-profit, tables/west-superstore#col-profit]
claim:
- '@id': rules/total-cost-of-products#documented
  '@type': Claim
  statement: 'Documented rule: total cost of products =  sales / (1- discount) * quantity - profit'
  about: rules/total-cost-of-products
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#central-superstore-profit, references/database-description#east-superstore-profit, references/database-description#south-superstore-profit, references/database-description#west-superstore-profit]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: total cost of products =  sales / (1- discount) * quantity - profit
  assessment: {'@type': Assessment, supportState: supported}
---

# total cost of products

Documented rule: total cost of products =  sales / (1- discount) * quantity - profit

Operator: `row-expression`. Columns: [`central_superstore.discount`](../tables/central-superstore.md), [`central_superstore.profit`](../tables/central-superstore.md), [`central_superstore.quantity`](../tables/central-superstore.md), [`central_superstore.sales`](../tables/central-superstore.md), [`east_superstore.discount`](../tables/east-superstore.md), [`east_superstore.profit`](../tables/east-superstore.md), [`east_superstore.quantity`](../tables/east-superstore.md), [`east_superstore.sales`](../tables/east-superstore.md), [`south_superstore.discount`](../tables/south-superstore.md), [`south_superstore.profit`](../tables/south-superstore.md), [`south_superstore.quantity`](../tables/south-superstore.md), [`south_superstore.sales`](../tables/south-superstore.md), [`west_superstore.discount`](../tables/west-superstore.md), [`west_superstore.profit`](../tables/west-superstore.md), [`west_superstore.quantity`](../tables/west-superstore.md), [`west_superstore.sales`](../tables/west-superstore.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the value for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CAST("sales" AS DOUBLE PRECISION) / (1 - CAST("discount" AS DOUBLE PRECISION)) * CAST("quantity" AS DOUBLE PRECISION) - CAST("profit" AS DOUBLE PRECISION)
```

Execution check: Computed for 4646 of 4646 rows of `central_superstore`, from 1.1584 to 123659; Computed for 5696 of 5696 rows of `east_superstore`, from 0.6572 to 81599.7; Computed for 3240 of 3240 rows of `south_superstore`, from 1.176 to 273473; Computed for 6406 of 6406 rows of `west_superstore`, from 0.5544 to 54027.3.

Applies to each of the tables `central_superstore`, `east_superstore`, `south_superstore` and `west_superstore` on its own: they have the same columns, and the documentation states this rule in the same words for each. Where several columns are listed for one operand or condition, use the column of the table the rule is applied to.

Operands: 1. sales = [`central_superstore.sales`](../tables/central-superstore.md), [`east_superstore.sales`](../tables/east-superstore.md), [`south_superstore.sales`](../tables/south-superstore.md), [`west_superstore.sales`](../tables/west-superstore.md); 2. discount = [`central_superstore.discount`](../tables/central-superstore.md), [`east_superstore.discount`](../tables/east-superstore.md), [`south_superstore.discount`](../tables/south-superstore.md), [`west_superstore.discount`](../tables/west-superstore.md); 3. quantity = [`central_superstore.quantity`](../tables/central-superstore.md), [`east_superstore.quantity`](../tables/east-superstore.md), [`south_superstore.quantity`](../tables/south-superstore.md), [`west_superstore.quantity`](../tables/west-superstore.md); 4. profit = [`central_superstore.profit`](../tables/central-superstore.md), [`east_superstore.profit`](../tables/east-superstore.md), [`south_superstore.profit`](../tables/south-superstore.md), [`west_superstore.profit`](../tables/west-superstore.md).

Computed per instance of [order line](../concepts/order-line.md): one value per `central_superstore` row; likewise for `east_superstore`, `south_superstore`, `west_superstore`.

Documented in the same words in [`references/database-description#central-superstore-profit`](../references/database-description.md#central-superstore-profit), [`references/database-description#east-superstore-profit`](../references/database-description.md#east-superstore-profit), [`references/database-description#south-superstore-profit`](../references/database-description.md#south-superstore-profit), [`references/database-description#west-superstore-profit`](../references/database-description.md#west-superstore-profit): “total cost of products =  sales / (1- discount) * quantity - profit”
