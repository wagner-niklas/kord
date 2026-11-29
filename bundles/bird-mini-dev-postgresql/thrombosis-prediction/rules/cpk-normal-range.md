---
type: rule
title: CPK normal range
description: 'Normal range: N < 250'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': rules/cpk-normal-range
'@type': Rule
isPartOf: ./
page: rules/cpk-normal-range.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-cpk]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"cpk" < 250'
executionCheck: Holds for 4728 of 5016 non-NULL rows of `laboratory`
operand:
- '@id': rules/cpk-normal-range#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-cpk
bound:
- '@id': rules/cpk-normal-range#bound-1
  comparison: <
  threshold: '250.0'
  inclusive: false
claim:
- '@id': rules/cpk-normal-range#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: N < 250'
  about: rules/cpk-normal-range
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-cpk]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: N < 250'
  assessment: {'@type': Assessment, supportState: supported}
---

# CPK normal range

Documented rule: Normal range: N < 250

Operator: `comparison`. Columns: [`laboratory.cpk`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"cpk" < 250
```

Execution check: Holds for 4728 of 5016 non-NULL rows of `laboratory`.

Operands: 1. value = [`laboratory.cpk`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `laboratory` row.

Bounds: value < 250 (exclusive).

Documented in [`references/database-description#laboratory-cpk`](../references/database-description.md#laboratory-cpk): “Normal range: N < 250”
