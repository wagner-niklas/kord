---
type: concept
title: game
description: A video game identified by a unique id and named by game_name.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': concepts/game
'@type': Concept
isPartOf: ./
page: concepts/game.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/game]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/game#col-game-name
  scopeTable: tables/game
  role: label
  description: name of the game
  label: game.game_name
- '@type': Mapping
  mapsColumn: tables/game-publisher#col-game-id
  scopeTable: tables/game-publisher
  role: reference
  description: game that is assigned to a publisher
  label: game_publisher.game_id
claim:
- '@id': concepts/game#definition
  '@type': Claim
  statement: A video game identified by a unique id and named by game_name.
  about: concepts/game
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#game-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique identifier of the game
  assessment: {'@type': Assessment, supportState: supported}
---

# game

A video game identified by a unique id and named by game_name.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#game-id`](../references/database-description.md#game-id): “the unique identifier of the game”

Instances: rows of [`game`](../tables/game.md), named by `game_name`; its other columns are on the table page.

## Columns

- [`game.game_name`](../tables/game.md) (label): name of the game. Reached from `game_publisher` via `game_id` ([mappings/game-publisher-game-id-to-game](../mappings/game-publisher-game-id-to-game.md), accepted).
- [`game_publisher.game_id`](../tables/game-publisher.md) (reference): game that is assigned to a publisher. Refers to `game` through [mappings/game-publisher-game-id-to-game](../mappings/game-publisher-game-id-to-game.md) (accepted).

## Relationships of its table

- [game.genre_id → genre.id](../mappings/game-genre-id-to-genre.md) (accepted)
- [game_publisher.game_id → game.id](../mappings/game-publisher-game-id-to-game.md) (accepted)
