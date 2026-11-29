---
type: concept
title: vote
description: A vote is a vote cast on a post on a date.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/codebase-community/
'@id': concepts/vote
'@type': Concept
isPartOf: ./
page: concepts/vote.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/votes]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/vote#definition
  '@type': Claim
  statement: A vote is a vote cast on a post on a date.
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

A vote is a vote cast on a post on a date.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`votes`](../tables/votes.md); its other columns are on the table page.

## Relationships of its table

- [votes.PostId → posts.Id](../mappings/votes-postid-to-posts.md) (accepted)
- [votes.UserId → users.Id](../mappings/votes-userid-to-users.md) (accepted)

## Open questions about its table

- What does each integer value of `votes.VoteTypeId` mean? ([table page](../tables/votes.md))
- What does each integer value of `votes.BountyAmount` mean, and what does a value of 0 indicate? ([table page](../tables/votes.md))
