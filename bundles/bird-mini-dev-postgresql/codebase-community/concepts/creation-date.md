---
type: concept
title: creation date
description: The date and time when a record was created, recorded for comments, post history, users, and votes.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': concepts/creation-date
'@type': Concept
isPartOf: ./
page: concepts/creation-date.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/comments#col-creationdate
  scopeTable: tables/comments
  role: time
  description: creation date of the comment
  label: comments.creationdate
- '@type': Mapping
  mapsColumn: tables/posthistory#col-creationdate
  scopeTable: tables/posthistory
  role: time
  description: creation date of the post history event
  label: posthistory.creationdate
- '@type': Mapping
  mapsColumn: tables/users#col-creationdate
  scopeTable: tables/users
  role: time
  description: creation date of the user account
  label: users.creationdate
- '@type': Mapping
  mapsColumn: tables/votes#col-creationdate
  scopeTable: tables/votes
  role: time
  description: creation date of the vote
  label: votes.creationdate
claim:
- '@id': concepts/creation-date#definition
  '@type': Claim
  statement: The date and time when a record was created, recorded for comments, post history, users, and votes.
  about: concepts/creation-date
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# creation date

The date and time when a record was created, recorded for comments, post history, users, and votes.

Status: candidate, hypothesized, model-proposal.

## Columns

- [`comments.creationdate`](../tables/comments.md) (time): creation date of the comment.
- [`posthistory.creationdate`](../tables/posthistory.md) (time): creation date of the post history event.
- [`users.creationdate`](../tables/users.md) (time): creation date of the user account. Reached from `badges` via `userid` ([mappings/badges-userid-to-users](../mappings/badges-userid-to-users.md), accepted); `comments` via `userid` ([mappings/comments-userid-to-users](../mappings/comments-userid-to-users.md), accepted); `posthistory` via `userid` ([mappings/posthistory-userid-to-users](../mappings/posthistory-userid-to-users.md), accepted); `posts` via `lasteditoruserid` ([mappings/posts-lasteditoruserid-to-users](../mappings/posts-lasteditoruserid-to-users.md), accepted); `posts` via `owneruserid` ([mappings/posts-owneruserid-to-users](../mappings/posts-owneruserid-to-users.md), accepted); `votes` via `userid` ([mappings/votes-userid-to-users](../mappings/votes-userid-to-users.md), accepted).
- [`votes.creationdate`](../tables/votes.md) (time): creation date of the vote.

The label, measurement and time columns of different tables are not interchangeable: each gives the value of its own table, reached through its own relationship path. The shared concept is no join condition.
