---
type: rule
title: Normal range for DNA-II
description: 'Normal range: N < 8'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/thrombosis-prediction/
'@id': rules/normal-range-for-dna-ii
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-dna-ii.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-dna-ii]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"DNA-II" < 8'
executionCheck: Holds for 0 of 0 non-NULL rows of `Laboratory`
operand:
- '@id': rules/normal-range-for-dna-ii#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-dna-ii
bound:
- '@id': rules/normal-range-for-dna-ii#bound-1
  comparison: <
  threshold: '8.0'
  inclusive: false
claim:
- '@id': rules/normal-range-for-dna-ii#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: N < 8'
  about: rules/normal-range-for-dna-ii
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-dna-ii]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: N < 8'
  assessment: {'@type': Assessment, supportState: supported}
---

# Normal range for DNA-II

Documented rule: Normal range: N < 8

Operator: `comparison`. Columns: [`Laboratory.DNA-II`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This SQLite SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"DNA-II" < 8
```

Execution check: Holds for 0 of 0 non-NULL rows of `Laboratory`.

Operands: 1. value = [`Laboratory.DNA-II`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `Laboratory` row.

Bounds: value < 8 (exclusive).

Documented in [`references/database-description#laboratory-dna-ii`](../references/database-description.md#laboratory-dna-ii): “Normal range: N < 8”
