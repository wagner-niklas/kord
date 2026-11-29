---
type: rule
title: Normal range for ALP
description: 'Normal range: N < 300'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/thrombosis-prediction/
'@id': rules/normal-range-for-alp
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-alp.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-alp]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"ALP" < 300'
executionCheck: Holds for 10778 of 11151 non-NULL rows of `Laboratory`
operand:
- '@id': rules/normal-range-for-alp#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-alp
bound:
- '@id': rules/normal-range-for-alp#bound-1
  comparison: <
  threshold: '300.0'
  inclusive: false
claim:
- '@id': rules/normal-range-for-alp#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: N < 300'
  about: rules/normal-range-for-alp
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-alp]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: N < 300'
  assessment: {'@type': Assessment, supportState: supported}
---

# Normal range for ALP

Documented rule: Normal range: N < 300

Operator: `comparison`. Columns: [`Laboratory.ALP`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This SQLite SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"ALP" < 300
```

Execution check: Holds for 10778 of 11151 non-NULL rows of `Laboratory`.

Operands: 1. value = [`Laboratory.ALP`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `Laboratory` row.

Bounds: value < 300 (exclusive).

Documented in [`references/database-description#laboratory-alp`](../references/database-description.md#laboratory-alp): “Normal range: N < 300”
