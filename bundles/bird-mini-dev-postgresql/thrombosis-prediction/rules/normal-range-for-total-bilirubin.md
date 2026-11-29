---
type: rule
title: Normal range for total bilirubin
description: 'Normal range: N < 2.0'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': rules/normal-range-for-total-bilirubin
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-total-bilirubin.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-t-bil]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"T-BIL" < 2.0'
executionCheck: Holds for 9555 of 9621 non-NULL rows of `laboratory`
operand:
- '@id': rules/normal-range-for-total-bilirubin#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-t-bil
bound:
- '@id': rules/normal-range-for-total-bilirubin#bound-1
  comparison: <
  threshold: '2.0'
  inclusive: false
claim:
- '@id': rules/normal-range-for-total-bilirubin#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: N < 2.0'
  about: rules/normal-range-for-total-bilirubin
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

# Normal range for total bilirubin

Documented rule: Normal range: N < 2.0

Operator: `comparison`. Columns: [`laboratory.T-BIL`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"T-BIL" < 2.0
```

Execution check: Holds for 9555 of 9621 non-NULL rows of `laboratory`.

Operands: 1. value = [`laboratory.T-BIL`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `laboratory` row.

Bounds: value < 2.0 (exclusive).

Documented in [`references/database-description#laboratory-t-bil`](../references/database-description.md#laboratory-t-bil): “Normal range: N < 2.0”
