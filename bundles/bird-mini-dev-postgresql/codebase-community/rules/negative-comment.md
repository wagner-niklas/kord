---
type: rule
title: negative comment
description: The score less than 60 refers that the comment is a negative comment.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': rules/negative-comment
'@type': Rule
isPartOf: ./
page: rules/negative-comment.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
outputGrain: concepts/comment
inputGrain: concepts/comment
operator: comparison
usesColumn: [tables/comments#col-score]
executionState: executable
lifecycle: candidate
scope: scopes/snapshot-v1
sqlExpression: CASE WHEN "score" < 60 THEN 'negative comment' END
executionCheck: 'Classes over the rows of `comments`: negative comment 174284, no class 1'
operand:
- '@id': rules/negative-comment#operand-1
  '@type': Operand
  position: 1
  role: score
  usesColumn: tables/comments#col-score
bound:
- '@id': rules/negative-comment#bound-1
  comparison: <
  threshold: '60.0'
  inclusive: false
  label: negative comment
claim:
- '@id': rules/negative-comment#documented
  '@type': Claim
  statement: 'Documented rule: The score less than 60 refers that the comment is a negative comment.'
  about: rules/negative-comment
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#comments-score]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: The score less than 60 refers that the comment is a negative comment.
  assessment: {'@type': Assessment, supportState: supported}
---

# negative comment

Documented rule: The score less than 60 refers that the comment is a negative comment.

Operator: `comparison`. Columns: [`comments.score`](../tables/comments.md).

Status: candidate, documented, model-extraction, data check not-possible.

Execution: executable. This PostgreSQL SQL computes the class of one row of its table, derived from the rule's structure and run on this snapshot:

```sql
CASE WHEN "score" < 60 THEN 'negative comment' END
```

Execution check: Classes over the rows of `comments`: negative comment 174284, no class 1.

Operands: 1. score = [`comments.score`](../tables/comments.md).

Computed per instance of [comment](../concepts/comment.md): one value per `comments` row.

Bounds: negative comment < 60 (exclusive).

Documented in [`references/database-description#comments-score`](../references/database-description.md#comments-score): “The score less than 60 refers that the comment is a negative comment.”
