---
type: rule
title: LDH normal range
description: 'Normal range: N < 500'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': rules/ldh-normal-range
'@type': Rule
isPartOf: ./
page: rules/ldh-normal-range.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-ldh]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"ldh" < 500'
executionCheck: Holds for 10016 of 11305 non-NULL rows of `laboratory`
operand:
- '@id': rules/ldh-normal-range#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-ldh
bound:
- '@id': rules/ldh-normal-range#bound-1
  comparison: <
  threshold: '500.0'
  inclusive: false
claim:
- '@id': rules/ldh-normal-range#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: N < 500'
  about: rules/ldh-normal-range
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-ldh]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: N < 500'
  assessment: {'@type': Assessment, supportState: supported}
---

# LDH normal range

Documented rule: Normal range: N < 500

Operator: `comparison`. Columns: [`laboratory.ldh`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"ldh" < 500
```

Execution check: Holds for 10016 of 11305 non-NULL rows of `laboratory`.

Operands: 1. value = [`laboratory.ldh`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `laboratory` row.

Bounds: value < 500 (exclusive).

Documented in [`references/database-description#laboratory-ldh`](../references/database-description.md#laboratory-ldh): “Normal range: N < 500”
