---
type: rule
title: APTT normal range
description: 'Normal range: N < 45'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': rules/aptt-normal-range
'@type': Rule
isPartOf: ./
page: rules/aptt-normal-range.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-aptt]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"aptt" < 45'
executionCheck: Holds for 0 of 51 non-NULL rows of `laboratory`
operand:
- '@id': rules/aptt-normal-range#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-aptt
bound:
- '@id': rules/aptt-normal-range#bound-1
  comparison: <
  threshold: '45.0'
  inclusive: false
claim:
- '@id': rules/aptt-normal-range#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: N < 45'
  about: rules/aptt-normal-range
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-aptt]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: N < 45'
  assessment: {'@type': Assessment, supportState: supported}
---

# APTT normal range

Documented rule: Normal range: N < 45

Operator: `comparison`. Columns: [`laboratory.aptt`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"aptt" < 45
```

Execution check: Holds for 0 of 51 non-NULL rows of `laboratory`.

Operands: 1. value = [`laboratory.aptt`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `laboratory` row.

Bounds: value < 45 (exclusive).

Documented in [`references/database-description#laboratory-aptt`](../references/database-description.md#laboratory-aptt): “Normal range: N < 45”
