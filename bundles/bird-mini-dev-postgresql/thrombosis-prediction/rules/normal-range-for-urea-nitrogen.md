---
type: rule
title: normal range for urea nitrogen
description: N < 30
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': rules/normal-range-for-urea-nitrogen
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-urea-nitrogen.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-un]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"un" < 30'
executionCheck: Holds for 10840 of 11238 non-NULL rows of `laboratory`
operand:
- '@id': rules/normal-range-for-urea-nitrogen#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-un
bound:
- '@id': rules/normal-range-for-urea-nitrogen#bound-1
  comparison: <
  threshold: '30.0'
  inclusive: false
claim:
- '@id': rules/normal-range-for-urea-nitrogen#documented
  '@type': Claim
  statement: 'Documented rule: N < 30'
  about: rules/normal-range-for-urea-nitrogen
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-un]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: N < 30'
  assessment: {'@type': Assessment, supportState: supported}
---

# normal range for urea nitrogen

Documented rule: N < 30

Operator: `comparison`. Columns: [`laboratory.un`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"un" < 30
```

Execution check: Holds for 10840 of 11238 non-NULL rows of `laboratory`.

Operands: 1. value = [`laboratory.un`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `laboratory` row.

Bounds: value < 30 (exclusive).

Documented in [`references/database-description#laboratory-un`](../references/database-description.md#laboratory-un): “Normal range: N < 30”
