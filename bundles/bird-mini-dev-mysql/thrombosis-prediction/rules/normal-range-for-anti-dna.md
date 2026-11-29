---
type: rule
title: Normal range for anti-DNA
description: N < 8
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/thrombosis-prediction/
'@id': rules/normal-range-for-anti-dna
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-anti-dna.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-dna]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CASE WHEN (`DNA` REGEXP '^[[:space:]]*[-+]?([0-9]+([.][0-9]*)?|[.][0-9]+)[[:space:]]*$') THEN CAST(`DNA` AS DOUBLE) END < 8
executionCheck: Holds for 5 of 69 non-NULL rows of `Laboratory`
operand:
- '@id': rules/normal-range-for-anti-dna#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-dna
bound:
- '@id': rules/normal-range-for-anti-dna#bound-1
  comparison: <
  threshold: '8.0'
  inclusive: false
missingPrerequisite:
- '@id': rules/normal-range-for-anti-dna#numeric-interpretation-1
  '@type': KnowledgeGap
  label: Numeric interpretation required
  description: '`Laboratory.DNA` stores 69 of its 69 non-NULL values as numbers written as text, and MySQL compares them with a number after converting the text to a number, so the direct comparison and the numeric cast agree on these values; the bounds compare the numeric value, CAST(`Laboratory.DNA` AS DOUBLE), which reads every stored value in full, since each is one complete number.'
  scope: scopes/snapshot-v1
claim:
- '@id': rules/normal-range-for-anti-dna#documented
  '@type': Claim
  statement: 'Documented rule: N < 8'
  about: rules/normal-range-for-anti-dna
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-dna]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: N < 8'
  assessment: {'@type': Assessment, supportState: supported}
---

# Normal range for anti-DNA

Documented rule: N < 8

Operator: `comparison`. Columns: [`Laboratory.DNA`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This MySQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CASE WHEN (`DNA` REGEXP '^[[:space:]]*[-+]?([0-9]+([.][0-9]*)?|[.][0-9]+)[[:space:]]*$') THEN CAST(`DNA` AS DOUBLE) END < 8
```

Execution check: Holds for 5 of 69 non-NULL rows of `Laboratory`.

Operands: 1. value = [`Laboratory.DNA`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `Laboratory` row.

Bounds: value < 8 (exclusive).

Numeric interpretation required (found by a consistency check against the stored values):

- `Laboratory.DNA` stores 69 of its 69 non-NULL values as numbers written as text, and MySQL compares them with a number after converting the text to a number, so the direct comparison and the numeric cast agree on these values; the bounds compare the numeric value, CAST(`Laboratory.DNA` AS DOUBLE), which reads every stored value in full, since each is one complete number.

Documented in [`references/database-description#laboratory-dna`](../references/database-description.md#laboratory-dna): “Normal range: N < 8”
