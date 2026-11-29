---
type: rule
title: crossing score range
description: The crossing score is between 0-100
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': rules/crossing-score-range
'@type': Rule
isPartOf: ./
page: rules/crossing-score-range.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/player-attribute-snapshot
inputGrain: concepts/player-attribute-snapshot
operator: range-classification
usesColumn: [tables/player-attributes#col-crossing]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"crossing" >= 0 AND "crossing" <= 100'
executionCheck: Holds for 183142 of 183142 non-NULL rows of `player_attributes`
operand:
- '@id': rules/crossing-score-range#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/player-attributes#col-crossing
bound:
- '@id': rules/crossing-score-range#bound-1
  comparison: from
  threshold: '0.0'
  inclusive: true
- '@id': rules/crossing-score-range#bound-2
  comparison: to
  threshold: '100.0'
  inclusive: true
claim:
- '@id': rules/crossing-score-range#documented
  '@type': Claim
  statement: 'Documented rule: The crossing score is between 0-100'
  about: rules/crossing-score-range
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#player-attributes-crossing]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: The crossing score is between 0-100
  assessment: {'@type': Assessment, supportState: supported}
---

# crossing score range

Documented rule: The crossing score is between 0-100

Operator: `range-classification`. Columns: [`player_attributes.crossing`](../tables/player-attributes.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"crossing" >= 0 AND "crossing" <= 100
```

Execution check: Holds for 183142 of 183142 non-NULL rows of `player_attributes`.

Operands: 1. value = [`player_attributes.crossing`](../tables/player-attributes.md).

Computed per instance of [player attribute snapshot](../concepts/player-attribute-snapshot.md): one value per `player_attributes` row.

Bounds: value from 0 (inclusive); value to 100 (inclusive).

Documented in [`references/database-description#player-attributes-crossing`](../references/database-description.md#player-attributes-crossing): “The crossing score is between 0-100”
