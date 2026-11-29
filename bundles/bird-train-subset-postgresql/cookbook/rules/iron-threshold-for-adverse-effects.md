---
type: rule
title: iron threshold for adverse effects
description: if iron > 20mg
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cookbook/
'@id': rules/iron-threshold-for-adverse-effects
'@type': Rule
isPartOf: ./
page: rules/iron-threshold-for-adverse-effects.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/nutrition-facts
inputGrain: concepts/nutrition-facts
operator: comparison
usesColumn: [tables/nutrition#col-iron]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"iron" > 20'
executionCheck: Holds for 3 of 878 non-NULL rows of `nutrition`
operand:
- '@id': rules/iron-threshold-for-adverse-effects#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/nutrition#col-iron
bound:
- '@id': rules/iron-threshold-for-adverse-effects#bound-1
  comparison: '>'
  threshold: '20.0'
  inclusive: false
unitText: mg
claim:
- '@id': rules/iron-threshold-for-adverse-effects#documented
  '@type': Claim
  statement: 'Documented rule: if iron > 20mg'
  about: rules/iron-threshold-for-adverse-effects
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#nutrition-iron]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: if iron > 20mg, it will lead to
  assessment: {'@type': Assessment, supportState: supported}
---

# iron threshold for adverse effects

Documented rule: if iron > 20mg

Operator: `comparison`. Columns: [`nutrition.iron`](../tables/nutrition.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"iron" > 20
```

Execution check: Holds for 3 of 878 non-NULL rows of `nutrition`.

Operands: 1. value = [`nutrition.iron`](../tables/nutrition.md).

Computed per instance of [nutrition facts](../concepts/nutrition-facts.md): one value per `nutrition` row.

Bounds: value > 20 (exclusive).

Unit as written: mg.

Documented in [`references/database-description#nutrition-iron`](../references/database-description.md#nutrition-iron): “if iron > 20mg, it will lead to”
