---
type: rule
title: positive comment
description: The score more than 60 refers that the comment is a positive comment.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': rules/positive-comment
'@type': Rule
isPartOf: ./
page: rules/positive-comment.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/comment
inputGrain: concepts/comment
operator: comparison
usesColumn: [tables/comments#col-score]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CASE WHEN "score" > 60 THEN 'positive comment' END
executionCheck: 'Classes over the rows of `comments`: no class 174284, positive comment 1'
operand:
- '@id': rules/positive-comment#operand-1
  '@type': Operand
  position: 1
  role: score
  usesColumn: tables/comments#col-score
bound:
- '@id': rules/positive-comment#bound-1
  comparison: '>'
  threshold: '60.0'
  inclusive: false
  label: positive comment
claim:
- '@id': rules/positive-comment#documented
  '@type': Claim
  statement: 'Documented rule: The score more than 60 refers that the comment is a positive comment.'
  about: rules/positive-comment
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#comments-score]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: The score more than 60 refers that the comment is a positive comment.
  assessment: {'@type': Assessment, supportState: supported}
---

# positive comment

Documented rule: The score more than 60 refers that the comment is a positive comment.

Operator: `comparison`. Columns: [`comments.score`](../tables/comments.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the class of one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CASE WHEN "score" > 60 THEN 'positive comment' END
```

Execution check: Classes over the rows of `comments`: no class 174284, positive comment 1.

Operands: 1. score = [`comments.score`](../tables/comments.md).

Computed per instance of [comment](../concepts/comment.md): one value per `comments` row.

Bounds: positive comment > 60 (exclusive).

Documented in [`references/database-description#comments-score`](../references/database-description.md#comments-score): “The score more than 60 refers that the comment is a positive comment.”
