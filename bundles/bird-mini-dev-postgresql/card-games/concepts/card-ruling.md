---
type: concept
title: card ruling
description: A card ruling is an official ruling or clarification about a specific card, recorded with a date and text.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/card-games/
'@id': concepts/card-ruling
'@type': Concept
isPartOf: ./
page: concepts/card-ruling.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/rulings]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/card-ruling#definition
  '@type': Claim
  statement: A card ruling is an official ruling or clarification about a specific card, recorded with a date and text.
  about: concepts/card-ruling
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# card ruling

A card ruling is an official ruling or clarification about a specific card, recorded with a date and text.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`rulings`](../tables/rulings.md); its other columns are on the table page.

## Relationships of its table

- [rulings.uuid → cards.uuid](../mappings/rulings-uuid-to-cards.md) (accepted)
