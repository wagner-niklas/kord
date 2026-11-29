---
type: rule
title: buildUpPlayPassingClass range classification
description: 'Short: 1-33; Mixed: 34-66; Long: 66-100'
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': rules/buildupplaypassingclass-range-classification
'@type': Rule
isPartOf: ./
page: rules/buildupplaypassingclass-range-classification.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/team-attribute-snapshot
inputGrain: concepts/team-attribute-snapshot
operator: range-classification
usesColumn: [tables/team-attributes#col-buildupplaypassing]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CASE WHEN "buildupplaypassing" >= 1 AND "buildupplaypassing" <= 33 THEN 'Short' WHEN "buildupplaypassing" >= 34 AND "buildupplaypassing" <= 66 THEN 'Mixed' WHEN "buildupplaypassing" >= 66 AND "buildupplaypassing" <= 100 THEN 'Long' END
executionCheck: 'Classes over the rows of `team_attributes`: Mixed 1236, Short 128, Long 94; the computed class equals the stored `team_attributes.buildupplaypassingclass` in 1458 of 1458 rows that have both'
operand:
- '@id': rules/buildupplaypassingclass-range-classification#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/team-attributes#col-buildupplaypassing
bound:
- '@id': rules/buildupplaypassingclass-range-classification#bound-1
  comparison: from
  threshold: '1.0'
  label: Short
- '@id': rules/buildupplaypassingclass-range-classification#bound-2
  comparison: to
  threshold: '33.0'
  label: Short
- '@id': rules/buildupplaypassingclass-range-classification#bound-3
  comparison: from
  threshold: '34.0'
  label: Mixed
- '@id': rules/buildupplaypassingclass-range-classification#bound-4
  comparison: to
  threshold: '66.0'
  label: Mixed
- '@id': rules/buildupplaypassingclass-range-classification#bound-5
  comparison: from
  threshold: '66.0'
  label: Long
- '@id': rules/buildupplaypassingclass-range-classification#bound-6
  comparison: to
  threshold: '100.0'
  label: Long
missingPrerequisite:
- '@id': rules/buildupplaypassingclass-range-classification#open-question-1
  '@type': KnowledgeGap
  label: Open question from a consistency check
  description: The documented ranges Mixed (to 66) and Long (from 66) both include 66; which label that value belongs to is not established.
  scope: scopes/snapshot-v1
claim:
- '@id': rules/buildupplaypassingclass-range-classification#documented
  '@type': Claim
  statement: 'Documented rule: Short: 1-33; Mixed: 34-66; Long: 66-100'
  about: rules/buildupplaypassingclass-range-classification
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#team-attributes-buildupplaypassingclass]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: '• Short: 1-33

    • Mixed: 34-66

    • Long: 66-100'
  assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage defines the class ranges as Short: 1-33, Mixed: 34-66, Long: 66-100, but the record''s bounds overlap at 66 (Mixed to 66 and Long from 66), making the classification ambiguous.'}
---

# buildUpPlayPassingClass range classification

Documented rule: Short: 1-33; Mixed: 34-66; Long: 66-100

Note: Critic: The passage defines the class ranges as Short: 1-33, Mixed: 34-66, Long: 66-100, but the record's bounds overlap at 66 (Mixed to 66 and Long from 66), making the classification ambiguous.

Operator: `range-classification`. Columns: [`team_attributes.buildupplaypassing`](../tables/team-attributes.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the class of one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CASE WHEN "buildupplaypassing" >= 1 AND "buildupplaypassing" <= 33 THEN 'Short' WHEN "buildupplaypassing" >= 34 AND "buildupplaypassing" <= 66 THEN 'Mixed' WHEN "buildupplaypassing" >= 66 AND "buildupplaypassing" <= 100 THEN 'Long' END
```

Execution check: Classes over the rows of `team_attributes`: Mixed 1236, Short 128, Long 94; the computed class equals the stored `team_attributes.buildupplaypassingclass` in 1458 of 1458 rows that have both. The Critic disputes this rule (see the note above); the SQL implements the rule as it is structured here.

Operands: 1. value = [`team_attributes.buildupplaypassing`](../tables/team-attributes.md).

Computed per instance of [team attribute snapshot](../concepts/team-attribute-snapshot.md): one value per `team_attributes` row.

Bounds: Short from 1; Short to 33; Mixed from 34; Mixed to 66; Long from 66; Long to 100.

Open questions (found by a consistency check of this rule against itself, its quote and the stored values):

- The documented ranges Mixed (to 66) and Long (from 66) both include 66; which label that value belongs to is not established.

Documented in [`references/database-description#team-attributes-buildupplaypassingclass`](../references/database-description.md#team-attributes-buildupplaypassingclass): “• Short: 1-33
• Mixed: 34-66
• Long: 66-100”
