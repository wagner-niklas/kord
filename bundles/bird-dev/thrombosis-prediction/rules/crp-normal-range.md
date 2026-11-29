---
type: rule
title: CRP normal range
description: N < 1.0
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/thrombosis-prediction/
'@id': rules/crp-normal-range
'@type': Rule
isPartOf: ./
page: rules/crp-normal-range.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/laboratory-test-result-set
inputGrain: concepts/laboratory-test-result-set
operator: comparison
usesColumn: [tables/laboratory#col-crp]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CASE WHEN (TRIM("CRP") NOT GLOB '*[^0-9.+-]*' AND TRIM("CRP") GLOB '*[0-9]*' AND SUBSTR(TRIM("CRP"), 2) NOT GLOB '*[+-]*' AND TRIM("CRP") NOT GLOB '*.*.*') THEN CAST("CRP" AS REAL) END < 1.0
executionCheck: Holds for 1305 of 11455 non-NULL rows of `Laboratory` (2909 of them read as numbers)
operand:
- '@id': rules/crp-normal-range#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/laboratory#col-crp
bound:
- '@id': rules/crp-normal-range#bound-1
  comparison: <
  threshold: '1.0'
  inclusive: false
missingPrerequisite:
- '@id': rules/crp-normal-range#open-question-1
  '@type': KnowledgeGap
  label: Open question from a consistency check
  description: '`Laboratory.CRP` also stores values that are not numbers (`-` (2991), `<0.3` (2355), `<0.2` (1224), `+` (693), `2+` (476); 8546 of 11455 non-NULL values); the bounds do not say how to treat them, and CAST(... AS REAL) does not reject them (SQLite reads a value without a leading number as 0).'
  scope: scopes/snapshot-v1
- '@id': rules/crp-normal-range#open-question-2
  '@type': KnowledgeGap
  label: Open question from a consistency check
  description: The quoted source also names the stored values `-`, which the structured rule does not represent.
  scope: scopes/snapshot-v1
- '@id': rules/crp-normal-range#numeric-interpretation-1
  '@type': KnowledgeGap
  label: Numeric interpretation required
  description: '`Laboratory.CRP` stores 2909 of its 11455 non-NULL values as numbers written as text, and SQLite does not compare those by size against a number (among them `CRP < 1.0` holds for 1382, `CAST(CRP AS REAL) < 1.0` for 1305, the stored `1` being one that differs); the bounds compare the numeric value, CAST(`Laboratory.CRP` AS REAL), which reads only the numeric values in full; the other values are named separately.'
  scope: scopes/snapshot-v1
claim:
- '@id': rules/crp-normal-range#documented
  '@type': Claim
  statement: 'Documented rule: N < 1.0'
  about: rules/crp-normal-range
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#laboratory-crp]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Normal range: N= -, +-, or N < 1.0'
  assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The rule records only ''N < 1.0'' but the passage also includes the text values ''-'', ''+-'' as normal, so the rule is incomplete and misrepresents the documented normal range.'}
---

# CRP normal range

Documented rule: N < 1.0

Note: Critic: The rule records only 'N < 1.0' but the passage also includes the text values '-', '+-' as normal, so the rule is incomplete and misrepresents the documented normal range.

Operator: `comparison`. Columns: [`Laboratory.CRP`](../tables/laboratory.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This SQLite SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CASE WHEN (TRIM("CRP") NOT GLOB '*[^0-9.+-]*' AND TRIM("CRP") GLOB '*[0-9]*' AND SUBSTR(TRIM("CRP"), 2) NOT GLOB '*[+-]*' AND TRIM("CRP") NOT GLOB '*.*.*') THEN CAST("CRP" AS REAL) END < 1.0
```

Execution check: Holds for 1305 of 11455 non-NULL rows of `Laboratory` (2909 of them read as numbers). The Critic disputes this rule (see the note above); the SQL implements the rule as it is structured here.

Operands: 1. value = [`Laboratory.CRP`](../tables/laboratory.md).

Computed per instance of [laboratory test result set](../concepts/laboratory-test-result-set.md): one value per `Laboratory` row.

Bounds: value < 1.0 (exclusive).

Numeric interpretation required (found by a consistency check against the stored values):

- `Laboratory.CRP` stores 2909 of its 11455 non-NULL values as numbers written as text, and SQLite does not compare those by size against a number (among them `CRP < 1.0` holds for 1382, `CAST(CRP AS REAL) < 1.0` for 1305, the stored `1` being one that differs); the bounds compare the numeric value, CAST(`Laboratory.CRP` AS REAL), which reads only the numeric values in full; the other values are named separately.

Open questions (found by a consistency check of this rule against itself, its quote and the stored values):

- `Laboratory.CRP` also stores values that are not numbers (`-` (2991), `<0.3` (2355), `<0.2` (1224), `+` (693), `2+` (476); 8546 of 11455 non-NULL values); the bounds do not say how to treat them, and CAST(... AS REAL) does not reject them (SQLite reads a value without a leading number as 0).
- The quoted source also names the stored values `-`, which the structured rule does not represent.

Documented in [`references/database-description#laboratory-crp`](../references/database-description.md#laboratory-crp): “Normal range: N= -, +-, or N < 1.0”
