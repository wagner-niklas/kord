---
type: rule
title: negative profit deficiency
description: if the value is negative
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/superstore/
'@id': rules/negative-profit-deficiency
'@type': Rule
isPartOf: ./
page: rules/negative-profit-deficiency.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/order-line
inputGrain: concepts/order-line
operator: comparison
usesColumn: [tables/central-superstore#col-profit, tables/east-superstore#col-profit, tables/south-superstore#col-profit, tables/west-superstore#col-profit]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"profit" < 0'
executionCheck: Holds for 1482 of 4646 non-NULL rows of `central_superstore`; Holds for 1106 of 5696 non-NULL rows of `east_superstore`; Holds for 518 of 3240 non-NULL rows of `south_superstore`; Holds for 636 of 6406 non-NULL rows of `west_superstore`
appliesToEachTable: [tables/central-superstore, tables/east-superstore, tables/south-superstore, tables/west-superstore]
operand:
- '@id': rules/negative-profit-deficiency#operand-1
  '@type': Operand
  position: 1
  role: profit
  usesColumn: [tables/central-superstore#col-profit, tables/east-superstore#col-profit, tables/south-superstore#col-profit, tables/west-superstore#col-profit]
bound:
- '@id': rules/negative-profit-deficiency#bound-1
  comparison: <
  threshold: '0.0'
  inclusive: false
claim:
- '@id': rules/negative-profit-deficiency#documented
  '@type': Claim
  statement: 'Documented rule: if the value is negative'
  about: rules/negative-profit-deficiency
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#central-superstore-profit, references/database-description#east-superstore-profit, references/database-description#south-superstore-profit, references/database-description#west-superstore-profit]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: if the value is negative
  assessment: {'@type': Assessment, supportState: supported}
---

# negative profit deficiency

Documented rule: if the value is negative

Operator: `comparison`. Columns: [`central_superstore.profit`](../tables/central-superstore.md), [`east_superstore.profit`](../tables/east-superstore.md), [`south_superstore.profit`](../tables/south-superstore.md), [`west_superstore.profit`](../tables/west-superstore.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"profit" < 0
```

Execution check: Holds for 1482 of 4646 non-NULL rows of `central_superstore`; Holds for 1106 of 5696 non-NULL rows of `east_superstore`; Holds for 518 of 3240 non-NULL rows of `south_superstore`; Holds for 636 of 6406 non-NULL rows of `west_superstore`.

Applies to each of the tables `central_superstore`, `east_superstore`, `south_superstore` and `west_superstore` on its own: they have the same columns, and the documentation states this rule in the same words for each. Where several columns are listed for one operand or condition, use the column of the table the rule is applied to.

Operands: 1. profit = [`central_superstore.profit`](../tables/central-superstore.md), [`east_superstore.profit`](../tables/east-superstore.md), [`south_superstore.profit`](../tables/south-superstore.md), [`west_superstore.profit`](../tables/west-superstore.md).

Computed per instance of [order line](../concepts/order-line.md): one value per `central_superstore` row; likewise for `east_superstore`, `south_superstore`, `west_superstore`.

Bounds: value < 0 (exclusive).

Documented in the same words in [`references/database-description#central-superstore-profit`](../references/database-description.md#central-superstore-profit), [`references/database-description#east-superstore-profit`](../references/database-description.md#east-superstore-profit), [`references/database-description#south-superstore-profit`](../references/database-description.md#south-superstore-profit), [`references/database-description#west-superstore-profit`](../references/database-description.md#west-superstore-profit): “if the value is negative”
