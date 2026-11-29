---
type: rule
title: HCT normal range
description: 'Normal range: 29 < N < 52'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': rules/hct-normal-range
'@type': Rule
isPartOf: ./
page: rules/hct-normal-range.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: range-classification
usesColumn: [tables/laboratory#col-hct]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"hct" > 29 AND "hct" < 52'
executionCheck: Holds for 11442 of 12081 non-NULL rows of `laboratory`
operand:
- '@id': rules/hct-normal-range#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-hct
bound:
- '@id': rules/hct-normal-range#bound-1
  comparison: '>'
  threshold: '29.0'
  inclusive: false
- '@id': rules/hct-normal-range#bound-2
  comparison: <
  threshold: '52.0'
  inclusive: false
claim:
- '@id': rules/hct-normal-range#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: 29 < N < 52'
  about: rules/hct-normal-range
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

# HCT normal range

Documented rule: Normal range: 29 < N < 52

Operator: `range-classification`. Columns: [`laboratory.hct`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"hct" > 29 AND "hct" < 52
```

Execution check: Holds for 11442 of 12081 non-NULL rows of `laboratory`.

Operands: 1. value = [`laboratory.hct`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `laboratory` row.

Bounds: value > 29 (exclusive); value < 52 (exclusive).

Documented in [`references/database-description#laboratory-hct`](../references/database-description.md#laboratory-hct): “Normal range: 29 < N < 52”
