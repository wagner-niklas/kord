---
type: concept
title: score
description: A numeric rating score recorded for comments and posts.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': concepts/score
'@type': Concept
isPartOf: ./
page: concepts/score.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/comments#col-score
  scopeTable: tables/comments
  role: measurement
  description: rating score of the comment
  label: comments.score
- '@type': Mapping
  mapsColumn: tables/posts#col-score
  scopeTable: tables/posts
  role: measurement
  description: score of the post
  label: posts.score
claim:
- '@id': concepts/score#definition
  '@type': Claim
  statement: A numeric rating score recorded for comments and posts.
  about: concepts/score
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# score

A numeric rating score recorded for comments and posts.

Status: candidate, hypothesized, model-proposal.

## Columns

- [`comments.score`](../tables/comments.md) (measurement): rating score of the comment.
- [`posts.score`](../tables/posts.md) (measurement): score of the post. Reached from `comments` via `postid` ([mappings/comments-postid-to-posts](../mappings/comments-postid-to-posts.md), accepted); `posthistory` via `postid` ([mappings/posthistory-postid-to-posts](../mappings/posthistory-postid-to-posts.md), accepted); `postlinks` via `postid` ([mappings/postlinks-postid-to-posts](../mappings/postlinks-postid-to-posts.md), accepted); `postlinks` via `relatedpostid` ([mappings/postlinks-relatedpostid-to-posts](../mappings/postlinks-relatedpostid-to-posts.md), accepted); `tags` via `excerptpostid` ([mappings/tags-excerptpostid-to-posts](../mappings/tags-excerptpostid-to-posts.md), accepted); `tags` via `wikipostid` ([mappings/tags-wikipostid-to-posts](../mappings/tags-wikipostid-to-posts.md), candidate); `votes` via `postid` ([mappings/votes-postid-to-posts](../mappings/votes-postid-to-posts.md), accepted).

The label, measurement and time columns of different tables are not interchangeable: each gives the value of its own table, reached through its own relationship path. The shared concept is no join condition.
