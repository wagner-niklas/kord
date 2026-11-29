---
type: rule
title: chance creation passing class ranges
description: 'Safe: 1-33; Normal: 34-66; Risky: 66-100'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': rules/chance-creation-passing-class-ranges
'@type': Rule
isPartOf: ./
page: rules/chance-creation-passing-class-ranges.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/team-attribute-snapshot
inputGrain: concepts/team-attribute-snapshot
operator: range-classification
usesColumn: [tables/team-attributes#col-chancecreationpassing]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CASE WHEN "chancecreationpassing" >= 1 AND "chancecreationpassing" <= 33 THEN 'Safe' WHEN "chancecreationpassing" >= 34 AND "chancecreationpassing" <= 66 THEN 'Normal' WHEN "chancecreationpassing" >= 66 AND "chancecreationpassing" <= 100 THEN 'Risky' END
executionCheck: 'Classes over the rows of `team_attributes`: Normal 1231, Risky 171, Safe 56; the computed class equals the stored `team_attributes.chancecreationpassingclass` in 1458 of 1458 rows that have both'
operand:
- '@id': rules/chance-creation-passing-class-ranges#operand-1
  '@type': Operand
  position: 1
  role: classified value
  usesColumn: tables/team-attributes#col-chancecreationpassing
bound:
- '@id': rules/chance-creation-passing-class-ranges#bound-1
  comparison: from
  threshold: '1.0'
  label: Safe
- '@id': rules/chance-creation-passing-class-ranges#bound-2
  comparison: to
  threshold: '33.0'
  label: Safe
- '@id': rules/chance-creation-passing-class-ranges#bound-3
  comparison: from
  threshold: '34.0'
  label: Normal
- '@id': rules/chance-creation-passing-class-ranges#bound-4
  comparison: to
  threshold: '66.0'
  label: Normal
- '@id': rules/chance-creation-passing-class-ranges#bound-5
  comparison: from
  threshold: '66.0'
  label: Risky
- '@id': rules/chance-creation-passing-class-ranges#bound-6
  comparison: to
  threshold: '100.0'
  label: Risky
missingPrerequisite:
- '@id': rules/chance-creation-passing-class-ranges#open-question-1
  '@type': KnowledgeGap
  label: Open question from a consistency check
  description: The documented ranges Normal (to 66) and Risky (from 66) both include 66; which label that value belongs to is not established.
  scope: scopes/snapshot-v1
claim:
- '@id': rules/chance-creation-passing-class-ranges#documented
  '@type': Claim
  statement: 'Documented rule: Safe: 1-33; Normal: 34-66; Risky: 66-100'
  about: rules/chance-creation-passing-class-ranges
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#team-attributes-chancecreationpassingclass]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Safe: 1-33 • Normal: 34-66 • Risky: 66-100'
  assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage defines the class ranges as Safe: 1-33, Normal: 34-66, Risky: 66-100, but the record''s bounds overlap at 66 (Normal to 66 and Risky from 66), making the classification ambiguous.'}
---

# chance creation passing class ranges

Documented rule: Safe: 1-33; Normal: 34-66; Risky: 66-100

Note: Critic: The passage defines the class ranges as Safe: 1-33, Normal: 34-66, Risky: 66-100, but the record's bounds overlap at 66 (Normal to 66 and Risky from 66), making the classification ambiguous.

Operator: `range-classification`. Columns: [`team_attributes.chancecreationpassing`](../tables/team-attributes.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the class of one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CASE WHEN "chancecreationpassing" >= 1 AND "chancecreationpassing" <= 33 THEN 'Safe' WHEN "chancecreationpassing" >= 34 AND "chancecreationpassing" <= 66 THEN 'Normal' WHEN "chancecreationpassing" >= 66 AND "chancecreationpassing" <= 100 THEN 'Risky' END
```

Execution check: Classes over the rows of `team_attributes`: Normal 1231, Risky 171, Safe 56; the computed class equals the stored `team_attributes.chancecreationpassingclass` in 1458 of 1458 rows that have both. The Critic disputes this rule (see the note above); the SQL implements the rule as it is structured here.

Operands: 1. classified value = [`team_attributes.chancecreationpassing`](../tables/team-attributes.md).

Computed per instance of [team attribute snapshot](../concepts/team-attribute-snapshot.md): one value per `team_attributes` row.

Bounds: Safe from 1; Safe to 33; Normal from 34; Normal to 66; Risky from 66; Risky to 100.

Open questions (found by a consistency check of this rule against itself, its quote and the stored values):

- The documented ranges Normal (to 66) and Risky (from 66) both include 66; which label that value belongs to is not established.

Documented in [`references/database-description#team-attributes-chancecreationpassingclass`](../references/database-description.md#team-attributes-chancecreationpassingclass): “Safe: 1-33 • Normal: 34-66 • Risky: 66-100”
