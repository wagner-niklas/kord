---
type: rule
title: total time of the recipe
description: the total time of the recipe = prep_min + cook_min + stnd_min
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cookbook/
'@id': rules/total-time-of-the-recipe
'@type': Rule
isPartOf: ./
page: rules/total-time-of-the-recipe.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/recipe
inputGrain: concepts/recipe
operator: row-sum
usesColumn: [tables/recipe#col-cook-min, tables/recipe#col-prep-min, tables/recipe#col-stnd-min]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"prep_min" + "cook_min" + "stnd_min"'
executionCheck: Computed for 878 of 1031 rows of `recipe`, from 0 to 3000
operand:
- '@id': rules/total-time-of-the-recipe#operand-1
  '@type': Operand
  position: 1
  role: addend
  usesColumn: tables/recipe#col-prep-min
- '@id': rules/total-time-of-the-recipe#operand-2
  '@type': Operand
  position: 2
  role: addend
  usesColumn: tables/recipe#col-cook-min
- '@id': rules/total-time-of-the-recipe#operand-3
  '@type': Operand
  position: 3
  role: addend
  usesColumn: tables/recipe#col-stnd-min
claim:
- '@id': rules/total-time-of-the-recipe#documented
  '@type': Claim
  statement: 'Documented rule: the total time of the recipe = prep_min + cook_min + stnd_min'
  about: rules/total-time-of-the-recipe
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#recipe-stnd-min]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the total time of the recipe = prep_min + cook_min + stnd_min
  assessment: {'@type': Assessment, supportState: supported}
---

# total time of the recipe

Documented rule: the total time of the recipe = prep_min + cook_min + stnd_min

Operator: `row-sum`. Columns: [`recipe.cook_min`](../tables/recipe.md), [`recipe.prep_min`](../tables/recipe.md), [`recipe.stnd_min`](../tables/recipe.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the value for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"prep_min" + "cook_min" + "stnd_min"
```

Execution check: Computed for 878 of 1031 rows of `recipe`, from 0 to 3000.

Operands: 1. addend = [`recipe.prep_min`](../tables/recipe.md); 2. addend = [`recipe.cook_min`](../tables/recipe.md); 3. addend = [`recipe.stnd_min`](../tables/recipe.md).

Computed per instance of [recipe](../concepts/recipe.md): one value per `recipe` row.

Documented in [`references/database-description#recipe-stnd-min`](../references/database-description.md#recipe-stnd-min): “the total time of the recipe = prep_min + cook_min + stnd_min”
