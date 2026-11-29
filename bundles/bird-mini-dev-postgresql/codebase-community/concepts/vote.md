---
type: concept
title: vote
description: A vote is a cast on a post by a user, with a vote type, creation date, and possibly a bounty amount.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': concepts/vote
'@type': Concept
isPartOf: ./
page: concepts/vote.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/votes]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/vote#definition
  '@type': Claim
  statement: A vote is a cast on a post by a user, with a vote type, creation date, and possibly a bounty amount.
  about: concepts/vote
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# vote

A vote is a cast on a post by a user, with a vote type, creation date, and possibly a bounty amount.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`votes`](../tables/votes.md); its other columns are on the table page.

## Relationships of its table

- [votes.postid → posts.id](../mappings/votes-postid-to-posts.md) (accepted)
- [votes.userid → users.id](../mappings/votes-userid-to-users.md) (accepted)

## Open questions about its table

- What does each integer value of `votes.votetypeid` mean? ([table page](../tables/votes.md))
- What does each integer value of `votes.bountyamount` mean, especially the value 0? ([table page](../tables/votes.md))
