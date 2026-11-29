---
type: rule
title: Normal range for RBC
description: 'Normal range: 3.5 < N < 6.0'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': rules/normal-range-for-rbc
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-rbc.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: range-classification
usesColumn: [tables/laboratory#col-rbc]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"rbc" > 3.5 AND "rbc" < 6.0'
executionCheck: Holds for 11054 of 12081 non-NULL rows of `laboratory`
operand:
- '@id': rules/normal-range-for-rbc#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-rbc
bound:
- '@id': rules/normal-range-for-rbc#bound-1
  comparison: '>'
  threshold: '3.5'
  inclusive: false
- '@id': rules/normal-range-for-rbc#bound-2
  comparison: <
  threshold: '6.0'
  inclusive: false
claim:
- '@id': rules/normal-range-for-rbc#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: 3.5 < N < 6.0'
  about: rules/normal-range-for-rbc
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-rbc]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: 3.5 < N < 6.0'
  assessment: {'@type': Assessment, supportState: supported}
---

# Normal range for RBC

Documented rule: Normal range: 3.5 < N < 6.0

Operator: `range-classification`. Columns: [`laboratory.rbc`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"rbc" > 3.5 AND "rbc" < 6.0
```

Execution check: Holds for 11054 of 12081 non-NULL rows of `laboratory`.

Operands: 1. value = [`laboratory.rbc`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `laboratory` row.

Bounds: value > 3.5 (exclusive); value < 6.0 (exclusive).

Documented in [`references/database-description#laboratory-rbc`](../references/database-description.md#laboratory-rbc): “Normal range: 3.5 < N < 6.0”
