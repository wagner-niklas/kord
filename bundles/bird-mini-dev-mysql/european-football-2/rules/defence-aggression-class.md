---
type: rule
title: defence aggression class
description: 'Contain: 1-33; Press: 34-66; Double: 66-100'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/european-football-2/
'@id': rules/defence-aggression-class
'@type': Rule
isPartOf: ./
page: rules/defence-aggression-class.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/team-attribute-snapshot
inputGrain: concepts/team-attribute-snapshot
operator: range-classification
usesColumn: [tables/team-attributes#col-defenceaggression]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CASE WHEN `defenceAggression` >= 1 AND `defenceAggression` <= 33 THEN 'Contain' WHEN `defenceAggression` >= 34 AND `defenceAggression` <= 66 THEN 'Press' WHEN `defenceAggression` >= 66 AND `defenceAggression` <= 100 THEN 'Double' END
executionCheck: 'Classes over the rows of `Team_Attributes`: Press 1269, Double 98, Contain 84; the computed class equals the stored `Team_Attributes.defenceAggressionClass` in 1451 of 1451 rows that have both'
operand:
- '@id': rules/defence-aggression-class#operand-1
  '@type': Operand
  position: 1
  role: classified value
  usesColumn: tables/team-attributes#col-defenceaggression
bound:
- '@id': rules/defence-aggression-class#bound-1
  comparison: from
  threshold: '1.0'
  label: Contain
- '@id': rules/defence-aggression-class#bound-2
  comparison: to
  threshold: '33.0'
  label: Contain
- '@id': rules/defence-aggression-class#bound-3
  comparison: from
  threshold: '34.0'
  label: Press
- '@id': rules/defence-aggression-class#bound-4
  comparison: to
  threshold: '66.0'
  label: Press
- '@id': rules/defence-aggression-class#bound-5
  comparison: from
  threshold: '66.0'
  label: Double
- '@id': rules/defence-aggression-class#bound-6
  comparison: to
  threshold: '100.0'
  label: Double
missingPrerequisite:
- '@id': rules/defence-aggression-class#open-question-1
  '@type': KnowledgeGap
  label: Open question from a consistency check
  description: The documented ranges Press (to 66) and Double (from 66) both include 66; which label that value belongs to is not established.
  scope: scopes/snapshot-v1
claim:
- '@id': rules/defence-aggression-class#documented
  '@type': Claim
  statement: 'Documented rule: Contain: 1-33; Press: 34-66; Double: 66-100'
  about: rules/defence-aggression-class
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#team-attributes-defenceaggressionclass]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: 'Contain: 1-33

    • Press: 34-66

    • Double: 66-100'
  assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage defines the class ranges as Contain: 1-33, Press: 34-66, Double: 66-100, but the record''s bounds overlap at 66 (Press to 66 and Double from 66), making the classification ambiguous.'}
---

# defence aggression class

Documented rule: Contain: 1-33; Press: 34-66; Double: 66-100

Note: Critic: The passage defines the class ranges as Contain: 1-33, Press: 34-66, Double: 66-100, but the record's bounds overlap at 66 (Press to 66 and Double from 66), making the classification ambiguous.

Operator: `range-classification`. Columns: [`Team_Attributes.defenceAggression`](../tables/team-attributes.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This MySQL SQL computes the class of one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CASE WHEN `defenceAggression` >= 1 AND `defenceAggression` <= 33 THEN 'Contain' WHEN `defenceAggression` >= 34 AND `defenceAggression` <= 66 THEN 'Press' WHEN `defenceAggression` >= 66 AND `defenceAggression` <= 100 THEN 'Double' END
```

Execution check: Classes over the rows of `Team_Attributes`: Press 1269, Double 98, Contain 84; the computed class equals the stored `Team_Attributes.defenceAggressionClass` in 1451 of 1451 rows that have both. The Critic disputes this rule (see the note above); the SQL implements the rule as it is structured here.

Operands: 1. classified value = [`Team_Attributes.defenceAggression`](../tables/team-attributes.md).

Computed per instance of [team attribute snapshot](../concepts/team-attribute-snapshot.md): one value per `Team_Attributes` row.

Bounds: Contain from 1; Contain to 33; Press from 34; Press to 66; Double from 66; Double to 100.

Open questions (found by a consistency check of this rule against itself, its quote and the stored values):

- The documented ranges Press (to 66) and Double (from 66) both include 66; which label that value belongs to is not established.

Documented in [`references/database-description#team-attributes-defenceaggressionclass`](../references/database-description.md#team-attributes-defenceaggressionclass): “Contain: 1-33
• Press: 34-66
• Double: 66-100”
