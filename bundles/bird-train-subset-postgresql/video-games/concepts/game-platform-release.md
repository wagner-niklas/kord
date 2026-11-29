---
type: concept
title: game platform release
description: A specific release of a game on a platform in a given year, identified by a unique id.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': concepts/game-platform-release
'@type': Concept
isPartOf: ./
page: concepts/game-platform-release.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/game-platform]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/region-sales#col-game-platform-id
  scopeTable: tables/region-sales
  role: reference
  description: game platform release for which sales are recorded
  label: region_sales.game_platform_id
claim:
- '@id': concepts/game-platform-release#definition
  '@type': Claim
  statement: A specific release of a game on a platform in a given year, identified by a unique id.
  about: concepts/game-platform-release
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#game-platform-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique identifier of the record
  assessment: {'@type': Assessment, supportState: supported}
---

# game platform release

A specific release of a game on a platform in a given year, identified by a unique id.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#game-platform-id`](../references/database-description.md#game-platform-id): “the unique identifier of the record”

Instances: rows of [`game_platform`](../tables/game-platform.md); its other columns are on the table page.

## Columns

- [`region_sales.game_platform_id`](../tables/region-sales.md) (reference): game platform release for which sales are recorded. Refers to `game_platform` through [mappings/region-sales-game-platform-id-to-game-platform](../mappings/region-sales-game-platform-id-to-game-platform.md) (accepted).

## Relationships of its table

- [game_platform.game_publisher_id → game_publisher.id](../mappings/game-platform-game-publisher-id-to-game-publisher.md) (accepted)
- [game_platform.platform_id → platform.id](../mappings/game-platform-platform-id-to-platform.md) (accepted)
- [region_sales.game_platform_id → game_platform.id](../mappings/region-sales-game-platform-id-to-game-platform.md) (accepted)
