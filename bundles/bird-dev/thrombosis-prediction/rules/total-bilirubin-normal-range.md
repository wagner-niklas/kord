---
type: rule
title: total bilirubin normal range
description: 'Normal range: N < 2.0'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/thrombosis-prediction/
'@id': rules/total-bilirubin-normal-range
'@type': Rule
isPartOf: ./
page: rules/total-bilirubin-normal-range.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-t-bil]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"T-BIL" < 2.0'
executionCheck: Holds for 9555 of 9621 non-NULL rows of `Laboratory`
operand:
- '@id': rules/total-bilirubin-normal-range#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-t-bil
bound:
- '@id': rules/total-bilirubin-normal-range#bound-1
  comparison: <
  threshold: '2.0'
  inclusive: false
claim:
- '@id': rules/total-bilirubin-normal-range#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: N < 2.0'
  about: rules/total-bilirubin-normal-range
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-t-bil]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: N < 2.0'
  assessment: {'@type': Assessment, supportState: supported}
---

# total bilirubin normal range

Documented rule: Normal range: N < 2.0

Operator: `comparison`. Columns: [`Laboratory.T-BIL`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This SQLite SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"T-BIL" < 2.0
```

Execution check: Holds for 9555 of 9621 non-NULL rows of `Laboratory`.

Operands: 1. value = [`Laboratory.T-BIL`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `Laboratory` row.

Bounds: value < 2.0 (exclusive).

Documented in [`references/database-description#laboratory-t-bil`](../references/database-description.md#laboratory-t-bil): “Normal range: N < 2.0”
