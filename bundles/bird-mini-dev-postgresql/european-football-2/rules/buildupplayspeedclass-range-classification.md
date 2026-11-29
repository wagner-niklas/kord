---
type: rule
title: buildUpPlaySpeedClass range classification
description: 'Slow: 1-33, Balanced: 34-66, Fast: 66-100'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': rules/buildupplayspeedclass-range-classification
'@type': Rule
isPartOf: ./
page: rules/buildupplayspeedclass-range-classification.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/team-attribute-snapshot
inputGrain: concepts/team-attribute-snapshot
operator: range-classification
usesColumn: [tables/team-attributes#col-buildupplayspeed]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CASE WHEN "buildupplayspeed" >= 1 AND "buildupplayspeed" <= 33 THEN 'Slow' WHEN "buildupplayspeed" >= 34 AND "buildupplayspeed" <= 66 THEN 'Balanced' WHEN "buildupplayspeed" >= 66 AND "buildupplayspeed" <= 100 THEN 'Fast' END
executionCheck: 'Classes over the rows of `team_attributes`: Balanced 1184, Fast 172, Slow 102; the computed class equals the stored `team_attributes.buildupplayspeedclass` in 1458 of 1458 rows that have both'
operand:
- '@id': rules/buildupplayspeedclass-range-classification#operand-1
  '@type': Operand
  position: 1
  role: classified value
  usesColumn: tables/team-attributes#col-buildupplayspeed
bound:
- '@id': rules/buildupplayspeedclass-range-classification#bound-1
  comparison: from
  threshold: '1.0'
  label: Slow
- '@id': rules/buildupplayspeedclass-range-classification#bound-2
  comparison: to
  threshold: '33.0'
  label: Slow
- '@id': rules/buildupplayspeedclass-range-classification#bound-3
  comparison: from
  threshold: '34.0'
  label: Balanced
- '@id': rules/buildupplayspeedclass-range-classification#bound-4
  comparison: to
  threshold: '66.0'
  label: Balanced
- '@id': rules/buildupplayspeedclass-range-classification#bound-5
  comparison: from
  threshold: '66.0'
  label: Fast
- '@id': rules/buildupplayspeedclass-range-classification#bound-6
  comparison: to
  threshold: '100.0'
  label: Fast
missingPrerequisite:
- '@id': rules/buildupplayspeedclass-range-classification#open-question-1
  '@type': KnowledgeGap
  label: Open question from a consistency check
  description: The documented ranges Balanced (to 66) and Fast (from 66) both include 66; which label that value belongs to is not established.
  scope: scopes/snapshot-v1
claim:
- '@id': rules/buildupplayspeedclass-range-classification#documented
  '@type': Claim
  statement: 'Documented rule: Slow: 1-33, Balanced: 34-66, Fast: 66-100'
  about: rules/buildupplayspeedclass-range-classification
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#team-attributes-buildupplayspeedclass, references/database-description#team-attributes-buildupplayspeed]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: "commonsense reasoning: \n• Slow: 1-33\n• Balanced: 34-66\n• Fast: 66-100"
  assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage only states that the score is between 1-00, without defining the Slow/Balanced/Fast ranges or their labels; the record adds these classifications without evidence. Critic: The passage defines the class ranges as Slow: 1-33, Balanced: 34-66, Fast: 66-100, but the record''s bounds overlap at 66 (Balanced to 66 and Fast from 66), making the classification ambiguous.'}
---

# buildUpPlaySpeedClass range classification

Documented rule: Slow: 1-33, Balanced: 34-66, Fast: 66-100

Note: Critic: The passage only states that the score is between 1-00, without defining the Slow/Balanced/Fast ranges or their labels; the record adds these classifications without evidence. Critic: The passage defines the class ranges as Slow: 1-33, Balanced: 34-66, Fast: 66-100, but the record's bounds overlap at 66 (Balanced to 66 and Fast from 66), making the classification ambiguous.

Operator: `range-classification`. Columns: [`team_attributes.buildupplayspeed`](../tables/team-attributes.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the class of one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CASE WHEN "buildupplayspeed" >= 1 AND "buildupplayspeed" <= 33 THEN 'Slow' WHEN "buildupplayspeed" >= 34 AND "buildupplayspeed" <= 66 THEN 'Balanced' WHEN "buildupplayspeed" >= 66 AND "buildupplayspeed" <= 100 THEN 'Fast' END
```

Execution check: Classes over the rows of `team_attributes`: Balanced 1184, Fast 172, Slow 102; the computed class equals the stored `team_attributes.buildupplayspeedclass` in 1458 of 1458 rows that have both. The Critic disputes this rule (see the note above); the SQL implements the rule as it is structured here.

Operands: 1. classified value = [`team_attributes.buildupplayspeed`](../tables/team-attributes.md).

Computed per instance of [team attribute snapshot](../concepts/team-attribute-snapshot.md): one value per `team_attributes` row.

Bounds: Slow from 1; Slow to 33; Balanced from 34; Balanced to 66; Fast from 66; Fast to 100.

Open questions (found by a consistency check of this rule against itself, its quote and the stored values):

- The documented ranges Balanced (to 66) and Fast (from 66) both include 66; which label that value belongs to is not established.

Documented in [`references/database-description#team-attributes-buildupplayspeedclass`](../references/database-description.md#team-attributes-buildupplayspeedclass): “commonsense reasoning: 
• Slow: 1-33
• Balanced: 34-66
• Fast: 66-100”

Also documented in [`references/database-description#team-attributes-buildupplayspeed`](../references/database-description.md#team-attributes-buildupplayspeed): “the score which is between 1-00 to measure the team's attack speed”
