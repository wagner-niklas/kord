---
type: rule
title: chance creation crossing class
description: 'Little: 1-33; Normal: 34-66; Lots: 66-100'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': rules/chance-creation-crossing-class
'@type': Rule
isPartOf: ./
page: rules/chance-creation-crossing-class.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/team-attribute-snapshot
inputGrain: concepts/team-attribute-snapshot
operator: range-classification
usesColumn: [tables/team-attributes#col-chancecreationcrossing]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CASE WHEN "chancecreationcrossing" >= 1 AND "chancecreationcrossing" <= 33 THEN 'Little' WHEN "chancecreationcrossing" >= 34 AND "chancecreationcrossing" <= 66 THEN 'Normal' WHEN "chancecreationcrossing" >= 66 AND "chancecreationcrossing" <= 100 THEN 'Lots' END
executionCheck: 'Classes over the rows of `team_attributes`: Normal 1195, Lots 211, Little 52; the computed class equals the stored `team_attributes.chancecreationcrossingclass` in 1458 of 1458 rows that have both'
operand:
- '@id': rules/chance-creation-crossing-class#operand-1
  '@type': Operand
  position: 1
  role: classified value
  usesColumn: tables/team-attributes#col-chancecreationcrossing
bound:
- '@id': rules/chance-creation-crossing-class#bound-1
  comparison: from
  threshold: '1.0'
  inclusive: true
  label: Little
- '@id': rules/chance-creation-crossing-class#bound-2
  comparison: to
  threshold: '33.0'
  inclusive: true
  label: Little
- '@id': rules/chance-creation-crossing-class#bound-3
  comparison: from
  threshold: '34.0'
  inclusive: true
  label: Normal
- '@id': rules/chance-creation-crossing-class#bound-4
  comparison: to
  threshold: '66.0'
  inclusive: true
  label: Normal
- '@id': rules/chance-creation-crossing-class#bound-5
  comparison: from
  threshold: '66.0'
  inclusive: true
  label: Lots
- '@id': rules/chance-creation-crossing-class#bound-6
  comparison: to
  threshold: '100.0'
  inclusive: true
  label: Lots
missingPrerequisite:
- '@id': rules/chance-creation-crossing-class#open-question-1
  '@type': KnowledgeGap
  label: Open question from a consistency check
  description: The documented ranges Normal (to 66) and Lots (from 66) both include 66; which label that value belongs to is not established.
  scope: scopes/snapshot-v1
claim:
- '@id': rules/chance-creation-crossing-class#documented
  '@type': Claim
  statement: 'Documented rule: Little: 1-33; Normal: 34-66; Lots: 66-100'
  about: rules/chance-creation-crossing-class
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#team-attributes-chancecreationcrossingclass]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: "commonsense reasoning: \n• Little: 1-33\n• Normal: 34-66\n• Lots: 66-100"
  assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage defines the class ranges as Little: 1-33, Normal: 34-66, Lots: 66-100, but the record''s bounds overlap at 66 (Normal to 66 and Lots from 66), making the classification ambiguous.'}
---

# chance creation crossing class

Documented rule: Little: 1-33; Normal: 34-66; Lots: 66-100

Note: Critic: The passage defines the class ranges as Little: 1-33, Normal: 34-66, Lots: 66-100, but the record's bounds overlap at 66 (Normal to 66 and Lots from 66), making the classification ambiguous.

Operator: `range-classification`. Columns: [`team_attributes.chancecreationcrossing`](../tables/team-attributes.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the class of one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CASE WHEN "chancecreationcrossing" >= 1 AND "chancecreationcrossing" <= 33 THEN 'Little' WHEN "chancecreationcrossing" >= 34 AND "chancecreationcrossing" <= 66 THEN 'Normal' WHEN "chancecreationcrossing" >= 66 AND "chancecreationcrossing" <= 100 THEN 'Lots' END
```

Execution check: Classes over the rows of `team_attributes`: Normal 1195, Lots 211, Little 52; the computed class equals the stored `team_attributes.chancecreationcrossingclass` in 1458 of 1458 rows that have both. The Critic disputes this rule (see the note above); the SQL implements the rule as it is structured here.

Operands: 1. classified value = [`team_attributes.chancecreationcrossing`](../tables/team-attributes.md).

Computed per instance of [team attribute snapshot](../concepts/team-attribute-snapshot.md): one value per `team_attributes` row.

Bounds: Little from 1 (inclusive); Little to 33 (inclusive); Normal from 34 (inclusive); Normal to 66 (inclusive); Lots from 66 (inclusive); Lots to 100 (inclusive).

Open questions (found by a consistency check of this rule against itself, its quote and the stored values):

- The documented ranges Normal (to 66) and Lots (from 66) both include 66; which label that value belongs to is not established.

Documented in [`references/database-description#team-attributes-chancecreationcrossingclass`](../references/database-description.md#team-attributes-chancecreationcrossingclass): “commonsense reasoning: 
• Little: 1-33
• Normal: 34-66
• Lots: 66-100”
