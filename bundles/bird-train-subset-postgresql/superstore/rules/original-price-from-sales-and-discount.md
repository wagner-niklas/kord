---
type: rule
title: original price from sales and discount
description: original price = sales / (1- discount)
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/superstore/
'@id': rules/original-price-from-sales-and-discount
'@type': Rule
isPartOf: ./
page: rules/original-price-from-sales-and-discount.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/order-line
inputGrain: concepts/order-line
operator: row-expression
usesColumn: [tables/central-superstore#col-discount, tables/central-superstore#col-sales, tables/east-superstore#col-discount, tables/east-superstore#col-sales, tables/south-superstore#col-discount, tables/south-superstore#col-sales, tables/west-superstore#col-discount, tables/west-superstore#col-sales]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CAST("sales" AS DOUBLE PRECISION) / (1 - CAST("discount" AS DOUBLE PRECISION))
executionCheck: Computed for 4646 of 4646 rows of `central_superstore`, from 1.68 to 17499.9; Computed for 5696 of 5696 rows of `east_superstore`, from 1.24 to 14999.9; Computed for 3240 of 3240 rows of `south_superstore`, from 1.68 to 45277; Computed for 6406 of 6406 rows of `west_superstore`, from 0.99 to 14000
appliesToEachTable: [tables/central-superstore, tables/east-superstore, tables/south-superstore, tables/west-superstore]
operand:
- '@id': rules/original-price-from-sales-and-discount#operand-1
  '@type': Operand
  position: 1
  role: numerator
  usesColumn: [tables/central-superstore#col-sales, tables/east-superstore#col-sales, tables/south-superstore#col-sales, tables/west-superstore#col-sales]
- '@id': rules/original-price-from-sales-and-discount#operand-2
  '@type': Operand
  position: 2
  role: denominator term
  usesColumn: [tables/central-superstore#col-discount, tables/east-superstore#col-discount, tables/south-superstore#col-discount, tables/west-superstore#col-discount]
claim:
- '@id': rules/original-price-from-sales-and-discount#documented
  '@type': Claim
  statement: 'Documented rule: original price = sales / (1- discount)'
  about: rules/original-price-from-sales-and-discount
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#central-superstore-discount, references/database-description#east-superstore-discount, references/database-description#south-superstore-discount, references/database-description#west-superstore-discount]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: original price = sales / (1- discount)
  assessment: {'@type': Assessment, supportState: supported}
---

# original price from sales and discount

Documented rule: original price = sales / (1- discount)

Operator: `row-expression`. Columns: [`central_superstore.discount`](../tables/central-superstore.md), [`central_superstore.sales`](../tables/central-superstore.md), [`east_superstore.discount`](../tables/east-superstore.md), [`east_superstore.sales`](../tables/east-superstore.md), [`south_superstore.discount`](../tables/south-superstore.md), [`south_superstore.sales`](../tables/south-superstore.md), [`west_superstore.discount`](../tables/west-superstore.md), [`west_superstore.sales`](../tables/west-superstore.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the value for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CAST("sales" AS DOUBLE PRECISION) / (1 - CAST("discount" AS DOUBLE PRECISION))
```

Execution check: Computed for 4646 of 4646 rows of `central_superstore`, from 1.68 to 17499.9; Computed for 5696 of 5696 rows of `east_superstore`, from 1.24 to 14999.9; Computed for 3240 of 3240 rows of `south_superstore`, from 1.68 to 45277; Computed for 6406 of 6406 rows of `west_superstore`, from 0.99 to 14000.

Applies to each of the tables `central_superstore`, `east_superstore`, `south_superstore` and `west_superstore` on its own: they have the same columns, and the documentation states this rule in the same words for each. Where several columns are listed for one operand or condition, use the column of the table the rule is applied to.

Operands: 1. numerator = [`central_superstore.sales`](../tables/central-superstore.md), [`east_superstore.sales`](../tables/east-superstore.md), [`south_superstore.sales`](../tables/south-superstore.md), [`west_superstore.sales`](../tables/west-superstore.md); 2. denominator term = [`central_superstore.discount`](../tables/central-superstore.md), [`east_superstore.discount`](../tables/east-superstore.md), [`south_superstore.discount`](../tables/south-superstore.md), [`west_superstore.discount`](../tables/west-superstore.md).

Computed per instance of [order line](../concepts/order-line.md): one value per `central_superstore` row; likewise for `east_superstore`, `south_superstore`, `west_superstore`.

Documented in the same words in [`references/database-description#central-superstore-discount`](../references/database-description.md#central-superstore-discount), [`references/database-description#east-superstore-discount`](../references/database-description.md#east-superstore-discount), [`references/database-description#south-superstore-discount`](../references/database-description.md#south-superstore-discount), [`references/database-description#west-superstore-discount`](../references/database-description.md#west-superstore-discount): “original price = sales / (1- discount)”
