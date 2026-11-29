---
type: rule
title: Normal range for WBC
description: 'Normal range: 3.5 < N < 9.0'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': rules/normal-range-for-wbc
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-wbc.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: range-classification
usesColumn: [tables/laboratory#col-wbc]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"wbc" > 3.5 AND "wbc" < 9.0'
executionCheck: Holds for 7841 of 12081 non-NULL rows of `laboratory`
operand:
- '@id': rules/normal-range-for-wbc#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-wbc
bound:
- '@id': rules/normal-range-for-wbc#bound-1
  comparison: '>'
  threshold: '3.5'
  inclusive: false
- '@id': rules/normal-range-for-wbc#bound-2
  comparison: <
  threshold: '9.0'
  inclusive: false
claim:
- '@id': rules/normal-range-for-wbc#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: 3.5 < N < 9.0'
  about: rules/normal-range-for-wbc
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-wbc]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: 3.5 < N < 9.0'
  assessment: {'@type': Assessment, supportState: supported}
---

# Normal range for WBC

Documented rule: Normal range: 3.5 < N < 9.0

Operator: `range-classification`. Columns: [`laboratory.wbc`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"wbc" > 3.5 AND "wbc" < 9.0
```

Execution check: Holds for 7841 of 12081 non-NULL rows of `laboratory`.

Operands: 1. value = [`laboratory.wbc`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `laboratory` row.

Bounds: value > 3.5 (exclusive); value < 9.0 (exclusive).

Documented in [`references/database-description#laboratory-wbc`](../references/database-description.md#laboratory-wbc): “Normal range: 3.5 < N < 9.0”
