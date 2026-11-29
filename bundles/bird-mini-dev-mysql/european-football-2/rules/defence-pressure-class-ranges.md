---
type: rule
title: defence pressure class ranges
description: 'Deep: 1-33; Medium: 34-66; High: 66-100'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/european-football-2/
'@id': rules/defence-pressure-class-ranges
'@type': Rule
isPartOf: ./
page: rules/defence-pressure-class-ranges.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/team-attribute-snapshot
inputGrain: concepts/team-attribute-snapshot
operator: range-classification
usesColumn: [tables/team-attributes#col-defencepressure]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CASE WHEN `defencePressure` >= 1 AND `defencePressure` <= 33 THEN 'Deep' WHEN `defencePressure` >= 34 AND `defencePressure` <= 66 THEN 'Medium' WHEN `defencePressure` >= 66 AND `defencePressure` <= 100 THEN 'High' END
executionCheck: 'Classes over the rows of `Team_Attributes`: Medium 1238, Deep 152, High 61; the computed class equals the stored `Team_Attributes.defencePressureClass` in 1451 of 1451 rows that have both'
operand:
- '@id': rules/defence-pressure-class-ranges#operand-1
  '@type': Operand
  position: 1
  role: classified value
  usesColumn: tables/team-attributes#col-defencepressure
bound:
- '@id': rules/defence-pressure-class-ranges#bound-1
  comparison: from
  threshold: '1.0'
  label: Deep
- '@id': rules/defence-pressure-class-ranges#bound-2
  comparison: to
  threshold: '33.0'
  label: Deep
- '@id': rules/defence-pressure-class-ranges#bound-3
  comparison: from
  threshold: '34.0'
  label: Medium
- '@id': rules/defence-pressure-class-ranges#bound-4
  comparison: to
  threshold: '66.0'
  label: Medium
- '@id': rules/defence-pressure-class-ranges#bound-5
  comparison: from
  threshold: '66.0'
  label: High
- '@id': rules/defence-pressure-class-ranges#bound-6
  comparison: to
  threshold: '100.0'
  label: High
missingPrerequisite:
- '@id': rules/defence-pressure-class-ranges#open-question-1
  '@type': KnowledgeGap
  label: Open question from a consistency check
  description: The documented ranges Medium (to 66) and High (from 66) both include 66; which label that value belongs to is not established.
  scope: scopes/snapshot-v1
claim:
- '@id': rules/defence-pressure-class-ranges#documented
  '@type': Claim
  statement: 'Documented rule: Deep: 1-33; Medium: 34-66; High: 66-100'
  about: rules/defence-pressure-class-ranges
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#team-attributes-defencepressureclass]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: "commonsense reasoning: \n• Deep: 1-33\n• Medium: 34-66\n• High: 66-100"
  assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage defines the class ranges as Deep: 1-33, Medium: 34-66, High: 66-100, but the record''s bounds overlap at 66 (Medium to 66 and High from 66), making the classification ambiguous.'}
---

# defence pressure class ranges

Documented rule: Deep: 1-33; Medium: 34-66; High: 66-100

Note: Critic: The passage defines the class ranges as Deep: 1-33, Medium: 34-66, High: 66-100, but the record's bounds overlap at 66 (Medium to 66 and High from 66), making the classification ambiguous.

Operator: `range-classification`. Columns: [`Team_Attributes.defencePressure`](../tables/team-attributes.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This MySQL SQL computes the class of one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CASE WHEN `defencePressure` >= 1 AND `defencePressure` <= 33 THEN 'Deep' WHEN `defencePressure` >= 34 AND `defencePressure` <= 66 THEN 'Medium' WHEN `defencePressure` >= 66 AND `defencePressure` <= 100 THEN 'High' END
```

Execution check: Classes over the rows of `Team_Attributes`: Medium 1238, Deep 152, High 61; the computed class equals the stored `Team_Attributes.defencePressureClass` in 1451 of 1451 rows that have both. The Critic disputes this rule (see the note above); the SQL implements the rule as it is structured here.

Operands: 1. classified value = [`Team_Attributes.defencePressure`](../tables/team-attributes.md).

Computed per instance of [team attribute snapshot](../concepts/team-attribute-snapshot.md): one value per `Team_Attributes` row.

Bounds: Deep from 1; Deep to 33; Medium from 34; Medium to 66; High from 66; High to 100.

Open questions (found by a consistency check of this rule against itself, its quote and the stored values):

- The documented ranges Medium (to 66) and High (from 66) both include 66; which label that value belongs to is not established.

Documented in [`references/database-description#team-attributes-defencepressureclass`](../references/database-description.md#team-attributes-defencepressureclass): “commonsense reasoning: 
• Deep: 1-33
• Medium: 34-66
• High: 66-100”
