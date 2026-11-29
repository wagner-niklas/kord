---
type: concept
title: game publisher assignment
description: An assignment of a publisher to a game, identified by a unique id.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': concepts/game-publisher-assignment
'@type': Concept
isPartOf: ./
page: concepts/game-publisher-assignment.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/game-publisher]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/game-platform#col-game-publisher-id
  scopeTable: tables/game-platform
  role: reference
  description: game publisher assignment for a specific release
  label: game_platform.game_publisher_id
claim:
- '@id': concepts/game-publisher-assignment#definition
  '@type': Claim
  statement: An assignment of a publisher to a game, identified by a unique id.
  about: concepts/game-publisher-assignment
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#game-publisher-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique identifier of the game publisher
  assessment: {'@type': Assessment, supportState: supported}
---

# game publisher assignment

An assignment of a publisher to a game, identified by a unique id.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#game-publisher-id`](../references/database-description.md#game-publisher-id): “the unique identifier of the game publisher”

Instances: rows of [`game_publisher`](../tables/game-publisher.md); its other columns are on the table page.

## Columns

- [`game_platform.game_publisher_id`](../tables/game-platform.md) (reference): game publisher assignment for a specific release. Refers to `game_publisher` through [mappings/game-platform-game-publisher-id-to-game-publisher](../mappings/game-platform-game-publisher-id-to-game-publisher.md) (accepted).

## Relationships of its table

- [game_platform.game_publisher_id → game_publisher.id](../mappings/game-platform-game-publisher-id-to-game-publisher.md) (accepted)
- [game_publisher.game_id → game.id](../mappings/game-publisher-game-id-to-game.md) (accepted)
- [game_publisher.publisher_id → publisher.id](../mappings/game-publisher-publisher-id-to-publisher.md) (accepted)
