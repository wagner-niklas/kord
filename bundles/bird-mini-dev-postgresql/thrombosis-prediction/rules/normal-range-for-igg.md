---
type: rule
title: Normal range for IGG
description: 'Normal range: 900 < N < 2000'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': rules/normal-range-for-igg
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-igg.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: range-classification
usesColumn: [tables/laboratory#col-igg]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"igg" > 900 AND "igg" < 2000'
executionCheck: Holds for 1764 of 2680 non-NULL rows of `laboratory`
operand:
- '@id': rules/normal-range-for-igg#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-igg
bound:
- '@id': rules/normal-range-for-igg#bound-1
  comparison: '>'
  threshold: '900.0'
  inclusive: false
- '@id': rules/normal-range-for-igg#bound-2
  comparison: <
  threshold: '2000.0'
  inclusive: false
claim:
- '@id': rules/normal-range-for-igg#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: 900 < N < 2000'
  about: rules/normal-range-for-igg
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-igg]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: 900 < N < 2000'
  assessment: {'@type': Assessment, supportState: supported}
---

# Normal range for IGG

Documented rule: Normal range: 900 < N < 2000

Operator: `range-classification`. Columns: [`laboratory.igg`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"igg" > 900 AND "igg" < 2000
```

Execution check: Holds for 1764 of 2680 non-NULL rows of `laboratory`.

Operands: 1. value = [`laboratory.igg`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `laboratory` row.

Bounds: value > 900 (exclusive); value < 2000 (exclusive).

Documented in [`references/database-description#laboratory-igg`](../references/database-description.md#laboratory-igg): “Normal range: 900 < N < 2000”
