---
type: rule
title: chance creation crossing class ranges
description: 'Little: 1-33, Normal: 34-66, Lots: 66-100'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/european-football-2/
'@id': rules/chance-creation-crossing-class-ranges
'@type': Rule
isPartOf: ./
page: rules/chance-creation-crossing-class-ranges.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/team-attribute-snapshot
inputGrain: concepts/team-attribute-snapshot
operator: range-classification
usesColumn: [tables/team-attributes#col-chancecreationcrossing]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CASE WHEN "chanceCreationCrossing" >= 1 AND "chanceCreationCrossing" <= 33 THEN 'Little' WHEN "chanceCreationCrossing" >= 34 AND "chanceCreationCrossing" <= 66 THEN 'Normal' WHEN "chanceCreationCrossing" >= 66 AND "chanceCreationCrossing" <= 100 THEN 'Lots' END
executionCheck: 'Classes over the rows of `Team_Attributes`: Normal 1195, Lots 211, Little 52; the computed class equals the stored `Team_Attributes.chanceCreationCrossingClass` in 1458 of 1458 rows that have both'
operand:
- '@id': rules/chance-creation-crossing-class-ranges#operand-1
  '@type': Operand
  position: 1
  role: classified value
  usesColumn: tables/team-attributes#col-chancecreationcrossing
bound:
- '@id': rules/chance-creation-crossing-class-ranges#bound-1
  comparison: from
  threshold: '1.0'
  label: Little
- '@id': rules/chance-creation-crossing-class-ranges#bound-2
  comparison: to
  threshold: '33.0'
  label: Little
- '@id': rules/chance-creation-crossing-class-ranges#bound-3
  comparison: from
  threshold: '34.0'
  label: Normal
- '@id': rules/chance-creation-crossing-class-ranges#bound-4
  comparison: to
  threshold: '66.0'
  label: Normal
- '@id': rules/chance-creation-crossing-class-ranges#bound-5
  comparison: from
  threshold: '66.0'
  label: Lots
- '@id': rules/chance-creation-crossing-class-ranges#bound-6
  comparison: to
  threshold: '100.0'
  label: Lots
missingPrerequisite:
- '@id': rules/chance-creation-crossing-class-ranges#open-question-1
  '@type': KnowledgeGap
  label: Open question from a consistency check
  description: The documented ranges Normal (to 66) and Lots (from 66) both include 66; which label that value belongs to is not established.
  scope: scopes/snapshot-v1
claim:
- '@id': rules/chance-creation-crossing-class-ranges#documented
  '@type': Claim
  statement: 'Documented rule: Little: 1-33, Normal: 34-66, Lots: 66-100'
  about: rules/chance-creation-crossing-class-ranges
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#team-attributes-chancecreationcrossingclass]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: "commonsense reasoning: \n• Little: 1-33\n• Normal: 34-66\n• Lots: 66-100"
  assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The ''Lots'' range is given as 66-100, overlapping with the ''Normal'' range 34-66 at the value 66, so the classification is not well-defined.'}
---

# chance creation crossing class ranges

Documented rule: Little: 1-33, Normal: 34-66, Lots: 66-100

Note: Critic: The 'Lots' range is given as 66-100, overlapping with the 'Normal' range 34-66 at the value 66, so the classification is not well-defined.

Operator: `range-classification`. Columns: [`Team_Attributes.chanceCreationCrossing`](../tables/team-attributes.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This SQLite SQL computes the class of one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CASE WHEN "chanceCreationCrossing" >= 1 AND "chanceCreationCrossing" <= 33 THEN 'Little' WHEN "chanceCreationCrossing" >= 34 AND "chanceCreationCrossing" <= 66 THEN 'Normal' WHEN "chanceCreationCrossing" >= 66 AND "chanceCreationCrossing" <= 100 THEN 'Lots' END
```

Execution check: Classes over the rows of `Team_Attributes`: Normal 1195, Lots 211, Little 52; the computed class equals the stored `Team_Attributes.chanceCreationCrossingClass` in 1458 of 1458 rows that have both. The Critic disputes this rule (see the note above); the SQL implements the rule as it is structured here.

Operands: 1. classified value = [`Team_Attributes.chanceCreationCrossing`](../tables/team-attributes.md).

Computed per instance of [team attribute snapshot](../concepts/team-attribute-snapshot.md): one value per `Team_Attributes` row.

Bounds: Little from 1; Little to 33; Normal from 34; Normal to 66; Lots from 66; Lots to 100.

Open questions (found by a consistency check of this rule against itself, its quote and the stored values):

- The documented ranges Normal (to 66) and Lots (from 66) both include 66; which label that value belongs to is not established.

Documented in [`references/database-description#team-attributes-chancecreationcrossingclass`](../references/database-description.md#team-attributes-chancecreationcrossingclass): “commonsense reasoning: 
• Little: 1-33
• Normal: 34-66
• Lots: 66-100”
