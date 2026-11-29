---
type: concept
title: card legality
description: A card legality is the legal status of a specific card in a particular format of play.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/card-games/
'@id': concepts/card-legality
'@type': Concept
isPartOf: ./
page: concepts/card-legality.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/legalities]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/card-legality#definition
  '@type': Claim
  statement: A card legality is the legal status of a specific card in a particular format of play.
  about: concepts/card-legality
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# card legality

A card legality is the legal status of a specific card in a particular format of play.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`legalities`](../tables/legalities.md); its other columns are on the table page.

## Relationships of its table

- [legalities.uuid → cards.uuid](../mappings/legalities-uuid-to-cards.md) (accepted)

## Code lists of its columns

- [`legalities.status`](../values/legalities-col-status.md)
