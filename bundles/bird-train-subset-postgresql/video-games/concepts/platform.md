---
type: concept
title: platform
description: A game platform identified by a unique id and named by platform_name.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': concepts/platform
'@type': Concept
isPartOf: ./
page: concepts/platform.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/platform]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/platform#col-platform-name
  scopeTable: tables/platform
  role: label
  description: name of the platform
  label: platform.platform_name
- '@type': Mapping
  mapsColumn: tables/game-platform#col-platform-id
  scopeTable: tables/game-platform
  role: reference
  description: platform on which the game is released
  label: game_platform.platform_id
claim:
- '@id': concepts/platform#definition
  '@type': Claim
  statement: A game platform identified by a unique id and named by platform_name.
  about: concepts/platform
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#platform-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique identifier of the game platform
  assessment: {'@type': Assessment, supportState: supported}
---

# platform

A game platform identified by a unique id and named by platform_name.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#platform-id`](../references/database-description.md#platform-id): “the unique identifier of the game platform”

Instances: rows of [`platform`](../tables/platform.md), named by `platform_name`; its other columns are on the table page.

## Columns

- [`platform.platform_name`](../tables/platform.md) (label): name of the platform. Reached from `game_platform` via `platform_id` ([mappings/game-platform-platform-id-to-platform](../mappings/game-platform-platform-id-to-platform.md), accepted).
- [`game_platform.platform_id`](../tables/game-platform.md) (reference): platform on which the game is released. Refers to `platform` through [mappings/game-platform-platform-id-to-platform](../mappings/game-platform-platform-id-to-platform.md) (accepted).

## Relationships of its table

- [game_platform.platform_id → platform.id](../mappings/game-platform-platform-id-to-platform.md) (accepted)
