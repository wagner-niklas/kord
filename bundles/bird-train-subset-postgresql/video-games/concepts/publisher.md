---
type: concept
title: publisher
description: A game publisher identified by a unique id and named by publisher_name.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': concepts/publisher
'@type': Concept
isPartOf: ./
page: concepts/publisher.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/publisher]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/publisher#col-publisher-name
  scopeTable: tables/publisher
  role: label
  description: name of the publisher
  label: publisher.publisher_name
- '@type': Mapping
  mapsColumn: tables/game-publisher#col-publisher-id
  scopeTable: tables/game-publisher
  role: reference
  description: publisher assigned to a game
  label: game_publisher.publisher_id
claim:
- '@id': concepts/publisher#definition
  '@type': Claim
  statement: A game publisher identified by a unique id and named by publisher_name.
  about: concepts/publisher
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#publisher-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique identifier of the game publisher
  assessment: {'@type': Assessment, supportState: supported}
---

# publisher

A game publisher identified by a unique id and named by publisher_name.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#publisher-id`](../references/database-description.md#publisher-id): “the unique identifier of the game publisher”

Instances: rows of [`publisher`](../tables/publisher.md), named by `publisher_name`; its other columns are on the table page.

## Columns

- [`publisher.publisher_name`](../tables/publisher.md) (label): name of the publisher. Reached from `game_publisher` via `publisher_id` ([mappings/game-publisher-publisher-id-to-publisher](../mappings/game-publisher-publisher-id-to-publisher.md), accepted).
- [`game_publisher.publisher_id`](../tables/game-publisher.md) (reference): publisher assigned to a game. Refers to `publisher` through [mappings/game-publisher-publisher-id-to-publisher](../mappings/game-publisher-publisher-id-to-publisher.md) (accepted).

## Relationships of its table

- [game_publisher.publisher_id → publisher.id](../mappings/game-publisher-publisher-id-to-publisher.md) (accepted)
