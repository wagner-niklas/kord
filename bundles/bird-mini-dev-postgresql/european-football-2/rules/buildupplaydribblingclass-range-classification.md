---
type: rule
title: buildUpPlayDribblingClass range classification
description: 'Little: 1-33; Normal: 34-66; Lots: 66-100'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': rules/buildupplaydribblingclass-range-classification
'@type': Rule
isPartOf: ./
page: rules/buildupplaydribblingclass-range-classification.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/team-attribute-snapshot
inputGrain: concepts/team-attribute-snapshot
operator: range-classification
usesColumn: [tables/team-attributes#col-buildupplaydribbling]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CASE WHEN "buildupplaydribbling" >= 1 AND "buildupplaydribbling" <= 33 THEN 'Little' WHEN "buildupplaydribbling" >= 34 AND "buildupplaydribbling" <= 66 THEN 'Normal' WHEN "buildupplaydribbling" >= 66 AND "buildupplaydribbling" <= 100 THEN 'Lots' END
executionCheck: 'Classes over the rows of `team_attributes`: no class 969, Normal 433, Little 35, Lots 21; the computed class equals the stored `team_attributes.buildupplaydribblingclass` in 489 of 489 rows that have both'
operand:
- '@id': rules/buildupplaydribblingclass-range-classification#operand-1
  '@type': Operand
  position: 1
  role: classified value
  usesColumn: tables/team-attributes#col-buildupplaydribbling
bound:
- '@id': rules/buildupplaydribblingclass-range-classification#bound-1
  comparison: from
  threshold: '1.0'
  label: Little
- '@id': rules/buildupplaydribblingclass-range-classification#bound-2
  comparison: to
  threshold: '33.0'
  label: Little
- '@id': rules/buildupplaydribblingclass-range-classification#bound-3
  comparison: from
  threshold: '34.0'
  label: Normal
- '@id': rules/buildupplaydribblingclass-range-classification#bound-4
  comparison: to
  threshold: '66.0'
  label: Normal
- '@id': rules/buildupplaydribblingclass-range-classification#bound-5
  comparison: from
  threshold: '66.0'
  label: Lots
- '@id': rules/buildupplaydribblingclass-range-classification#bound-6
  comparison: to
  threshold: '100.0'
  label: Lots
missingPrerequisite:
- '@id': rules/buildupplaydribblingclass-range-classification#open-question-1
  '@type': KnowledgeGap
  label: Open question from a consistency check
  description: The documented ranges Normal (to 66) and Lots (from 66) both include 66; which label that value belongs to is not established.
  scope: scopes/snapshot-v1
claim:
- '@id': rules/buildupplaydribblingclass-range-classification#documented
  '@type': Claim
  statement: 'Documented rule: Little: 1-33; Normal: 34-66; Lots: 66-100'
  about: rules/buildupplaydribblingclass-range-classification
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#team-attributes-buildupplaydribblingclass]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: "commonsense reasoning: \n• Little: 1-33\n• Normal: 34-66\n• Lots: 66-100"
  assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage defines the class ranges as Little: 1-33, Normal: 34-66, Lots: 66-100, but the record''s bounds overlap at 66 (Normal to 66 and Lots from 66), making the classification ambiguous.'}
---

# buildUpPlayDribblingClass range classification

Documented rule: Little: 1-33; Normal: 34-66; Lots: 66-100

Note: Critic: The passage defines the class ranges as Little: 1-33, Normal: 34-66, Lots: 66-100, but the record's bounds overlap at 66 (Normal to 66 and Lots from 66), making the classification ambiguous.

Operator: `range-classification`. Columns: [`team_attributes.buildupplaydribbling`](../tables/team-attributes.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the class of one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CASE WHEN "buildupplaydribbling" >= 1 AND "buildupplaydribbling" <= 33 THEN 'Little' WHEN "buildupplaydribbling" >= 34 AND "buildupplaydribbling" <= 66 THEN 'Normal' WHEN "buildupplaydribbling" >= 66 AND "buildupplaydribbling" <= 100 THEN 'Lots' END
```

Execution check: Classes over the rows of `team_attributes`: no class 969, Normal 433, Little 35, Lots 21; the computed class equals the stored `team_attributes.buildupplaydribblingclass` in 489 of 489 rows that have both. The Critic disputes this rule (see the note above); the SQL implements the rule as it is structured here.

Operands: 1. classified value = [`team_attributes.buildupplaydribbling`](../tables/team-attributes.md).

Computed per instance of [team attribute snapshot](../concepts/team-attribute-snapshot.md): one value per `team_attributes` row.

Bounds: Little from 1; Little to 33; Normal from 34; Normal to 66; Lots from 66; Lots to 100.

Open questions (found by a consistency check of this rule against itself, its quote and the stored values):

- The documented ranges Normal (to 66) and Lots (from 66) both include 66; which label that value belongs to is not established.

Documented in [`references/database-description#team-attributes-buildupplaydribblingclass`](../references/database-description.md#team-attributes-buildupplaydribblingclass): “commonsense reasoning: 
• Little: 1-33
• Normal: 34-66
• Lots: 66-100”
