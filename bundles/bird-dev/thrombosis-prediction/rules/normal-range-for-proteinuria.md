---
type: rule
title: Normal range for proteinuria
description: 'Normal range: 0 < N < 30'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/thrombosis-prediction/
'@id': rules/normal-range-for-proteinuria
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-proteinuria.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: range-classification
usesColumn: [tables/laboratory#col-u-pro]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CASE WHEN (TRIM("U-PRO") NOT GLOB '*[^0-9.+-]*' AND TRIM("U-PRO") GLOB '*[0-9]*' AND SUBSTR(TRIM("U-PRO"), 2) NOT GLOB '*[+-]*' AND TRIM("U-PRO") NOT GLOB '*.*.*') THEN CAST("U-PRO" AS REAL) END > 0 AND CASE WHEN (TRIM("U-PRO") NOT GLOB '*[^0-9.+-]*' AND TRIM("U-PRO") GLOB '*[0-9]*' AND SUBSTR(TRIM("U-PRO"), 2) NOT GLOB '*[+-]*' AND TRIM("U-PRO") NOT GLOB '*.*.*') THEN CAST("U-PRO" AS REAL) END < 30
executionCheck: Holds for 801 of 9667 non-NULL rows of `Laboratory` (4179 of them read as numbers)
operand:
- '@id': rules/normal-range-for-proteinuria#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-u-pro
bound:
- '@id': rules/normal-range-for-proteinuria#bound-1
  comparison: '>'
  threshold: '0.0'
  inclusive: false
- '@id': rules/normal-range-for-proteinuria#bound-2
  comparison: <
  threshold: '30.0'
  inclusive: false
missingPrerequisite:
- '@id': rules/normal-range-for-proteinuria#open-question-1
  '@type': KnowledgeGap
  label: Open question from a consistency check
  description: '`Laboratory.U-PRO` also stores values that are not numbers (`-` (4579), `TR` (866), `+1(30)` (18), `>=1000` (11), `>=300` (6); 5488 of 9667 non-NULL values); the bounds do not say how to treat them, and CAST(... AS REAL) does not reject them (SQLite reads a value without a leading number as 0).'
  scope: scopes/snapshot-v1
- '@id': rules/normal-range-for-proteinuria#numeric-interpretation-1
  '@type': KnowledgeGap
  label: Numeric interpretation required
  description: '`Laboratory.U-PRO` stores 4179 of its 9667 non-NULL values as numbers written as text, and SQLite does not compare those by size against a number (among them `U-PRO < 30` holds for 3703, `CAST(U-PRO AS REAL) < 30` for 3586, the stored `100` being one that differs); the bounds compare the numeric value, CAST(`Laboratory.U-PRO` AS REAL), which reads only the numeric values in full; the other values are named separately.'
  scope: scopes/snapshot-v1
claim:
- '@id': rules/normal-range-for-proteinuria#documented
  '@type': Claim
  statement: 'Documented rule: Normal range: 0 < N < 30'
  about: rules/normal-range-for-proteinuria
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-u-pro]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: 0 < N < 30'
  assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The rule applies a numeric range to Laboratory.U-PRO, but the passage declares the column as text and the range ''0 < N < 30'' is not supported for a text column.'}
---

# Normal range for proteinuria

Documented rule: Normal range: 0 < N < 30

Note: Critic: The rule applies a numeric range to Laboratory.U-PRO, but the passage declares the column as text and the range '0 < N < 30' is not supported for a text column.

Operator: `range-classification`. Columns: [`Laboratory.U-PRO`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This SQLite SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CASE WHEN (TRIM("U-PRO") NOT GLOB '*[^0-9.+-]*' AND TRIM("U-PRO") GLOB '*[0-9]*' AND SUBSTR(TRIM("U-PRO"), 2) NOT GLOB '*[+-]*' AND TRIM("U-PRO") NOT GLOB '*.*.*') THEN CAST("U-PRO" AS REAL) END > 0 AND CASE WHEN (TRIM("U-PRO") NOT GLOB '*[^0-9.+-]*' AND TRIM("U-PRO") GLOB '*[0-9]*' AND SUBSTR(TRIM("U-PRO"), 2) NOT GLOB '*[+-]*' AND TRIM("U-PRO") NOT GLOB '*.*.*') THEN CAST("U-PRO" AS REAL) END < 30
```

Execution check: Holds for 801 of 9667 non-NULL rows of `Laboratory` (4179 of them read as numbers). The Critic disputes this rule (see the note above); the SQL implements the rule as it is structured here.

Operands: 1. value = [`Laboratory.U-PRO`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `Laboratory` row.

Bounds: value > 0 (exclusive); value < 30 (exclusive).

Numeric interpretation required (found by a consistency check against the stored values):

- `Laboratory.U-PRO` stores 4179 of its 9667 non-NULL values as numbers written as text, and SQLite does not compare those by size against a number (among them `U-PRO < 30` holds for 3703, `CAST(U-PRO AS REAL) < 30` for 3586, the stored `100` being one that differs); the bounds compare the numeric value, CAST(`Laboratory.U-PRO` AS REAL), which reads only the numeric values in full; the other values are named separately.

Open questions (found by a consistency check of this rule against itself, its quote and the stored values):

- `Laboratory.U-PRO` also stores values that are not numbers (`-` (4579), `TR` (866), `+1(30)` (18), `>=1000` (11), `>=300` (6); 5488 of 9667 non-NULL values); the bounds do not say how to treat them, and CAST(... AS REAL) does not reject them (SQLite reads a value without a leading number as 0).

Documented in [`references/database-description#laboratory-u-pro`](../references/database-description.md#laboratory-u-pro): “Normal range: 0 < N < 30”
