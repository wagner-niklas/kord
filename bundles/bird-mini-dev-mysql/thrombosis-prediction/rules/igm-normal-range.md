---
type: rule
title: IGM normal range
description: 'Normal range: 40 < N < 400'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/thrombosis-prediction/
'@id': rules/igm-normal-range
'@type': Rule
isPartOf: ./
page: rules/igm-normal-range.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-igm]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '`IGM` > 40 AND `IGM` < 400'
executionCheck: Holds for 2470 of 2678 non-NULL rows of `Laboratory`
operand:
- '@id': rules/igm-normal-range#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-igm
bound:
- '@id': rules/igm-normal-range#bound-1
  comparison: '>'
  threshold: '40.0'
  inclusive: false
- '@id': rules/igm-normal-range#bound-2
  comparison: <
  threshold: '400.0'
  inclusive: false
claim:
- '@id': rules/igm-normal-range#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: 40 < N < 400'
  about: rules/igm-normal-range
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-igm]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: 40 < N < 400'
  assessment: {'@type': Assessment, supportState: supported}
---

# IGM normal range

Documented rule: Normal range: 40 < N < 400

Operator: `comparison`. Columns: [`Laboratory.IGM`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This MySQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
`IGM` > 40 AND `IGM` < 400
```

Execution check: Holds for 2470 of 2678 non-NULL rows of `Laboratory`.

Operands: 1. value = [`Laboratory.IGM`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `Laboratory` row.

Bounds: value > 40 (exclusive); value < 400 (exclusive).

Documented in [`references/database-description#laboratory-igm`](../references/database-description.md#laboratory-igm): “Normal range: 40 < N < 400”
