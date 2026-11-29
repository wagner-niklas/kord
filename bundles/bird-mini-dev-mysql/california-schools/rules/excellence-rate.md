---
type: rule
title: Excellence Rate
description: Excellence Rate = NumGE1500 / NumTstTakr
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/california-schools/
'@id': rules/excellence-rate
'@type': Rule
isPartOf: ./
page: rules/excellence-rate.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/sat-score-results
inputGrain: concepts/sat-score-results
operator: row-quotient
usesColumn: [tables/satscores#col-numge1500, tables/satscores#col-numtsttakr]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CAST(`NumGE1500` AS DOUBLE) / NULLIF(CAST(`NumTstTakr` AS DOUBLE), 0)
executionCheck: Computed for 1673 of 2269 rows of `satscores`, from 0 to 0.982036
operand:
- '@id': rules/excellence-rate#operand-1
  '@type': Operand
  position: 1
  role: numerator
  usesColumn: tables/satscores#col-numge1500
- '@id': rules/excellence-rate#operand-2
  '@type': Operand
  position: 2
  role: denominator
  usesColumn: tables/satscores#col-numtsttakr
claim:
- '@id': rules/excellence-rate#documented
  '@type': Claim
  statement: 'Documented rule: Excellence Rate = NumGE1500 / NumTstTakr'
  about: rules/excellence-rate
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#satscores-numge1500]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: Excellence Rate = NumGE1500 / NumTstTakr
  assessment: {'@type': Assessment, supportState: supported}
---

# Excellence Rate

Documented rule: Excellence Rate = NumGE1500 / NumTstTakr

Operator: `row-quotient`. Columns: [`satscores.NumGE1500`](../tables/satscores.md), [`satscores.NumTstTakr`](../tables/satscores.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This MySQL SQL computes the value for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CAST(`NumGE1500` AS DOUBLE) / NULLIF(CAST(`NumTstTakr` AS DOUBLE), 0)
```

Execution check: Computed for 1673 of 2269 rows of `satscores`, from 0 to 0.982036.

Operands: 1. numerator = [`satscores.NumGE1500`](../tables/satscores.md); 2. denominator = [`satscores.NumTstTakr`](../tables/satscores.md).

Computed per instance of [SAT score results](../concepts/sat-score-results.md): one value per `satscores` row.

Documented in [`references/database-description#satscores-numge1500`](../references/database-description.md#satscores-numge1500): “Excellence Rate = NumGE1500 / NumTstTakr”
