---
type: rule
title: Normal range for blood glucose
description: 'Normal range: N < 180'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/thrombosis-prediction/
'@id': rules/normal-range-for-blood-glucose
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-blood-glucose.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-glu]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"GLU" < 180'
executionCheck: Holds for 1576 of 1705 non-NULL rows of `Laboratory`
operand:
- '@id': rules/normal-range-for-blood-glucose#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-glu
bound:
- '@id': rules/normal-range-for-blood-glucose#bound-1
  comparison: <
  threshold: '180.0'
  inclusive: false
claim:
- '@id': rules/normal-range-for-blood-glucose#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: N < 180'
  about: rules/normal-range-for-blood-glucose
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-glu]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: N < 180'
  assessment: {'@type': Assessment, supportState: supported}
---

# Normal range for blood glucose

Documented rule: Normal range: N < 180

Operator: `comparison`. Columns: [`Laboratory.GLU`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This SQLite SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"GLU" < 180
```

Execution check: Holds for 1576 of 1705 non-NULL rows of `Laboratory`.

Operands: 1. value = [`Laboratory.GLU`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `Laboratory` row.

Bounds: value < 180 (exclusive).

Documented in [`references/database-description#laboratory-glu`](../references/database-description.md#laboratory-glu): “Normal range: N < 180”
