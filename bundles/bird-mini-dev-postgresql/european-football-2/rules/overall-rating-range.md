---
type: rule
title: overall rating range
description: The rating is between 0-100
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': rules/overall-rating-range
'@type': Rule
isPartOf: ./
page: rules/overall-rating-range.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/player-attribute-snapshot
inputGrain: concepts/player-attribute-snapshot
operator: range-classification
usesColumn: [tables/player-attributes#col-overall-rating]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: '"overall_rating" >= 0 AND "overall_rating" <= 100'
executionCheck: Holds for 183142 of 183142 non-NULL rows of `player_attributes`
operand:
- '@id': rules/overall-rating-range#operand-1
  '@type': Operand
  position: 1
  role: value
  usesColumn: tables/player-attributes#col-overall-rating
bound:
- '@id': rules/overall-rating-range#bound-1
  comparison: from
  threshold: '0.0'
  inclusive: true
- '@id': rules/overall-rating-range#bound-2
  comparison: to
  threshold: '100.0'
  inclusive: true
claim:
- '@id': rules/overall-rating-range#documented
  '@type': Claim
  statement: 'Documented rule: The rating is between 0-100'
  about: rules/overall-rating-range
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#player-attributes-overall-rating]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: The rating is between 0-100 which is calculated by FIFA.
  assessment: {'@type': Assessment, supportState: supported}
---

# overall rating range

Documented rule: The rating is between 0-100

Operator: `range-classification`. Columns: [`player_attributes.overall_rating`](../tables/player-attributes.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the condition for one row of its table, derived from the rule's structure and run on this snapshot:

```sql
"overall_rating" >= 0 AND "overall_rating" <= 100
```

Execution check: Holds for 183142 of 183142 non-NULL rows of `player_attributes`.

Operands: 1. value = [`player_attributes.overall_rating`](../tables/player-attributes.md).

Computed per instance of [player attribute snapshot](../concepts/player-attribute-snapshot.md): one value per `player_attributes` row.

Bounds: value from 0 (inclusive); value to 100 (inclusive).

Documented in [`references/database-description#player-attributes-overall-rating`](../references/database-description.md#player-attributes-overall-rating): “The rating is between 0-100 which is calculated by FIFA.”
