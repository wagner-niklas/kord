---
okf_version: '0.3'
title: bird-train-subset-postgresql video_games
description: Knowledge bundle for writing SQL against the PostgreSQL database video_games (bird-train-subset-postgresql), built automatically from its schema, data and documentation.
license: CC-BY-SA-4.0
---

# video_games

Automatically built bundle for `video_games` (bird-train-subset-postgresql). SQL dialect: PostgreSQL. Model proposals are published as candidates with their status; there was no independent human review. The same records are an RDF graph (`graph/context.ttl`, written once the bundle is validated) and, as a conceptual model in RDF/OWL terms, with a class per table and a property per relationship and column ([graph/conceptual-model.ttl](graph/conceptual-model.ttl)).

## Tables

| Table | Rows | One row is |
|---|---|---|
| [`game`](tables/game.md) | 11317 | A single row represents one video game with its unique identifier, name, and genre. (candidate) |
| [`game_platform`](tables/game-platform.md) | 16326 | A row represents a specific release of a game (identified by its publisher) on a particular platform in a given year. (candidate) |
| [`game_publisher`](tables/game-publisher.md) | 11732 | A row represents the assignment of a publisher to a game, linking a specific game to a specific publisher. (candidate) |
| [`genre`](tables/genre.md) | 12 | A single row represents one game genre, identified by its unique id and named by genre_name. (candidate) |
| [`platform`](tables/platform.md) | 31 | A single row represents one game platform, identified by a unique integer id and a platform name. (candidate) |
| [`publisher`](tables/publisher.md) | 577 | A single row represents one game publisher, identified by a unique integer id and a publisher name. (candidate) |
| [`region`](tables/region.md) | 4 | A single row represents one geographic region for video game sales. (candidate) |
| [`region_sales`](tables/region-sales.md) | 65320 | A row records the number of sales for a specific game platform in a specific region. (candidate) |

## Mappings

Relationships between tables: which column refers to which.

- [game.genre_id → genre.id](mappings/game-genre-id-to-genre.md) (accepted, declared)
- [game_platform.game_publisher_id → game_publisher.id](mappings/game-platform-game-publisher-id-to-game-publisher.md) (accepted, declared)
- [game_platform.platform_id → platform.id](mappings/game-platform-platform-id-to-platform.md) (accepted, declared)
- [game_publisher.game_id → game.id](mappings/game-publisher-game-id-to-game.md) (accepted, original-schema)
- [game_publisher.publisher_id → publisher.id](mappings/game-publisher-publisher-id-to-publisher.md) (accepted, declared)
- [region_sales.game_platform_id → game_platform.id](mappings/region-sales-game-platform-id-to-game-platform.md) (accepted, declared)
- [region_sales.region_id → region.id](mappings/region-sales-region-id-to-region.md) (accepted, declared)

## Concepts

- [game](concepts/game.md) (candidate): A video game identified by a unique id and named by game_name.
- [game platform release](concepts/game-platform-release.md) (candidate): A specific release of a game on a platform in a given year, identified by a unique id.
- [game publisher assignment](concepts/game-publisher-assignment.md) (candidate): An assignment of a publisher to a game, identified by a unique id.
- [genre](concepts/genre.md) (candidate): A game genre identified by a unique id and named by genre_name.
- [platform](concepts/platform.md) (candidate): A game platform identified by a unique id and named by platform_name.
- [publisher](concepts/publisher.md) (candidate): A game publisher identified by a unique id and named by publisher_name.
- [region](concepts/region.md) (candidate): A geographic region for video game sales, identified by a unique id and named by region_name.
- [regional game platform sales](concepts/regional-game-platform-sales.md) (candidate): A regional game platform sales is the number of sales recorded for a specific game platform in a specific region.

## Values

Documented codes of a column and their meaning.

- [`genre.genre_name`](values/genre-col-genre-name.md): `Action`, `Adventure`, `Strategy`, `Role-Playing`

## Rules

Documented calculations, categories and thresholds.

- [number of games sold in the region](rules/number-of-games-sold-in-the-region.md) (candidate): The number of games sold in the region = num_sales * 100000

## References

- [Database description files](references/database-description.md): The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
- [Declared PostgreSQL schema](references/database-schema.md): The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
- [Database snapshot](references/database-snapshot.md): Read-only PostgreSQL database video_games as inspected by this build.
- [Original SQLite schema](references/original-schema.md): The CREATE TABLE statements of the database's original SQLite file video_games.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.

## Policies

A lookup policy is a measurable test of whether a column pair works as a lookup: each referring row finds exactly one row of the referenced table. A relationship page states for each policy whether its measured counts pass it. Passing means the counts fit; it does not show that the relationship is meant.

- [Pipeline optional lookup policy](policies/pipeline-optional-lookup-v1.md): passing means that a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
- [Pipeline required lookup policy](policies/pipeline-required-lookup-v1.md): passing means that every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.

