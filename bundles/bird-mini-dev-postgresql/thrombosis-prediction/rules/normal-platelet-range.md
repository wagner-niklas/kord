---
type: rule
title: normal platelet range
description: 'Normal range: 100 < N < 400'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': rules/normal-platelet-range
'@type': Rule
isPartOf: ./
page: rules/normal-platelet-range.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-plt]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"plt" > 100 AND "plt" < 400'
executionCheck: Holds for 10079 of 11287 non-NULL rows of `laboratory`
operand:
- '@id': rules/normal-platelet-range#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-plt
bound:
- '@id': rules/normal-platelet-range#bound-1
  comparison: '>'
  threshold: '100.0'
  inclusive: false
- '@id': rules/normal-platelet-range#bound-2
  comparison: <
  threshold: '400.0'
  inclusive: false
claim:
- '@id': rules/normal-platelet-range#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: 100 < N < 400'
  about: rules/normal-platelet-range
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-plt]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: 100 < N < 400'
  assessment: {'@type': Assessment, supportState: supported}
---

# normal platelet range

Documented rule: Normal range: 100 < N < 400

Operator: `comparison`. Columns: [`laboratory.plt`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"plt" > 100 AND "plt" < 400
```

Execution check: Holds for 10079 of 11287 non-NULL rows of `laboratory`.

Operands: 1. value = [`laboratory.plt`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `laboratory` row.

Bounds: value > 100 (exclusive); value < 400 (exclusive).

Documented in [`references/database-description#laboratory-plt`](../references/database-description.md#laboratory-plt): “Normal range: 100 < N < 400”
