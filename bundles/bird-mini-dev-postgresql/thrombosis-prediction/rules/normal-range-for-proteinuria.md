---
type: rule
title: Normal range for proteinuria
description: 0 < N < 30
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': rules/normal-range-for-proteinuria
'@type': Rule
isPartOf: ./
page: rules/normal-range-for-proteinuria.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-u-pro]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CASE WHEN ("U-PRO" ~ '^[[:space:]]*[-+]?([0-9]+([.][0-9]*)?|[.][0-9]+)[[:space:]]*$') THEN CAST("U-PRO" AS DOUBLE PRECISION) END > 0 AND CASE WHEN ("U-PRO" ~ '^[[:space:]]*[-+]?([0-9]+([.][0-9]*)?|[.][0-9]+)[[:space:]]*$') THEN CAST("U-PRO" AS DOUBLE PRECISION) END < 30
executionCheck: Holds for 801 of 9667 non-NULL rows of `laboratory` (4179 of them read as numbers)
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
  description: '`laboratory.U-PRO` also stores values that are not numbers (`-` (4579), `TR` (866), `+1(30)` (18), `>=1000` (11), `>=300` (6); 5488 of 9667 non-NULL values); the bounds do not say how to treat them, and CAST(... AS DOUBLE PRECISION) rejects them: the cast fails with an error on a value that is not a number.'
  scope: scopes/snapshot-v1
- '@id': rules/normal-range-for-proteinuria#numeric-interpretation-1
  '@type': KnowledgeGap
  label: Numeric interpretation required
  description: '`laboratory.U-PRO` stores 4179 of its 9667 non-NULL values as numbers written as text, and PostgreSQL does not compare a text column with a number at all (the comparison is an error), so every comparison by size needs the numeric cast (among them `U-PRO > 0` cannot be evaluated, `CAST(U-PRO AS DOUBLE PRECISION) > 0` for 1394; among them `U-PRO < 30` cannot be evaluated, `CAST(U-PRO AS DOUBLE PRECISION) < 30` for 3586); the bounds compare the numeric value, CAST(`laboratory.U-PRO` AS DOUBLE PRECISION), which reads only the numeric values in full; the other values are named separately.'
  scope: scopes/snapshot-v1
claim:
- '@id': rules/normal-range-for-proteinuria#documented
  '@type': Claim
  statement: 'Documented rule: 0 < N < 30'
  about: rules/normal-range-for-proteinuria
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-u-pro]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: 0 < N < 30'
  assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage describes a normal range for a text column, but the record interprets it as a numeric threshold rule on a text column, which is not supported by the passage or schema.'}
---

# Normal range for proteinuria

Documented rule: 0 < N < 30

Note: Critic: The passage describes a normal range for a text column, but the record interprets it as a numeric threshold rule on a text column, which is not supported by the passage or schema.

Operator: `comparison`. Columns: [`laboratory.U-PRO`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CASE WHEN ("U-PRO" ~ '^[[:space:]]*[-+]?([0-9]+([.][0-9]*)?|[.][0-9]+)[[:space:]]*$') THEN CAST("U-PRO" AS DOUBLE PRECISION) END > 0 AND CASE WHEN ("U-PRO" ~ '^[[:space:]]*[-+]?([0-9]+([.][0-9]*)?|[.][0-9]+)[[:space:]]*$') THEN CAST("U-PRO" AS DOUBLE PRECISION) END < 30
```

Execution check: Holds for 801 of 9667 non-NULL rows of `laboratory` (4179 of them read as numbers). The Critic disputes this rule (see the note above); the SQL implements the rule as it is structured here.

Operands: 1. value = [`laboratory.U-PRO`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `laboratory` row.

Bounds: value > 0 (exclusive); value < 30 (exclusive).

Numeric interpretation required (found by a consistency check against the stored values):

- `laboratory.U-PRO` stores 4179 of its 9667 non-NULL values as numbers written as text, and PostgreSQL does not compare a text column with a number at all (the comparison is an error), so every comparison by size needs the numeric cast (among them `U-PRO > 0` cannot be evaluated, `CAST(U-PRO AS DOUBLE PRECISION) > 0` for 1394; among them `U-PRO < 30` cannot be evaluated, `CAST(U-PRO AS DOUBLE PRECISION) < 30` for 3586); the bounds compare the numeric value, CAST(`laboratory.U-PRO` AS DOUBLE PRECISION), which reads only the numeric values in full; the other values are named separately.

Open questions (found by a consistency check of this rule against itself, its quote and the stored values):

- `laboratory.U-PRO` also stores values that are not numbers (`-` (4579), `TR` (866), `+1(30)` (18), `>=1000` (11), `>=300` (6); 5488 of 9667 non-NULL values); the bounds do not say how to treat them, and CAST(... AS DOUBLE PRECISION) rejects them: the cast fails with an error on a value that is not a number.

Documented in [`references/database-description#laboratory-u-pro`](../references/database-description.md#laboratory-u-pro): “Normal range: 0 < N < 30”
