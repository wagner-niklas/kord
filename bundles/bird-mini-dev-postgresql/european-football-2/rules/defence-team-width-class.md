---
type: rule
title: defence team width class
description: 'Narrow: 1-33; Normal: 34-66; Wide: 66-100'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': rules/defence-team-width-class
'@type': Rule
isPartOf: ./
page: rules/defence-team-width-class.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/team-attribute-snapshot
inputGrain: concepts/team-attribute-snapshot
operator: range-classification
usesColumn: [tables/team-attributes#col-defenceteamwidth]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CASE WHEN "defenceteamwidth" >= 1 AND "defenceteamwidth" <= 33 THEN 'Narrow' WHEN "defenceteamwidth" >= 34 AND "defenceteamwidth" <= 66 THEN 'Normal' WHEN "defenceteamwidth" >= 66 AND "defenceteamwidth" <= 100 THEN 'Wide' END
executionCheck: 'Classes over the rows of `team_attributes`: Normal 1286, Wide 111, Narrow 61; the computed class equals the stored `team_attributes.defenceteamwidthclass` in 1458 of 1458 rows that have both'
operand:
- '@id': rules/defence-team-width-class#operand-1
  '@type': Operand
  position: 1
  role: classified value
  usesColumn: tables/team-attributes#col-defenceteamwidth
bound:
- '@id': rules/defence-team-width-class#bound-1
  comparison: from
  threshold: '1.0'
  label: Narrow
- '@id': rules/defence-team-width-class#bound-2
  comparison: to
  threshold: '33.0'
  label: Narrow
- '@id': rules/defence-team-width-class#bound-3
  comparison: from
  threshold: '34.0'
  label: Normal
- '@id': rules/defence-team-width-class#bound-4
  comparison: to
  threshold: '66.0'
  label: Normal
- '@id': rules/defence-team-width-class#bound-5
  comparison: from
  threshold: '66.0'
  label: Wide
- '@id': rules/defence-team-width-class#bound-6
  comparison: to
  threshold: '100.0'
  label: Wide
missingPrerequisite:
- '@id': rules/defence-team-width-class#open-question-1
  '@type': KnowledgeGap
  label: Open question from a consistency check
  description: The documented ranges Normal (to 66) and Wide (from 66) both include 66; which label that value belongs to is not established.
  scope: scopes/snapshot-v1
claim:
- '@id': rules/defence-team-width-class#documented
  '@type': Claim
  statement: 'Documented rule: Narrow: 1-33; Normal: 34-66; Wide: 66-100'
  about: rules/defence-team-width-class
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#team-attributes-defenceteamwidthclass]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: "commonsense reasoning: \n• Narrow: 1-33\n• Normal: 34-66\n• Wide: 66-100"
  assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage defines the class ranges as Narrow: 1-33, Normal: 34-66, Wide: 66-100, but the record''s bounds overlap at 66 (Normal to 66 and Wide from 66), making the classification ambiguous.'}
---

# defence team width class

Documented rule: Narrow: 1-33; Normal: 34-66; Wide: 66-100

Note: Critic: The passage defines the class ranges as Narrow: 1-33, Normal: 34-66, Wide: 66-100, but the record's bounds overlap at 66 (Normal to 66 and Wide from 66), making the classification ambiguous.

Operator: `range-classification`. Columns: [`team_attributes.defenceteamwidth`](../tables/team-attributes.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the class of one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CASE WHEN "defenceteamwidth" >= 1 AND "defenceteamwidth" <= 33 THEN 'Narrow' WHEN "defenceteamwidth" >= 34 AND "defenceteamwidth" <= 66 THEN 'Normal' WHEN "defenceteamwidth" >= 66 AND "defenceteamwidth" <= 100 THEN 'Wide' END
```

Execution check: Classes over the rows of `team_attributes`: Normal 1286, Wide 111, Narrow 61; the computed class equals the stored `team_attributes.defenceteamwidthclass` in 1458 of 1458 rows that have both. The Critic disputes this rule (see the note above); the SQL implements the rule as it is structured here.

Operands: 1. classified value = [`team_attributes.defenceteamwidth`](../tables/team-attributes.md).

Computed per instance of [team attribute snapshot](../concepts/team-attribute-snapshot.md): one value per `team_attributes` row.

Bounds: Narrow from 1; Narrow to 33; Normal from 34; Normal to 66; Wide from 66; Wide to 100.

Open questions (found by a consistency check of this rule against itself, its quote and the stored values):

- The documented ranges Normal (to 66) and Wide (from 66) both include 66; which label that value belongs to is not established.

Documented in [`references/database-description#team-attributes-defenceteamwidthclass`](../references/database-description.md#team-attributes-defenceteamwidthclass): “commonsense reasoning: 
• Narrow: 1-33
• Normal: 34-66
• Wide: 66-100”
