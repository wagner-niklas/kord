---
type: reference
title: Original SQLite schema
description: The CREATE TABLE statements of the database's original SQLite file video_games.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': references/original-schema
'@type': Reference
isPartOf: ./
page: references/original-schema.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: original-schema
lifecycle: accepted
passage:
- '@id': references/original-schema#game
  '@type': Passage
  locator: sqlite_master#game
  text: "CREATE TABLE game\n(\n    id        INTEGER not null\n            primary key,\n    genre_id  INTEGER          default NULL,\n    game_name TEXT default NULL,\n    foreign key (genre_id) references genre(id)\n)"
  textKind: verbatim-ddl
  sourceVersion: d45a2b2e9014c1bac97ab0a94ca71a3d17632f046e48e3766134d01f5e155641
  passageSha256: 1f36f4775bf9ccb9c739bf70e5daa87d0c571eedd25331ae7dd117135d432c57
  label: 'Original SQLite schema: game'
- '@id': references/original-schema#game-platform
  '@type': Passage
  locator: sqlite_master#game_platform
  text: "CREATE TABLE game_platform\n(\n    id                INTEGER not null\n            primary key,\n    game_publisher_id INTEGER default NULL,\n    platform_id       INTEGER default NULL,\n    release_year      INTEGER default NULL,\n    foreign key (game_publisher_id) references game_publisher(id),\n    foreign key (platform_id) references platform(id)\n)"
  textKind: verbatim-ddl
  sourceVersion: d45a2b2e9014c1bac97ab0a94ca71a3d17632f046e48e3766134d01f5e155641
  passageSha256: 2817f10b726664bc84ac05edb3495f9602a297b122f8dca86896450dfe5240f6
  label: 'Original SQLite schema: game-platform'
- '@id': references/original-schema#game-publisher
  '@type': Passage
  locator: sqlite_master#game_publisher
  text: "CREATE TABLE game_publisher\n(\n    id           INTEGER not null\n            primary key,\n    game_id      INTEGER default NULL,\n    publisher_id INTEGER default NULL,\n    foreign key (game_id) references game(id),\n    foreign key (publisher_id) references publisher(id)\n)"
  textKind: verbatim-ddl
  sourceVersion: d45a2b2e9014c1bac97ab0a94ca71a3d17632f046e48e3766134d01f5e155641
  passageSha256: fabf4ff6c548fce4529d534733b3e08babb2cc8bce96f143efc8ce8a1eca462f
  label: 'Original SQLite schema: game-publisher'
- '@id': references/original-schema#genre
  '@type': Passage
  locator: sqlite_master#genre
  text: "CREATE TABLE genre\n(\n    id         INTEGER not null\n            primary key,\n    genre_name TEXT default NULL\n)"
  textKind: verbatim-ddl
  sourceVersion: d45a2b2e9014c1bac97ab0a94ca71a3d17632f046e48e3766134d01f5e155641
  passageSha256: 700d65fcb86013dc7219fed12b720801792050bc67ef45cd460889ece0604c83
  label: 'Original SQLite schema: genre'
- '@id': references/original-schema#platform
  '@type': Passage
  locator: sqlite_master#platform
  text: "CREATE TABLE platform\n(\n    id            INTEGER not null\n            primary key,\n    platform_name TEXT default NULL\n)"
  textKind: verbatim-ddl
  sourceVersion: d45a2b2e9014c1bac97ab0a94ca71a3d17632f046e48e3766134d01f5e155641
  passageSha256: 88e9cf2092736a769f089965585ec1f02b8bdf7fd2c2c9096ce524f41923c55c
  label: 'Original SQLite schema: platform'
- '@id': references/original-schema#publisher
  '@type': Passage
  locator: sqlite_master#publisher
  text: "CREATE TABLE publisher\n(\n    id             INTEGER not null\n            primary key,\n    publisher_name TEXT default NULL\n)"
  textKind: verbatim-ddl
  sourceVersion: d45a2b2e9014c1bac97ab0a94ca71a3d17632f046e48e3766134d01f5e155641
  passageSha256: 0478deda778d1ff64970cd1de319501476a509f9338133413b2fbd8bac00d9f9
  label: 'Original SQLite schema: publisher'
- '@id': references/original-schema#region
  '@type': Passage
  locator: sqlite_master#region
  text: "CREATE TABLE region\n(\n    id          INTEGER not null\n            primary key,\n    region_name TEXT default NULL\n)"
  textKind: verbatim-ddl
  sourceVersion: d45a2b2e9014c1bac97ab0a94ca71a3d17632f046e48e3766134d01f5e155641
  passageSha256: 7abc8357d29b5ddde7cb38198a5e2ff40c2bc9659a42f192fa23649b9858f0d3
  label: 'Original SQLite schema: region'
- '@id': references/original-schema#region-sales
  '@type': Passage
  locator: sqlite_master#region_sales
  text: "CREATE TABLE region_sales\n(\n    region_id        INTEGER           default NULL,\n    game_platform_id INTEGER           default NULL,\n    num_sales        REAL default NULL,\n    foreign key (game_platform_id) references game_platform(id),\n    foreign key (region_id) references region(id)\n)"
  textKind: verbatim-ddl
  sourceVersion: d45a2b2e9014c1bac97ab0a94ca71a3d17632f046e48e3766134d01f5e155641
  passageSha256: 81513f10dd907a6a5581b2e9e4b16c95b0d011921d66a9395fc08da5e5fdd376
  label: 'Original SQLite schema: region-sales'
---

# Original SQLite schema

## game

Locator: `sqlite_master#game`

```text
CREATE TABLE game
(
    id        INTEGER not null
            primary key,
    genre_id  INTEGER          default NULL,
    game_name TEXT default NULL,
    foreign key (genre_id) references genre(id)
)
```

## game-platform

Locator: `sqlite_master#game_platform`

```text
CREATE TABLE game_platform
(
    id                INTEGER not null
            primary key,
    game_publisher_id INTEGER default NULL,
    platform_id       INTEGER default NULL,
    release_year      INTEGER default NULL,
    foreign key (game_publisher_id) references game_publisher(id),
    foreign key (platform_id) references platform(id)
)
```

## game-publisher

Locator: `sqlite_master#game_publisher`

```text
CREATE TABLE game_publisher
(
    id           INTEGER not null
            primary key,
    game_id      INTEGER default NULL,
    publisher_id INTEGER default NULL,
    foreign key (game_id) references game(id),
    foreign key (publisher_id) references publisher(id)
)
```

## genre

Locator: `sqlite_master#genre`

```text
CREATE TABLE genre
(
    id         INTEGER not null
            primary key,
    genre_name TEXT default NULL
)
```

## platform

Locator: `sqlite_master#platform`

```text
CREATE TABLE platform
(
    id            INTEGER not null
            primary key,
    platform_name TEXT default NULL
)
```

## publisher

Locator: `sqlite_master#publisher`

```text
CREATE TABLE publisher
(
    id             INTEGER not null
            primary key,
    publisher_name TEXT default NULL
)
```

## region

Locator: `sqlite_master#region`

```text
CREATE TABLE region
(
    id          INTEGER not null
            primary key,
    region_name TEXT default NULL
)
```

## region-sales

Locator: `sqlite_master#region_sales`

```text
CREATE TABLE region_sales
(
    region_id        INTEGER           default NULL,
    game_platform_id INTEGER           default NULL,
    num_sales        REAL default NULL,
    foreign key (game_platform_id) references game_platform(id),
    foreign key (region_id) references region(id)
)
```
