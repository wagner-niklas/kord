---
type: rule
title: Normal range for creatinine
description: 'Normal range: N < 1.5'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/thrombosis-prediction/
'@id': rules/normal-range-for-creatinine
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-creatinine.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-cre]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"CRE" < 1.5'
executionCheck: Holds for 10892 of 11253 non-NULL rows of `Laboratory`
operand:
- '@id': rules/normal-range-for-creatinine#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-cre
bound:
- '@id': rules/normal-range-for-creatinine#bound-1
  comparison: <
  threshold: '1.5'
  inclusive: false
claim:
- '@id': rules/normal-range-for-creatinine#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: N < 1.5'
  about: rules/normal-range-for-creatinine
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-cre]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: N < 1.5'
  assessment: {'@type': Assessment, supportState: supported}
---

# Normal range for creatinine

Documented rule: Normal range: N < 1.5

Operator: `comparison`. Columns: [`Laboratory.CRE`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This SQLite SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"CRE" < 1.5
```

Execution check: Holds for 10892 of 11253 non-NULL rows of `Laboratory`.

Operands: 1. value = [`Laboratory.CRE`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `Laboratory` row.

Bounds: value < 1.5 (exclusive).

Documented in [`references/database-description#laboratory-cre`](../references/database-description.md#laboratory-cre): “Normal range: N < 1.5”
