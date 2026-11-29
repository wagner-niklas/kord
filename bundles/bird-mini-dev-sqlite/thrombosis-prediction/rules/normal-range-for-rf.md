---
type: rule
title: Normal range for RF
description: 'Normal range: N < 20'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-sqlite/thrombosis-prediction/
'@id': rules/normal-range-for-rf
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-rf.md
generated: {'@id': activities/build-bird-mini-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-rf]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CASE WHEN (TRIM("RF") NOT GLOB '*[^0-9.+-]*' AND TRIM("RF") GLOB '*[0-9]*' AND SUBSTR(TRIM("RF"), 2) NOT GLOB '*[+-]*' AND TRIM("RF") NOT GLOB '*.*.*') THEN CAST("RF" AS REAL) END < 20
executionCheck: Holds for 33 of 3337 non-NULL rows of `Laboratory` (1400 of them read as numbers)
operand:
- '@id': rules/normal-range-for-rf#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-rf
bound:
- '@id': rules/normal-range-for-rf#bound-1
  comparison: <
  threshold: '20.0'
  inclusive: false
missingPrerequisite:
- '@id': rules/normal-range-for-rf#open-question-1
  '@type': KnowledgeGap
  label: Open question from a consistency check
  description: '`Laboratory.RF` also stores values that are not numbers (`<40` (606), `<20.5` (187), `<19.5` (163), `<20.0` (144), `<10` (103); 1937 of 3337 non-NULL values); the bounds do not say how to treat them, and CAST(... AS REAL) does not reject them (SQLite reads a value without a leading number as 0).'
  scope: scopes/snapshot-v1
- '@id': rules/normal-range-for-rf#numeric-interpretation-1
  '@type': KnowledgeGap
  label: Numeric interpretation required
  description: '`Laboratory.RF` stores 1400 of its 3337 non-NULL values as numbers written as text, and SQLite does not compare those by size against a number (among them `RF < 20` holds for 389, `CAST(RF AS REAL) < 20` for 33, the stored `100.2` being one that differs); the bounds compare the numeric value, CAST(`Laboratory.RF` AS REAL), which reads only the numeric values in full; the other values are named separately.'
  scope: scopes/snapshot-v1
claim:
- '@id': rules/normal-range-for-rf#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: N < 20'
  about: rules/normal-range-for-rf
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-rf]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: N < 20'
  assessment: {'@type': Assessment, supportState: supported}
---

# Normal range for RF

Documented rule: Normal range: N < 20

Operator: `comparison`. Columns: [`Laboratory.RF`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This SQLite SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CASE WHEN (TRIM("RF") NOT GLOB '*[^0-9.+-]*' AND TRIM("RF") GLOB '*[0-9]*' AND SUBSTR(TRIM("RF"), 2) NOT GLOB '*[+-]*' AND TRIM("RF") NOT GLOB '*.*.*') THEN CAST("RF" AS REAL) END < 20
```

Execution check: Holds for 33 of 3337 non-NULL rows of `Laboratory` (1400 of them read as numbers).

Operands: 1. value = [`Laboratory.RF`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `Laboratory` row.

Bounds: value < 20 (exclusive).

Numeric interpretation required (found by a consistency check against the stored values):

- `Laboratory.RF` stores 1400 of its 3337 non-NULL values as numbers written as text, and SQLite does not compare those by size against a number (among them `RF < 20` holds for 389, `CAST(RF AS REAL) < 20` for 33, the stored `100.2` being one that differs); the bounds compare the numeric value, CAST(`Laboratory.RF` AS REAL), which reads only the numeric values in full; the other values are named separately.

Open questions (found by a consistency check of this rule against itself, its quote and the stored values):

- `Laboratory.RF` also stores values that are not numbers (`<40` (606), `<20.5` (187), `<19.5` (163), `<20.0` (144), `<10` (103); 1937 of 3337 non-NULL values); the bounds do not say how to treat them, and CAST(... AS REAL) does not reject them (SQLite reads a value without a leading number as 0).

Documented in [`references/database-description#laboratory-rf`](../references/database-description.md#laboratory-rf): “Normal range: N < 20”
