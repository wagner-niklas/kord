---
type: rule
title: normal range for total protein
description: 'Normal range: 6.0 < N < 8.5'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': rules/normal-range-for-total-protein
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-total-protein.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: range-classification
usesColumn: [tables/laboratory#col-tp]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"tp" > 6.0 AND "tp" < 8.5'
executionCheck: Holds for 10073 of 11118 non-NULL rows of `laboratory`
operand:
- '@id': rules/normal-range-for-total-protein#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-tp
bound:
- '@id': rules/normal-range-for-total-protein#bound-1
  comparison: '>'
  threshold: '6.0'
  inclusive: false
- '@id': rules/normal-range-for-total-protein#bound-2
  comparison: <
  threshold: '8.5'
  inclusive: false
claim:
- '@id': rules/normal-range-for-total-protein#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: 6.0 < N < 8.5'
  about: rules/normal-range-for-total-protein
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-tp]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: 6.0 < N < 8.5'
  assessment: {'@type': Assessment, supportState: supported}
---

# normal range for total protein

Documented rule: Normal range: 6.0 < N < 8.5

Operator: `range-classification`. Columns: [`laboratory.tp`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"tp" > 6.0 AND "tp" < 8.5
```

Execution check: Holds for 10073 of 11118 non-NULL rows of `laboratory`.

Operands: 1. value = [`laboratory.tp`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `laboratory` row.

Bounds: value > 6.0 (exclusive); value < 8.5 (exclusive).

Documented in [`references/database-description#laboratory-tp`](../references/database-description.md#laboratory-tp): “Normal range: 6.0 < N < 8.5”
