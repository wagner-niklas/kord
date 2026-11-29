---
type: concept
title: genre
description: A game genre identified by a unique id and named by genre_name.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': concepts/genre
'@type': Concept
isPartOf: ./
page: concepts/genre.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/genre]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/genre#col-genre-name
  scopeTable: tables/genre
  role: label
  description: name of the genre
  label: genre.genre_name
- '@type': Mapping
  mapsColumn: tables/game#col-genre-id
  scopeTable: tables/game
  role: reference
  description: genre of the game
  label: game.genre_id
claim:
- '@id': concepts/genre#definition
  '@type': Claim
  statement: A game genre identified by a unique id and named by genre_name.
  about: concepts/genre
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#genre-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique identifier of the game genre
  assessment: {'@type': Assessment, supportState: supported}
---

# genre

A game genre identified by a unique id and named by genre_name.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#genre-id`](../references/database-description.md#genre-id): “the unique identifier of the game genre”

Instances: rows of [`genre`](../tables/genre.md), named by `genre_name`; its other columns are on the table page.

## Columns

- [`genre.genre_name`](../tables/genre.md) (label): name of the genre. Reached from `game` via `genre_id` ([mappings/game-genre-id-to-genre](../mappings/game-genre-id-to-genre.md), accepted).
- [`game.genre_id`](../tables/game.md) (reference): genre of the game. Refers to `genre` through [mappings/game-genre-id-to-genre](../mappings/game-genre-id-to-genre.md) (accepted).

## Relationships of its table

- [game.genre_id → genre.id](../mappings/game-genre-id-to-genre.md) (accepted)

## Code lists of its columns

- [`genre.genre_name`](../values/genre-col-genre-name.md)
