---
type: rule
title: albumin normal range
description: 'Normal range: 3.5 < N < 5.5'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/thrombosis-prediction/
'@id': rules/albumin-normal-range
'@type': Rule
isPartOf: ./
page: rules/albumin-normal-range.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: range-classification
usesColumn: [tables/laboratory#col-alb]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '`ALB` > 3.5 AND `ALB` < 5.5'
executionCheck: Holds for 10021 of 11068 non-NULL rows of `Laboratory`
operand:
- '@id': rules/albumin-normal-range#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-alb
bound:
- '@id': rules/albumin-normal-range#bound-1
  comparison: '>'
  threshold: '3.5'
  inclusive: false
- '@id': rules/albumin-normal-range#bound-2
  comparison: <
  threshold: '5.5'
  inclusive: false
claim:
- '@id': rules/albumin-normal-range#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: 3.5 < N < 5.5'
  about: rules/albumin-normal-range
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-alb]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: 3.5 < N < 5.5'
  assessment: {'@type': Assessment, supportState: supported}
---

# albumin normal range

Documented rule: Normal range: 3.5 < N < 5.5

Operator: `range-classification`. Columns: [`Laboratory.ALB`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This MySQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
`ALB` > 3.5 AND `ALB` < 5.5
```

Execution check: Holds for 10021 of 11068 non-NULL rows of `Laboratory`.

Operands: 1. value = [`Laboratory.ALB`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `Laboratory` row.

Bounds: value > 3.5 (exclusive); value < 5.5 (exclusive).

Documented in [`references/database-description#laboratory-alb`](../references/database-description.md#laboratory-alb): “Normal range: 3.5 < N < 5.5”
