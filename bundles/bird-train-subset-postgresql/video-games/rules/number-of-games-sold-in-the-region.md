---
type: rule
title: number of games sold in the region
description: The number of games sold in the region = num_sales * 100000
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': rules/number-of-games-sold-in-the-region
'@type': Rule
isPartOf: ./
page: rules/number-of-games-sold-in-the-region.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/regional-game-platform-sales
inputGrain: concepts/regional-game-platform-sales
operator: row-expression
usesColumn: [tables/region-sales#col-num-sales]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"num_sales" * 100000'
executionCheck: Computed for 65320 of 65320 rows of `region_sales`, from 0 to 4.149e+06
operand:
- '@id': rules/number-of-games-sold-in-the-region#operand-1
  '@type': Operand
  position: 1
  role: multiplier
  usesColumn: tables/region-sales#col-num-sales
claim:
- '@id': rules/number-of-games-sold-in-the-region#documented
  '@type': Claim
  statement: 'Documented rule: The number of games sold in the region = num_sales * 100000'
  about: rules/number-of-games-sold-in-the-region
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#region-sales-num-sales]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: The number of games sold in the region = num_sales * 100000.
  assessment: {'@type': Assessment, supportState: supported}
---

# number of games sold in the region

Documented rule: The number of games sold in the region = num_sales * 100000

Operator: `row-expression`. Columns: [`region_sales.num_sales`](../tables/region-sales.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the value for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"num_sales" * 100000
```

Execution check: Computed for 65320 of 65320 rows of `region_sales`, from 0 to 4.149e+06.

Operands: 1. multiplier = [`region_sales.num_sales`](../tables/region-sales.md).

Computed per instance of [regional game platform sales](../concepts/regional-game-platform-sales.md): one value per `region_sales` row.

Documented in [`references/database-description#region-sales-num-sales`](../references/database-description.md#region-sales-num-sales): “The number of games sold in the region = num_sales * 100000.”
