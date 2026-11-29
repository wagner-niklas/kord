---
type: rule
title: Normal range for fibrinogen
description: 'Normal range: 150 < N < 450'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': rules/normal-range-for-fibrinogen
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-fibrinogen.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: range-classification
usesColumn: [tables/laboratory#col-fg]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"fg" > 150 AND "fg" < 450'
executionCheck: Holds for 0 of 455 non-NULL rows of `laboratory`
operand:
- '@id': rules/normal-range-for-fibrinogen#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-fg
bound:
- '@id': rules/normal-range-for-fibrinogen#bound-1
  comparison: from
  threshold: '150.0'
  inclusive: false
- '@id': rules/normal-range-for-fibrinogen#bound-2
  comparison: to
  threshold: '450.0'
  inclusive: false
claim:
- '@id': rules/normal-range-for-fibrinogen#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: 150 < N < 450'
  about: rules/normal-range-for-fibrinogen
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-fg]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: 150 < N < 450'
  assessment: {'@type': Assessment, supportState: supported}
---

# Normal range for fibrinogen

Documented rule: Normal range: 150 < N < 450

Operator: `range-classification`. Columns: [`laboratory.fg`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"fg" > 150 AND "fg" < 450
```

Execution check: Holds for 0 of 455 non-NULL rows of `laboratory`.

Operands: 1. value = [`laboratory.fg`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `laboratory` row.

Bounds: value from 150 (exclusive); value to 450 (exclusive).

Documented in [`references/database-description#laboratory-fg`](../references/database-description.md#laboratory-fg): “Normal range: 150 < N < 450”
