---
type: rule
title: Normal range for triglyceride
description: 'Normal range: N < 200'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': rules/normal-range-for-triglyceride
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-triglyceride.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-tg]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"tg" < 200'
executionCheck: Holds for 5632 of 6437 non-NULL rows of `laboratory`
operand:
- '@id': rules/normal-range-for-triglyceride#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-tg
bound:
- '@id': rules/normal-range-for-triglyceride#bound-1
  comparison: <
  threshold: '200.0'
  inclusive: false
claim:
- '@id': rules/normal-range-for-triglyceride#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: N < 200'
  about: rules/normal-range-for-triglyceride
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-tg]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: N < 200'
  assessment: {'@type': Assessment, supportState: supported}
---

# Normal range for triglyceride

Documented rule: Normal range: N < 200

Operator: `comparison`. Columns: [`laboratory.tg`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"tg" < 200
```

Execution check: Holds for 5632 of 6437 non-NULL rows of `laboratory`.

Operands: 1. value = [`laboratory.tg`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `laboratory` row.

Bounds: value < 200 (exclusive).

Documented in [`references/database-description#laboratory-tg`](../references/database-description.md#laboratory-tg): “Normal range: N < 200”
