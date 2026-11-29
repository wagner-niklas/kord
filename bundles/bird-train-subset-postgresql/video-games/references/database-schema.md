---
type: reference
title: Declared PostgreSQL schema
description: The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#game
  '@type': Passage
  locator: information_schema.columns#game
  text: "CREATE TABLE \"game\" (\n    \"id\" bigint NOT NULL,\n    \"genre_id\" bigint,\n    \"game_name\" text,\n    PRIMARY KEY (\"id\"),\n    FOREIGN KEY (\"genre_id\") REFERENCES \"genre\" (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 6c9d09af3e017d7c502707305263d4b67ea225c94333bdf90a0879c9f9cdb642
  passageSha256: c0d5ed4c134ec349a9d0670627ae67d7a2920eb53f435064014780a0814bcd2f
  label: 'Declared PostgreSQL schema: game'
- '@id': references/database-schema#game-platform
  '@type': Passage
  locator: information_schema.columns#game_platform
  text: "CREATE TABLE \"game_platform\" (\n    \"id\" bigint NOT NULL,\n    \"game_publisher_id\" bigint,\n    \"platform_id\" bigint,\n    \"release_year\" bigint,\n    PRIMARY KEY (\"id\"),\n    FOREIGN KEY (\"platform_id\") REFERENCES \"platform\" (\"id\"),\n    FOREIGN KEY (\"game_publisher_id\") REFERENCES \"game_publisher\" (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 6c9d09af3e017d7c502707305263d4b67ea225c94333bdf90a0879c9f9cdb642
  passageSha256: ff5a825854f199e2fe197abc018c12238e027519d70959ed4a159c575025f255
  label: 'Declared PostgreSQL schema: game-platform'
- '@id': references/database-schema#game-publisher
  '@type': Passage
  locator: information_schema.columns#game_publisher
  text: "CREATE TABLE \"game_publisher\" (\n    \"id\" bigint NOT NULL,\n    \"game_id\" bigint,\n    \"publisher_id\" bigint,\n    PRIMARY KEY (\"id\"),\n    FOREIGN KEY (\"publisher_id\") REFERENCES \"publisher\" (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 6c9d09af3e017d7c502707305263d4b67ea225c94333bdf90a0879c9f9cdb642
  passageSha256: 52b104d7ae78fa8c9d59c70483b5cad1ccd3b5699a1ad8088eed8d8e40693c23
  label: 'Declared PostgreSQL schema: game-publisher'
- '@id': references/database-schema#genre
  '@type': Passage
  locator: information_schema.columns#genre
  text: "CREATE TABLE \"genre\" (\n    \"id\" bigint NOT NULL,\n    \"genre_name\" text,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 6c9d09af3e017d7c502707305263d4b67ea225c94333bdf90a0879c9f9cdb642
  passageSha256: 37bb0228c3ff952a69b8d35ad97cb8fe6da49ab256c7cdb66fdfec7a52d2ee52
  label: 'Declared PostgreSQL schema: genre'
- '@id': references/database-schema#platform
  '@type': Passage
  locator: information_schema.columns#platform
  text: "CREATE TABLE \"platform\" (\n    \"id\" bigint NOT NULL,\n    \"platform_name\" text,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 6c9d09af3e017d7c502707305263d4b67ea225c94333bdf90a0879c9f9cdb642
  passageSha256: c0d0447486d16d0f155f5daf18f5e0d99f5567ac3c186cc91d85b6212e09be06
  label: 'Declared PostgreSQL schema: platform'
- '@id': references/database-schema#publisher
  '@type': Passage
  locator: information_schema.columns#publisher
  text: "CREATE TABLE \"publisher\" (\n    \"id\" bigint NOT NULL,\n    \"publisher_name\" text,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 6c9d09af3e017d7c502707305263d4b67ea225c94333bdf90a0879c9f9cdb642
  passageSha256: 15f7a43e9136fc78466544668160579ea9a6eaa07fa25961fa7f714859d1a576
  label: 'Declared PostgreSQL schema: publisher'
- '@id': references/database-schema#region
  '@type': Passage
  locator: information_schema.columns#region
  text: "CREATE TABLE \"region\" (\n    \"id\" bigint NOT NULL,\n    \"region_name\" text,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 6c9d09af3e017d7c502707305263d4b67ea225c94333bdf90a0879c9f9cdb642
  passageSha256: ca958f9007c56d2305fd8c8c4e29d15a7e53a6fcbedf2ffdc136b6446e2dd643
  label: 'Declared PostgreSQL schema: region'
- '@id': references/database-schema#region-sales
  '@type': Passage
  locator: information_schema.columns#region_sales
  text: "CREATE TABLE \"region_sales\" (\n    \"region_id\" bigint,\n    \"game_platform_id\" bigint,\n    \"num_sales\" real,\n    FOREIGN KEY (\"region_id\") REFERENCES \"region\" (\"id\"),\n    FOREIGN KEY (\"game_platform_id\") REFERENCES \"game_platform\" (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 6c9d09af3e017d7c502707305263d4b67ea225c94333bdf90a0879c9f9cdb642
  passageSha256: 2f7b96f4c0bc0beff88f3624040d526421e72e70ed113f94a73390e3445799b6
  label: 'Declared PostgreSQL schema: region-sales'
---

# Declared PostgreSQL schema

## game

Locator: `information_schema.columns#game`

```text
CREATE TABLE "game" (
    "id" bigint NOT NULL,
    "genre_id" bigint,
    "game_name" text,
    PRIMARY KEY ("id"),
    FOREIGN KEY ("genre_id") REFERENCES "genre" ("id")
)
```

## game-platform

Locator: `information_schema.columns#game_platform`

```text
CREATE TABLE "game_platform" (
    "id" bigint NOT NULL,
    "game_publisher_id" bigint,
    "platform_id" bigint,
    "release_year" bigint,
    PRIMARY KEY ("id"),
    FOREIGN KEY ("platform_id") REFERENCES "platform" ("id"),
    FOREIGN KEY ("game_publisher_id") REFERENCES "game_publisher" ("id")
)
```

## game-publisher

Locator: `information_schema.columns#game_publisher`

```text
CREATE TABLE "game_publisher" (
    "id" bigint NOT NULL,
    "game_id" bigint,
    "publisher_id" bigint,
    PRIMARY KEY ("id"),
    FOREIGN KEY ("publisher_id") REFERENCES "publisher" ("id")
)
```

## genre

Locator: `information_schema.columns#genre`

```text
CREATE TABLE "genre" (
    "id" bigint NOT NULL,
    "genre_name" text,
    PRIMARY KEY ("id")
)
```

## platform

Locator: `information_schema.columns#platform`

```text
CREATE TABLE "platform" (
    "id" bigint NOT NULL,
    "platform_name" text,
    PRIMARY KEY ("id")
)
```

## publisher

Locator: `information_schema.columns#publisher`

```text
CREATE TABLE "publisher" (
    "id" bigint NOT NULL,
    "publisher_name" text,
    PRIMARY KEY ("id")
)
```

## region

Locator: `information_schema.columns#region`

```text
CREATE TABLE "region" (
    "id" bigint NOT NULL,
    "region_name" text,
    PRIMARY KEY ("id")
)
```

## region-sales

Locator: `information_schema.columns#region_sales`

```text
CREATE TABLE "region_sales" (
    "region_id" bigint,
    "game_platform_id" bigint,
    "num_sales" real,
    FOREIGN KEY ("region_id") REFERENCES "region" ("id"),
    FOREIGN KEY ("game_platform_id") REFERENCES "game_platform" ("id")
)
```
