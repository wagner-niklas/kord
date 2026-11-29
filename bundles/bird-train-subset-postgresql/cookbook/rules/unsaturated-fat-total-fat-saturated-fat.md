---
type: rule
title: unsaturated fat = total_fat - saturated fat
description: unsaturated fat = total_fat - saturated fat
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cookbook/
'@id': rules/unsaturated-fat-total-fat-saturated-fat
'@type': Rule
isPartOf: ./
page: rules/unsaturated-fat-total-fat-saturated-fat.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/nutrition-facts
inputGrain: concepts/nutrition-facts
operator: row-difference
usesColumn: [tables/nutrition#col-sat-fat, tables/nutrition#col-total-fat]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"total_fat" - "sat_fat"'
executionCheck: Computed for 878 of 878 rows of `nutrition`, from -0.02 to 41.93
operand:
- '@id': rules/unsaturated-fat-total-fat-saturated-fat#operand-1
  '@type': Operand
  position: 1
  role: minuend
  usesColumn: tables/nutrition#col-total-fat
- '@id': rules/unsaturated-fat-total-fat-saturated-fat#operand-2
  '@type': Operand
  position: 2
  role: subtrahend
  usesColumn: tables/nutrition#col-sat-fat
claim:
- '@id': rules/unsaturated-fat-total-fat-saturated-fat#documented
  '@type': Claim
  statement: 'Documented rule: unsaturated fat = total_fat - saturated fat'
  about: rules/unsaturated-fat-total-fat-saturated-fat
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#nutrition-sat-fat]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'commonsense evidence: unsaturated fat = total_fat - saturated fat'
  assessment: {'@type': Assessment, supportState: supported}
---

# unsaturated fat = total_fat - saturated fat

Documented rule: unsaturated fat = total_fat - saturated fat

Operator: `row-difference`. Columns: [`nutrition.sat_fat`](../tables/nutrition.md), [`nutrition.total_fat`](../tables/nutrition.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the value for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"total_fat" - "sat_fat"
```

Execution check: Computed for 878 of 878 rows of `nutrition`, from -0.02 to 41.93.

Operands: 1. minuend = [`nutrition.total_fat`](../tables/nutrition.md); 2. subtrahend = [`nutrition.sat_fat`](../tables/nutrition.md).

Computed per instance of [nutrition facts](../concepts/nutrition-facts.md): one value per `nutrition` row.

Documented in [`references/database-description#nutrition-sat-fat`](../references/database-description.md#nutrition-sat-fat): “commonsense evidence: unsaturated fat = total_fat - saturated fat”
