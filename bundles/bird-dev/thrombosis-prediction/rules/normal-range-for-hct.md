---
type: rule
title: Normal range for HCT
description: 'Normal range: 29 < N < 52'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/thrombosis-prediction/
'@id': rules/normal-range-for-hct
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-hct.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: range-classification
usesColumn: [tables/laboratory#col-hct]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"HCT" > 29 AND "HCT" < 52'
executionCheck: Holds for 11442 of 12081 non-NULL rows of `Laboratory`
operand:
- '@id': rules/normal-range-for-hct#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-hct
bound:
- '@id': rules/normal-range-for-hct#bound-1
  comparison: '>'
  threshold: '29.0'
  inclusive: false
- '@id': rules/normal-range-for-hct#bound-2
  comparison: <
  threshold: '52.0'
  inclusive: false
claim:
- '@id': rules/normal-range-for-hct#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: 29 < N < 52'
  about: rules/normal-range-for-hct
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-hct]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: 29 < N < 52'
  assessment: {'@type': Assessment, supportState: supported}
---

# Normal range for HCT

Documented rule: Normal range: 29 < N < 52

Operator: `range-classification`. Columns: [`Laboratory.HCT`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This SQLite SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"HCT" > 29 AND "HCT" < 52
```

Execution check: Holds for 11442 of 12081 non-NULL rows of `Laboratory`.

Operands: 1. value = [`Laboratory.HCT`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `Laboratory` row.

Bounds: value > 29 (exclusive); value < 52 (exclusive).

Documented in [`references/database-description#laboratory-hct`](../references/database-description.md#laboratory-hct): “Normal range: 29 < N < 52”
