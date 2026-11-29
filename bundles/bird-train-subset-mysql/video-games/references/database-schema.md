---
type: reference
title: Declared MySQL schema
description: The CREATE TABLE statements of the database, read from its MySQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/video-games/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#game
  '@type': Passage
  locator: SHOW CREATE TABLE#game
  text: "CREATE TABLE `game` (\n  `id` int NOT NULL,\n  `genre_id` int DEFAULT NULL,\n  `game_name` text,\n  PRIMARY KEY (`id`),\n  KEY `fk_game_0` (`genre_id`),\n  CONSTRAINT `fk_game_0` FOREIGN KEY (`genre_id`) REFERENCES `genre` (`id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 8a315d0e7024e036e4428917a8c45227fa692a628c05e9cd219da146055b9c43
  passageSha256: 6bc15d92f400ace84cfc88948246b4caf900e03126a269ff55038aaab212386d
  label: 'Declared MySQL schema: game'
- '@id': references/database-schema#game-platform
  '@type': Passage
  locator: SHOW CREATE TABLE#game_platform
  text: "CREATE TABLE `game_platform` (\n  `id` int NOT NULL,\n  `game_publisher_id` int DEFAULT NULL,\n  `platform_id` int DEFAULT NULL,\n  `release_year` int DEFAULT NULL,\n  PRIMARY KEY (`id`),\n  KEY `fk_game_platform_0` (`platform_id`),\n  KEY `fk_game_platform_1` (`game_publisher_id`),\n  CONSTRAINT `fk_game_platform_0` FOREIGN KEY (`platform_id`) REFERENCES `platform` (`id`),\n  CONSTRAINT `fk_game_platform_1` FOREIGN KEY (`game_publisher_id`) REFERENCES `game_publisher` (`id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 8a315d0e7024e036e4428917a8c45227fa692a628c05e9cd219da146055b9c43
  passageSha256: f8c4811d0a2271d6b39ce952114ab01e37c5d2670c7a9ed46ad43b9f058e852d
  label: 'Declared MySQL schema: game-platform'
- '@id': references/database-schema#game-publisher
  '@type': Passage
  locator: SHOW CREATE TABLE#game_publisher
  text: "CREATE TABLE `game_publisher` (\n  `id` int NOT NULL,\n  `game_id` int DEFAULT NULL,\n  `publisher_id` int DEFAULT NULL,\n  PRIMARY KEY (`id`),\n  KEY `fk_game_publisher_0` (`publisher_id`),\n  CONSTRAINT `fk_game_publisher_0` FOREIGN KEY (`publisher_id`) REFERENCES `publisher` (`id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 8a315d0e7024e036e4428917a8c45227fa692a628c05e9cd219da146055b9c43
  passageSha256: 957b442a63c55cce15bb8ddd360f8f9bfcf07b0f4c117a48e04e251b2e1ca781
  label: 'Declared MySQL schema: game-publisher'
- '@id': references/database-schema#genre
  '@type': Passage
  locator: SHOW CREATE TABLE#genre
  text: "CREATE TABLE `genre` (\n  `id` int NOT NULL,\n  `genre_name` text,\n  PRIMARY KEY (`id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 8a315d0e7024e036e4428917a8c45227fa692a628c05e9cd219da146055b9c43
  passageSha256: a1e04b67006ed426f0135ecb7c19c10f6f02dc577569728a0815147ac88d0082
  label: 'Declared MySQL schema: genre'
- '@id': references/database-schema#platform
  '@type': Passage
  locator: SHOW CREATE TABLE#platform
  text: "CREATE TABLE `platform` (\n  `id` int NOT NULL,\n  `platform_name` text,\n  PRIMARY KEY (`id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 8a315d0e7024e036e4428917a8c45227fa692a628c05e9cd219da146055b9c43
  passageSha256: 6957023360449baa3968b221bb8144d6e4268f37b73561a6ee2eeebfd186ceaa
  label: 'Declared MySQL schema: platform'
- '@id': references/database-schema#publisher
  '@type': Passage
  locator: SHOW CREATE TABLE#publisher
  text: "CREATE TABLE `publisher` (\n  `id` int NOT NULL,\n  `publisher_name` text,\n  PRIMARY KEY (`id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 8a315d0e7024e036e4428917a8c45227fa692a628c05e9cd219da146055b9c43
  passageSha256: d9870b6e7c83ccbc8b7036a24de25af304b8ce889c2f35c0985ea1a76aff74f9
  label: 'Declared MySQL schema: publisher'
