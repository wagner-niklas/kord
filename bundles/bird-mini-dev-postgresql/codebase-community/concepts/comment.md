---
type: concept
title: comment
description: A comment is a text posted on a post by a user on a creation date, with a score.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': concepts/comment
'@type': Concept
isPartOf: ./
page: concepts/comment.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/comments]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/comment#definition
  '@type': Claim
  statement: A comment is a text posted on a post by a user on a creation date, with a score.
  about: concepts/comment
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# comment

A comment is a text posted on a post by a user on a creation date, with a score.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`comments`](../tables/comments.md); its other columns are on the table page.

## Rules computed per comment

- [positive comment](../rules/positive-comment.md) (candidate): The score more than 60 refers that the comment is a positive comment.
- [negative comment](../rules/negative-comment.md) (candidate): The score less than 60 refers that the comment is a negative comment.

## Relationships of its table

- [comments.postid → posts.id](../mappings/comments-postid-to-posts.md) (accepted)
- [comments.userid → users.id](../mappings/comments-userid-to-users.md) (accepted)
