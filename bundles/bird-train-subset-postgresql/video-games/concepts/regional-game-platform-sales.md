---
type: concept
title: regional game platform sales
description: A regional game platform sales is the number of sales recorded for a specific game platform in a specific region.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': concepts/regional-game-platform-sales
'@type': Concept
isPartOf: ./
page: concepts/regional-game-platform-sales.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/region-sales]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/regional-game-platform-sales#definition
  '@type': Claim
  statement: A regional game platform sales is the number of sales recorded for a specific game platform in a specific region.
  about: concepts/regional-game-platform-sales
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# regional game platform sales

A regional game platform sales is the number of sales recorded for a specific game platform in a specific region.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`region_sales`](../tables/region-sales.md); its other columns are on the table page.

## Rules computed per regional game platform sales

- [number of games sold in the region](../rules/number-of-games-sold-in-the-region.md) (candidate): The number of games sold in the region = num_sales * 100000

## Relationships of its table

- [region_sales.game_platform_id → game_platform.id](../mappings/region-sales-game-platform-id-to-game-platform.md) (accepted)
- [region_sales.region_id → region.id](../mappings/region-sales-region-id-to-region.md) (accepted)

## Open questions about its table

- Which unit does `region_sales.num_sales` use? ([table page](../tables/region-sales.md))