- '@id': references/database-schema#region
  '@type': Passage
  locator: SHOW CREATE TABLE#region
  text: "CREATE TABLE `region` (\n  `id` int NOT NULL,\n  `region_name` text,\n  PRIMARY KEY (`id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 8a315d0e7024e036e4428917a8c45227fa692a628c05e9cd219da146055b9c43
  passageSha256: 64c4001281c9530ef9f623f9257c6f855922e366bfdfe4d2f5038eb1c6234dfb
  label: 'Declared MySQL schema: region'
- '@id': references/database-schema#region-sales
  '@type': Passage
  locator: SHOW CREATE TABLE#region_sales
  text: "CREATE TABLE `region_sales` (\n  `region_id` int DEFAULT NULL,\n  `game_platform_id` int DEFAULT NULL,\n  `num_sales` double DEFAULT NULL,\n  KEY `fk_region_sales_0` (`region_id`),\n  KEY `fk_region_sales_1` (`game_platform_id`),\n  CONSTRAINT `fk_region_sales_0` FOREIGN KEY (`region_id`) REFERENCES `region` (`id`),\n  CONSTRAINT `fk_region_sales_1` FOREIGN KEY (`game_platform_id`) REFERENCES `game_platform` (`id`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 8a315d0e7024e036e4428917a8c45227fa692a628c05e9cd219da146055b9c43
  passageSha256: 2e2284d669d492c39274149cd4348fe52788666c44d9da5cc1d0f1c46a75fb0c
  label: 'Declared MySQL schema: region-sales'
---

# Declared MySQL schema

## game

Locator: `SHOW CREATE TABLE#game`

```text
CREATE TABLE `game` (
  `id` int NOT NULL,
  `genre_id` int DEFAULT NULL,
  `game_name` text,
  PRIMARY KEY (`id`),
  KEY `fk_game_0` (`genre_id`),
  CONSTRAINT `fk_game_0` FOREIGN KEY (`genre_id`) REFERENCES `genre` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## game-platform

Locator: `SHOW CREATE TABLE#game_platform`

```text
CREATE TABLE `game_platform` (
  `id` int NOT NULL,
  `game_publisher_id` int DEFAULT NULL,
  `platform_id` int DEFAULT NULL,
  `release_year` int DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `fk_game_platform_0` (`platform_id`),
  KEY `fk_game_platform_1` (`game_publisher_id`),
  CONSTRAINT `fk_game_platform_0` FOREIGN KEY (`platform_id`) REFERENCES `platform` (`id`),
  CONSTRAINT `fk_game_platform_1` FOREIGN KEY (`game_publisher_id`) REFERENCES `game_publisher` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## game-publisher

Locator: `SHOW CREATE TABLE#game_publisher`

```text
CREATE TABLE `game_publisher` (
  `id` int NOT NULL,
  `game_id` int DEFAULT NULL,
  `publisher_id` int DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `fk_game_publisher_0` (`publisher_id`),
  CONSTRAINT `fk_game_publisher_0` FOREIGN KEY (`publisher_id`) REFERENCES `publisher` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## genre

Locator: `SHOW CREATE TABLE#genre`

```text
CREATE TABLE `genre` (
  `id` int NOT NULL,
  `genre_name` text,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## platform

Locator: `SHOW CREATE TABLE#platform`

```text
CREATE TABLE `platform` (
  `id` int NOT NULL,
  `platform_name` text,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## publisher

Locator: `SHOW CREATE TABLE#publisher`

```text
CREATE TABLE `publisher` (
  `id` int NOT NULL,
  `publisher_name` text,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## region

Locator: `SHOW CREATE TABLE#region`

```text
CREATE TABLE `region` (
  `id` int NOT NULL,
  `region_name` text,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## region-sales

Locator: `SHOW CREATE TABLE#region_sales`

```text
CREATE TABLE `region_sales` (
  `region_id` int DEFAULT NULL,
  `game_platform_id` int DEFAULT NULL,
  `num_sales` double DEFAULT NULL,
  KEY `fk_region_sales_0` (`region_id`),
  KEY `fk_region_sales_1` (`game_platform_id`),
  CONSTRAINT `fk_region_sales_0` FOREIGN KEY (`region_id`) REFERENCES `region` (`id`),
  CONSTRAINT `fk_region_sales_1` FOREIGN KEY (`game_platform_id`) REFERENCES `game_platform` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```
