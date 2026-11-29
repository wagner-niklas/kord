---
type: rule
title: Normal range for IGA
description: 'Normal range: 80 < N < 500'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': rules/normal-range-for-iga
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-iga.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-iga]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"iga" > 80 AND "iga" < 500'
executionCheck: Holds for 2204 of 2680 non-NULL rows of `laboratory`
operand:
- '@id': rules/normal-range-for-iga#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-iga
bound:
- '@id': rules/normal-range-for-iga#bound-1
  comparison: '>'
  threshold: '80.0'
  inclusive: false
- '@id': rules/normal-range-for-iga#bound-2
  comparison: <
  threshold: '500.0'
  inclusive: false
claim:
- '@id': rules/normal-range-for-iga#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: 80 < N < 500'
  about: rules/normal-range-for-iga
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-iga]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: 80 < N < 500'
  assessment: {'@type': Assessment, supportState: supported}
---

# Normal range for IGA

Documented rule: Normal range: 80 < N < 500

Operator: `comparison`. Columns: [`laboratory.iga`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"iga" > 80 AND "iga" < 500
```

Execution check: Holds for 2204 of 2680 non-NULL rows of `laboratory`.

Operands: 1. value = [`laboratory.iga`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `laboratory` row.

Bounds: value > 80 (exclusive); value < 500 (exclusive).

Documented in [`references/database-description#laboratory-iga`](../references/database-description.md#laboratory-iga): “Normal range: 80 < N < 500”
