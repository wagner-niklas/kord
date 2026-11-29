---
type: concept
title: post history event
description: A post history event is a record of an action on a post, such as creation or edit, associated with a revision and a user.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': concepts/post-history-event
'@type': Concept
isPartOf: ./
page: concepts/post-history-event.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/posthistory]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/post-history-event#definition
  '@type': Claim
  statement: A post history event is a record of an action on a post, such as creation or edit, associated with a revision and a user.
  about: concepts/post-history-event
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# post history event

A post history event is a record of an action on a post, such as creation or edit, associated with a revision and a user.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`posthistory`](../tables/posthistory.md); its other columns are on the table page.

## Relationships of its table

- [posthistory.postid → posts.id](../mappings/posthistory-postid-to-posts.md) (accepted)
- [posthistory.userid → users.id](../mappings/posthistory-userid-to-users.md) (accepted)
