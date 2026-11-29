---
type: rule
title: Normal range for complement 3
description: 'Normal range: N > 35'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': rules/normal-range-for-complement-3
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-complement-3.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-c3]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"c3" > 35'
executionCheck: Holds for 5368 of 5461 non-NULL rows of `laboratory`
operand:
- '@id': rules/normal-range-for-complement-3#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-c3
bound:
- '@id': rules/normal-range-for-complement-3#bound-1
  comparison: '>'
  threshold: '35.0'
  inclusive: false
claim:
- '@id': rules/normal-range-for-complement-3#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: N > 35'
  about: rules/normal-range-for-complement-3
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-c3]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: N > 35'
  assessment: {'@type': Assessment, supportState: supported}
---

# Normal range for complement 3

Documented rule: Normal range: N > 35

Operator: `comparison`. Columns: [`laboratory.c3`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"c3" > 35
```

Execution check: Holds for 5368 of 5461 non-NULL rows of `laboratory`.

Operands: 1. value = [`laboratory.c3`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `laboratory` row.

Bounds: value > 35 (exclusive).

Documented in [`references/database-description#laboratory-c3`](../references/database-description.md#laboratory-c3): “Normal range: N > 35”
