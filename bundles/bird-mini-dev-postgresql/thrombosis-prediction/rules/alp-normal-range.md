---
type: rule
title: ALP normal range
description: N < 300
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': rules/alp-normal-range
'@type': Rule
isPartOf: ./
page: rules/alp-normal-range.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-alp]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"alp" < 300'
executionCheck: Holds for 10778 of 11151 non-NULL rows of `laboratory`
operand:
- '@id': rules/alp-normal-range#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-alp
bound:
- '@id': rules/alp-normal-range#bound-1
  comparison: <
  threshold: '300.0'
  inclusive: false
claim:
- '@id': rules/alp-normal-range#documented
  '@type': Claim
  statement: 'Documented rule: N < 300'
  about: rules/alp-normal-range
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-alp]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: N < 300'
  assessment: {'@type': Assessment, supportState: supported}
---

# ALP normal range

Documented rule: N < 300

Operator: `comparison`. Columns: [`laboratory.alp`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"alp" < 300
```

Execution check: Holds for 10778 of 11151 non-NULL rows of `laboratory`.

Operands: 1. value = [`laboratory.alp`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `laboratory` row.

Bounds: value < 300 (exclusive).

Documented in [`references/database-description#laboratory-alp`](../references/database-description.md#laboratory-alp): “Normal range: N < 300”
