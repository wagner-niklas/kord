---
type: concept
title: post link
description: A post link is a typed link from one post to another post, created at a specific time.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': concepts/post-link
'@type': Concept
isPartOf: ./
page: concepts/post-link.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/postlinks]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/post-link#definition
  '@type': Claim
  statement: A post link is a typed link from one post to another post, created at a specific time.
  about: concepts/post-link
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# post link

A post link is a typed link from one post to another post, created at a specific time.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`postlinks`](../tables/postlinks.md); its other columns are on the table page.

## Relationships of its table

- [postlinks.postid → posts.id](../mappings/postlinks-postid-to-posts.md) (accepted)
- [postlinks.relatedpostid → posts.id](../mappings/postlinks-relatedpostid-to-posts.md) (accepted)

## Open questions about its table

- What does each integer value of `postlinks.linktypeid` mean? ([table page](../tables/postlinks.md))
