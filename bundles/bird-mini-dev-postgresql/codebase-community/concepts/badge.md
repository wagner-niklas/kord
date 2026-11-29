---
type: concept
title: badge
description: A badge is an award given to a user on a date, identified by a unique Id.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': concepts/badge
'@type': Concept
isPartOf: ./
page: concepts/badge.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/badges]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/badge#definition
  '@type': Claim
  statement: A badge is an award given to a user on a date, identified by a unique Id.
  about: concepts/badge
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# badge

A badge is an award given to a user on a date, identified by a unique Id.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`badges`](../tables/badges.md); its other columns are on the table page.

## Relationships of its table

- [badges.userid → users.id](../mappings/badges-userid-to-users.md) (accepted)
