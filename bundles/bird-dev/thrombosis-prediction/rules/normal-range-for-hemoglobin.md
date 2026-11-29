---
type: rule
title: Normal range for Hemoglobin
description: 'Normal range: 10 < N < 17'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/thrombosis-prediction/
'@id': rules/normal-range-for-hemoglobin
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-hemoglobin.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-hgb]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"HGB" > 10 AND "HGB" < 17'
executionCheck: Holds for 10826 of 12081 non-NULL rows of `Laboratory`
operand:
- '@id': rules/normal-range-for-hemoglobin#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-hgb
bound:
- '@id': rules/normal-range-for-hemoglobin#bound-1
  comparison: '>'
  threshold: '10.0'
  inclusive: false
- '@id': rules/normal-range-for-hemoglobin#bound-2
  comparison: <
  threshold: '17.0'
  inclusive: false
claim:
- '@id': rules/normal-range-for-hemoglobin#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: 10 < N < 17'
  about: rules/normal-range-for-hemoglobin
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-hgb]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: 10 < N < 17'
  assessment: {'@type': Assessment, supportState: supported}
---

# Normal range for Hemoglobin

Documented rule: Normal range: 10 < N < 17

Operator: `comparison`. Columns: [`Laboratory.HGB`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This SQLite SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"HGB" > 10 AND "HGB" < 17
```

Execution check: Holds for 10826 of 12081 non-NULL rows of `Laboratory`.

Operands: 1. value = [`Laboratory.HGB`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `Laboratory` row.

Bounds: value > 10 (exclusive); value < 17 (exclusive).

Documented in [`references/database-description#laboratory-hgb`](../references/database-description.md#laboratory-hgb): “Normal range: 10 < N < 17”
