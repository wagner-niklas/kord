---
type: concept
title: user
description: A user account in the codebase community, identified by users.Id, referenced by badges, comments, postHistory, posts, and votes.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': concepts/user
'@type': Concept
isPartOf: ./
page: concepts/user.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/users]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/users#col-displayname
  scopeTable: tables/users
  role: label
  description: display name of the user
  label: users.displayname
- '@type': Mapping
  mapsColumn: tables/badges#col-userid
  scopeTable: tables/badges
  role: reference
  description: user who received the badge
  label: badges.userid
- '@type': Mapping
  mapsColumn: tables/comments#col-userid
  scopeTable: tables/comments
  role: reference
  description: user who posted the comment
  label: comments.userid
- '@type': Mapping
  mapsColumn: tables/posthistory#col-userid
  scopeTable: tables/posthistory
  role: reference
  description: user who performed the post history action
  label: posthistory.userid
- '@type': Mapping
  mapsColumn: tables/posts#col-owneruserid
  scopeTable: tables/posts
  role: reference
  description: user who owns the post
  label: posts.owneruserid
- '@type': Mapping
  mapsColumn: tables/posts#col-lasteditoruserid
  scopeTable: tables/posts
  role: reference
  description: user who last edited the post
  label: posts.lasteditoruserid
- '@type': Mapping
  mapsColumn: tables/votes#col-userid
  scopeTable: tables/votes
  role: reference
  description: user who cast the vote
  label: votes.userid
claim:
- '@id': concepts/user#definition
  '@type': Claim
  statement: A user account in the codebase community, identified by users.Id, referenced by badges, comments, postHistory, posts, and votes.
  about: concepts/user
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#users-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the user id
  assessment: {'@type': Assessment, supportState: supported}
---

# user

A user account in the codebase community, identified by users.Id, referenced by badges, comments, postHistory, posts, and votes.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#users-id`](../references/database-description.md#users-id): “the user id”

Instances: rows of [`users`](../tables/users.md), named by `displayname`; its other columns are on the table page.

## Columns

- [`users.displayname`](../tables/users.md) (label): display name of the user. Reached from `badges` via `userid` ([mappings/badges-userid-to-users](../mappings/badges-userid-to-users.md), accepted); `comments` via `userid` ([mappings/comments-userid-to-users](../mappings/comments-userid-to-users.md), accepted); `posthistory` via `userid` ([mappings/posthistory-userid-to-users](../mappings/posthistory-userid-to-users.md), accepted); `posts` via `lasteditoruserid` ([mappings/posts-lasteditoruserid-to-users](../mappings/posts-lasteditoruserid-to-users.md), accepted); `posts` via `owneruserid` ([mappings/posts-owneruserid-to-users](../mappings/posts-owneruserid-to-users.md), accepted); `votes` via `userid` ([mappings/votes-userid-to-users](../mappings/votes-userid-to-users.md), accepted).
- [`badges.userid`](../tables/badges.md) (reference): user who received the badge. Refers to `users` through [mappings/badges-userid-to-users](../mappings/badges-userid-to-users.md) (accepted).
- [`comments.userid`](../tables/comments.md) (reference): user who posted the comment. Refers to `users` through [mappings/comments-userid-to-users](../mappings/comments-userid-to-users.md) (accepted).
- [`posthistory.userid`](../tables/posthistory.md) (reference): user who performed the post history action. Refers to `users` through [mappings/posthistory-userid-to-users](../mappings/posthistory-userid-to-users.md) (accepted).
- [`posts.owneruserid`](../tables/posts.md) (reference): user who owns the post. Refers to `users` through [mappings/posts-owneruserid-to-users](../mappings/posts-owneruserid-to-users.md) (accepted).
- [`posts.lasteditoruserid`](../tables/posts.md) (reference): user who last edited the post. Refers to `users` through [mappings/posts-lasteditoruserid-to-users](../mappings/posts-lasteditoruserid-to-users.md) (accepted).
- [`votes.userid`](../tables/votes.md) (reference): user who cast the vote. Refers to `users` through [mappings/votes-userid-to-users](../mappings/votes-userid-to-users.md) (accepted).

## Rules computed per user

- [age range classification](../rules/age-range-classification.md) (candidate): teenager: 13-18; adult: 19-65; elder: > 65

## Relationships of its table

- [badges.userid → users.id](../mappings/badges-userid-to-users.md) (accepted)
- [comments.userid → users.id](../mappings/comments-userid-to-users.md) (accepted)
- [posthistory.userid → users.id](../mappings/posthistory-userid-to-users.md) (accepted)
- [posts.lasteditoruserid → users.id](../mappings/posts-lasteditoruserid-to-users.md) (accepted)
- [posts.owneruserid → users.id](../mappings/posts-owneruserid-to-users.md) (accepted)
- [votes.userid → users.id](../mappings/votes-userid-to-users.md) (accepted)

## Open questions about its table

- Which of `users.creationdate` and `users.lastaccessdate` is the relevant date for a typical query about a user's activity? ([table page](../tables/users.md))
