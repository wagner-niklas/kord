---
type: rule
title: Normal range for complement 4
description: 'Normal range: N > 10'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': rules/normal-range-for-complement-4
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-complement-4.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-c4]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"c4" > 10'
executionCheck: Holds for 5010 of 5461 non-NULL rows of `laboratory`
operand:
- '@id': rules/normal-range-for-complement-4#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-c4
bound:
- '@id': rules/normal-range-for-complement-4#bound-1
  comparison: '>'
  threshold: '10.0'
  inclusive: false
claim:
- '@id': rules/normal-range-for-complement-4#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: N > 10'
  about: rules/normal-range-for-complement-4
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-c4]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: N > 10'
  assessment: {'@type': Assessment, supportState: supported}
---

# Normal range for complement 4

Documented rule: Normal range: N > 10

Operator: `comparison`. Columns: [`laboratory.c4`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"c4" > 10
```

Execution check: Holds for 5010 of 5461 non-NULL rows of `laboratory`.

Operands: 1. value = [`laboratory.c4`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `laboratory` row.

Bounds: value > 10 (exclusive).

Documented in [`references/database-description#laboratory-c4`](../references/database-description.md#laboratory-c4): “Normal range: N > 10”
