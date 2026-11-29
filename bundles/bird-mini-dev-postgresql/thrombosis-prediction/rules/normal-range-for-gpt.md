---
type: rule
title: Normal range for GPT
description: 'Normal range: N < 60'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': rules/normal-range-for-gpt
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-gpt.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-gpt]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"gpt" < 60'
executionCheck: Holds for 10384 of 11274 non-NULL rows of `laboratory`
operand:
- '@id': rules/normal-range-for-gpt#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-gpt
bound:
- '@id': rules/normal-range-for-gpt#bound-1
  comparison: <
  threshold: '60.0'
  inclusive: false
claim:
- '@id': rules/normal-range-for-gpt#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: N < 60'
  about: rules/normal-range-for-gpt
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-gpt]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: N < 60'
  assessment: {'@type': Assessment, supportState: supported}
---

# Normal range for GPT

Documented rule: Normal range: N < 60

Operator: `comparison`. Columns: [`laboratory.gpt`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"gpt" < 60
```

Execution check: Holds for 10384 of 11274 non-NULL rows of `laboratory`.

Operands: 1. value = [`laboratory.gpt`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `laboratory` row.

Bounds: value < 60 (exclusive).

Documented in [`references/database-description#laboratory-gpt`](../references/database-description.md#laboratory-gpt): “Normal range: N < 60”
