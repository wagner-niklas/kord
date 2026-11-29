---
type: rule
title: normal range for total cholesterol
description: 'Normal range: N < 250'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': rules/normal-range-for-total-cholesterol
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-total-cholesterol.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-t-cho]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"T-CHO" < 250'
executionCheck: Holds for 9119 of 10664 non-NULL rows of `laboratory`
operand:
- '@id': rules/normal-range-for-total-cholesterol#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-t-cho
bound:
- '@id': rules/normal-range-for-total-cholesterol#bound-1
  comparison: <
  threshold: '250.0'
  inclusive: false
claim:
- '@id': rules/normal-range-for-total-cholesterol#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: N < 250'
  about: rules/normal-range-for-total-cholesterol
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-t-cho]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: N < 250'
  assessment: {'@type': Assessment, supportState: supported}
---

# normal range for total cholesterol

Documented rule: Normal range: N < 250

Operator: `comparison`. Columns: [`laboratory.T-CHO`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"T-CHO" < 250
```

Execution check: Holds for 9119 of 10664 non-NULL rows of `laboratory`.

Operands: 1. value = [`laboratory.T-CHO`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `laboratory` row.

Bounds: value < 250 (exclusive).

Documented in [`references/database-description#laboratory-t-cho`](../references/database-description.md#laboratory-t-cho): “Normal range: N < 250”
