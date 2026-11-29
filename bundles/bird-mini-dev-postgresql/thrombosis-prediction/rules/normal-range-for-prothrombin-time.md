---
type: rule
title: normal range for prothrombin time
description: 'Normal range: N < 14'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': rules/normal-range-for-prothrombin-time
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-prothrombin-time.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-pt]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"pt" < 14'
executionCheck: Holds for 438 of 621 non-NULL rows of `laboratory`
operand:
- '@id': rules/normal-range-for-prothrombin-time#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-pt
bound:
- '@id': rules/normal-range-for-prothrombin-time#bound-1
  comparison: <
  threshold: '14.0'
  inclusive: false
claim:
- '@id': rules/normal-range-for-prothrombin-time#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: N < 14'
  about: rules/normal-range-for-prothrombin-time
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-pt]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: N < 14'
  assessment: {'@type': Assessment, supportState: supported}
---

# normal range for prothrombin time

Documented rule: Normal range: N < 14

Operator: `comparison`. Columns: [`laboratory.pt`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"pt" < 14
```

Execution check: Holds for 438 of 621 non-NULL rows of `laboratory`.

Operands: 1. value = [`laboratory.pt`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `laboratory` row.

Bounds: value < 14 (exclusive).

Documented in [`references/database-description#laboratory-pt`](../references/database-description.md#laboratory-pt): “Normal range: N < 14”
