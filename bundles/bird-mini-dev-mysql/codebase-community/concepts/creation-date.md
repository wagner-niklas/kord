---
type: concept
title: creation date
description: The date and time when a record was created, recorded for comments, post history, users, and votes.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/codebase-community/
'@id': concepts/creation-date
'@type': Concept
isPartOf: ./
page: concepts/creation-date.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/comments#col-creationdate
  scopeTable: tables/comments
  role: time
  description: creation date of the comment
  label: comments.CreationDate
- '@type': Mapping
  mapsColumn: tables/posthistory#col-creationdate
  scopeTable: tables/posthistory
  role: time
  description: creation date of the post history event
  label: postHistory.CreationDate
- '@type': Mapping
  mapsColumn: tables/users#col-creationdate
  scopeTable: tables/users
  role: time
  description: creation date of the user account
  label: users.CreationDate
- '@type': Mapping
  mapsColumn: tables/votes#col-creationdate
  scopeTable: tables/votes
  role: time
  description: creation date of the vote
  label: votes.CreationDate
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

- [`comments.CreationDate`](../tables/comments.md) (time): creation date of the comment.
- [`postHistory.CreationDate`](../tables/posthistory.md) (time): creation date of the post history event.
- [`users.CreationDate`](../tables/users.md) (time): creation date of the user account. Reached from `badges` via `UserId` ([mappings/badges-userid-to-users](../mappings/badges-userid-to-users.md), accepted); `comments` via `UserId` ([mappings/comments-userid-to-users](../mappings/comments-userid-to-users.md), accepted); `postHistory` via `UserId` ([mappings/posthistory-userid-to-users](../mappings/posthistory-userid-to-users.md), accepted); `posts` via `LastEditorUserId` ([mappings/posts-lasteditoruserid-to-users](../mappings/posts-lasteditoruserid-to-users.md), accepted); `posts` via `OwnerUserId` ([mappings/posts-owneruserid-to-users](../mappings/posts-owneruserid-to-users.md), accepted); `votes` via `UserId` ([mappings/votes-userid-to-users](../mappings/votes-userid-to-users.md), accepted).
- [`votes.CreationDate`](../tables/votes.md) (time): creation date of the vote.

The label, measurement and time columns of different tables are not interchangeable: each gives the value of its own table, reached through its own relationship path. The shared concept is no join condition.
