---
type: reference
title: Database description files
description: The description files that come with the database, one passage per documented column; statements of this bundle quote them as evidence.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': references/database-description
'@type': Reference
isPartOf: ./
page: references/database-description.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: benchmark-database-description
lifecycle: accepted
passage:
- '@id': references/database-description#game-id
  '@type': Passage
  locator: database_description/game.csv#row=2
  text: 'column: id

    description: the unique identifier of the game

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: b115f6598b1e1a353c36f0d52da047c69b895cb07f59270d01698e39da11847b
  passageSha256: 3caadec645692bc5653b900858f31fd4aebba1982361657304985c848c3181ab
  label: 'Database description files: game-id'
- '@id': references/database-description#game-genre-id
  '@type': Passage
  locator: database_description/game.csv#row=3
  text: 'column: genre_id

    expanded name: genre id

    description: the id of the game genre

    data format: integer

    value description: commonsense evidence:

    If game A and game B have the same genre, the user who likes game A may also like game B.'
  textKind: csv-row-fields
  sourceVersion: b115f6598b1e1a353c36f0d52da047c69b895cb07f59270d01698e39da11847b
  passageSha256: 8457bb21254af53f2fffa94c7b3050b2ba0e687818993afe0f7dc792d8a06661
  label: 'Database description files: game-genre-id'
- '@id': references/database-description#game-game-name
  '@type': Passage
  locator: database_description/game.csv#row=4
  text: 'column: game_name

    expanded name: game name

    description: the name of the game

    data format: text'
  textKind: csv-row-fields
  sourceVersion: b115f6598b1e1a353c36f0d52da047c69b895cb07f59270d01698e39da11847b
  passageSha256: 2d20b65e4a07df9b563459bce199a7b695274361902c6ccc490e67971c13db3d
  label: 'Database description files: game-game-name'
- '@id': references/database-description#game-platform-id
  '@type': Passage
  locator: database_description/game_platform.csv#row=2
  text: 'column: id

    description: the unique identifier of the record

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: bac84172100df701fb9be076919a5872d3a13ff9cf5a374934619d64ad76ef75
  passageSha256: db65cf55fb818f8babdda49a0c49cbe952a4f77fc5862cccceb107076be9bc7f
  label: 'Database description files: game-platform-id'
- '@id': references/database-description#game-platform-game-publisher-id
  '@type': Passage
  locator: database_description/game_platform.csv#row=3
  text: 'column: game_publisher_id

    expanded name: game publisher id

    description: the id of the game publisher

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: bac84172100df701fb9be076919a5872d3a13ff9cf5a374934619d64ad76ef75
  passageSha256: e1b53686762b0c6b519e5d5925f2d7bd944b028bcf0dd112c5ad4355c4b0f41f
  label: 'Database description files: game-platform-game-publisher-id'
- '@id': references/database-description#game-platform-platform-id
  '@type': Passage
  locator: database_description/game_platform.csv#row=4
  text: 'column: platform_id

    expanded name: platform id

    description: the id of the platform

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: bac84172100df701fb9be076919a5872d3a13ff9cf5a374934619d64ad76ef75
  passageSha256: 50b5542bf4850de70243e1d050015bd9ecb1dd21509e3f78df306d5a1940dedb
  label: 'Database description files: game-platform-platform-id'
- '@id': references/database-description#game-platform-release-year
  '@type': Passage
  locator: database_description/game_platform.csv#row=5
  text: 'column: release_year

    expanded name: release year

    description: the release year of the game

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: bac84172100df701fb9be076919a5872d3a13ff9cf5a374934619d64ad76ef75
  passageSha256: 5774b516d08fa264acaef4a3771ecf6b410e190042926e3409efb374c2c671ca
  label: 'Database description files: game-platform-release-year'
- '@id': references/database-description#game-publisher-id
  '@type': Passage
  locator: database_description/game_publisher.csv#row=2
  text: 'column: id

    description: the unique identifier of the game publisher

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: d6be4fcc529f35a64041bbc9eab6139dc7031cca8f6ad3e59a5482861c2bebea
  passageSha256: f46f64577b182e4f64a709514394b96580d2938a5f75a116fb791720e873f678
  label: 'Database description files: game-publisher-id'
- '@id': references/database-description#game-publisher-game-id
  '@type': Passage
  locator: database_description/game_publisher.csv#row=3
  text: 'column: game_id

    expanded name: game id

    description: the id of the game

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: d6be4fcc529f35a64041bbc9eab6139dc7031cca8f6ad3e59a5482861c2bebea
  passageSha256: 3e49391c4a2b4e56a17d205da7b52acfb89236fa9166881d5c0f218a3b3511d1
  label: 'Database description files: game-publisher-game-id'
- '@id': references/database-description#game-publisher-publisher-id
  '@type': Passage
  locator: database_description/game_publisher.csv#row=4
  text: 'column: publisher_id

    expanded name: publisher id

    description: the id of the publisher

    data format: integer

    value description: commonsense evidence:

    If game A and game B were published by the same publisher, the user who likes game A may also like game B if the user is a fan of the publisher company.'
  textKind: csv-row-fields
  sourceVersion: d6be4fcc529f35a64041bbc9eab6139dc7031cca8f6ad3e59a5482861c2bebea
  passageSha256: b77c57dbacc4a55d29d3777b6661aa37c492e2fec4f2dc943478f70c8f7f13cb
  label: 'Database description files: game-publisher-publisher-id'
- '@id': references/database-description#genre-id
  '@type': Passage
  locator: database_description/genre.csv#row=2
  text: 'column: id

    description: the unique identifier of the game genre

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 9c8a6cf4290824deebad4565a58875115b84cee9e7a99101a8279e255a36c058
  passageSha256: 5b29da9ae2f0c7454b94ce510f7a8061daac61b23d2ab8363c9a09de3a450f52
  label: 'Database description files: genre-id'
- '@id': references/database-description#genre-genre-name
  '@type': Passage
  locator: database_description/genre.csv#row=3
  text: 'column: genre_name

    description: the game genre

    data format: text

    value description: commonsense evidence:

    The game genre can have a significant effect on the game. The genre refers to the category or type of game, such as action, adventure, strategy, or role-playing. The genre can determine the general style and gameplay of the game, as well as the expectations of the players. The genre can also affect the audience for the game, as different genres may appeal to different groups of players.'
  textKind: csv-row-fields
  sourceVersion: 9c8a6cf4290824deebad4565a58875115b84cee9e7a99101a8279e255a36c058
  passageSha256: 7ec14b5b22beefe9b519fbd31e50ab18940b116e4e4d4e6afa2b7b6eb6737c56
  label: 'Database description files: genre-genre-name'
- '@id': references/database-description#platform-id
  '@type': Passage
  locator: database_description/platform.csv#row=2
  text: 'column: id

    description: the unique identifier of the game platform

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: f8c63efd5862c599a2f4620c4b7e66b095fb96c6fb04bf60dfdd4c4377f98ce3
  passageSha256: 6a833b803b16d1649eaf98754c6d382f6f464eafd3501ca79b087383a73be84d
  label: 'Database description files: platform-id'
- '@id': references/database-description#platform-platform-name
  '@type': Passage
  locator: database_description/platform.csv#row=3
  text: 'column: platform_name

    description: the name of the platform

    data format: text

    value description: commonsense evidence:

    The game platform, or the platform on which a game is played, can have a significant effect on the game. The platform can determine what hardware and software the game can run on, as well as the technical capabilities of the game. The platform can also affect the audience for the game, as different platforms may attract different groups of players.'
  textKind: csv-row-fields
  sourceVersion: f8c63efd5862c599a2f4620c4b7e66b095fb96c6fb04bf60dfdd4c4377f98ce3
  passageSha256: da08ff7a10185055edd316d05d7025f01f6b25764e564b095631f0e2a0627dea
  label: 'Database description files: platform-platform-name'
- '@id': references/database-description#publisher-id
  '@type': Passage
  locator: database_description/publisher.csv#row=2
  text: 'column: id

    description: the unique identifier of the game publisher

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 9029d782ce65bc753d9d555b44fbcac8b98dd4096014f343c3625c7cf36306a0
  passageSha256: f46f64577b182e4f64a709514394b96580d2938a5f75a116fb791720e873f678
  label: 'Database description files: publisher-id'
- '@id': references/database-description#publisher-publisher-name
  '@type': Passage
  locator: database_description/publisher.csv#row=3
  text: 'column: publisher_name

    description: the name of the publisher

    data format: text

    value description: commonsense evidence:

    The publisher is the company or organization that finances, produces, and distributes the game. The publisher can influence the development of the game by providing resources, guidance, and support to the game''s development team. The publisher can also affect the marketing and distribution of the game, as they are responsible for promoting the game and making it available to players.'
  textKind: csv-row-fields
  sourceVersion: 9029d782ce65bc753d9d555b44fbcac8b98dd4096014f343c3625c7cf36306a0
  passageSha256: a1016abd5aefd306484c37b100c51ca78f91a0c106d3bb2e9674aed6a07ba0bd
  label: 'Database description files: publisher-publisher-name'
- '@id': references/database-description#region-id
  '@type': Passage
  locator: database_description/region.csv#row=2
  text: 'column: id

    description: the unique identifier of the region

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: 33b290a99e5830571c126c7ab049e4058322c876400e1e520af471303969b9ce
  passageSha256: 619d724a4d3d634d2b8c69d07f6db8509d5e565a4e6eee93234f810323f85f67
  label: 'Database description files: region-id'
- '@id': references/database-description#region-region-name
  '@type': Passage
  locator: database_description/region.csv#row=3
  text: 'column: region_name

    description: the region name

    data format: text'
  textKind: csv-row-fields
  sourceVersion: 33b290a99e5830571c126c7ab049e4058322c876400e1e520af471303969b9ce
  passageSha256: 46c1e39f3f934c06e4cc9e45adffaea049a3a14b5cd641f2bbce864f1db1a945
  label: 'Database description files: region-region-name'
- '@id': references/database-description#region-sales-region-id
  '@type': Passage
  locator: database_description/region_sales.csv#row=2
  text: 'column: region_id

    description: the id of the region

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: dbb3b0d4a5c23312360b9b7b968deda1421ffa35a58564636bb7cc809deeb273
  passageSha256: 7128d904ac117a075e6792330d04d3c55928358bb4bde58614478a0198e96181
  label: 'Database description files: region-sales-region-id'
- '@id': references/database-description#region-sales-game-platform-id
  '@type': Passage
  locator: database_description/region_sales.csv#row=3
  text: 'column: game_platform_id

    expanded name: game platform id

    description: the id of the game platform

    data format: integer'
  textKind: csv-row-fields
  sourceVersion: dbb3b0d4a5c23312360b9b7b968deda1421ffa35a58564636bb7cc809deeb273
  passageSha256: e266614021ef260bc4ab5608d2fe847a557d7cfebb8b8bbc5e1df244cb56f51a
  label: 'Database description files: region-sales-game-platform-id'
- '@id': references/database-description#region-sales-num-sales
  '@type': Passage
  locator: database_description/region_sales.csv#row=4
  text: 'column: num_sales

    expanded name: number sales

    description: the number of sales in this region

    data format: real

    value description: commonsense evidence:

    The number of games sold in the region = num_sales * 100000.

    The game platform with higher num_sales is more popular in the region.'
  textKind: csv-row-fields
  sourceVersion: dbb3b0d4a5c23312360b9b7b968deda1421ffa35a58564636bb7cc809deeb273
  passageSha256: 9ccf6457eead2af35b697b3fc598fafb930c5fb0b2f76e10479e955b9353152a
  label: 'Database description files: region-sales-num-sales'
---

# Database description files

## game-id

Locator: `database_description/game.csv#row=2`

```text
column: id
description: the unique identifier of the game
data format: integer
```

## game-genre-id

Locator: `database_description/game.csv#row=3`

```text
column: genre_id
expanded name: genre id
description: the id of the game genre
data format: integer
value description: commonsense evidence:
If game A and game B have the same genre, the user who likes game A may also like game B.
```

## game-game-name

Locator: `database_description/game.csv#row=4`

```text
column: game_name
expanded name: game name
description: the name of the game
data format: text
```

## game-platform-id

Locator: `database_description/game_platform.csv#row=2`

```text
column: id
description: the unique identifier of the record
data format: integer
```

## game-platform-game-publisher-id

Locator: `database_description/game_platform.csv#row=3`

```text
column: game_publisher_id
expanded name: game publisher id
description: the id of the game publisher
data format: integer
```

## game-platform-platform-id

Locator: `database_description/game_platform.csv#row=4`

```text
column: platform_id
expanded name: platform id
description: the id of the platform
data format: integer
```

## game-platform-release-year

Locator: `database_description/game_platform.csv#row=5`

```text
column: release_year
expanded name: release year
description: the release year of the game
data format: integer
```

## game-publisher-id

Locator: `database_description/game_publisher.csv#row=2`

```text
column: id
description: the unique identifier of the game publisher
data format: integer
```

## game-publisher-game-id

Locator: `database_description/game_publisher.csv#row=3`

```text
column: game_id
expanded name: game id
description: the id of the game
data format: integer
```

## game-publisher-publisher-id

Locator: `database_description/game_publisher.csv#row=4`

```text
column: publisher_id
expanded name: publisher id
description: the id of the publisher
data format: integer
value description: commonsense evidence:
If game A and game B were published by the same publisher, the user who likes game A may also like game B if the user is a fan of the publisher company.
```

## genre-id

Locator: `database_description/genre.csv#row=2`

```text
column: id
description: the unique identifier of the game genre
data format: integer
```

## genre-genre-name

Locator: `database_description/genre.csv#row=3`

```text
column: genre_name
description: the game genre
data format: text
value description: commonsense evidence:
The game genre can have a significant effect on the game. The genre refers to the category or type of game, such as action, adventure, strategy, or role-playing. The genre can determine the general style and gameplay of the game, as well as the expectations of the players. The genre can also affect the audience for the game, as different genres may appeal to different groups of players.
```

## platform-id

Locator: `database_description/platform.csv#row=2`

```text
column: id
description: the unique identifier of the game platform
data format: integer
```

## platform-platform-name

Locator: `database_description/platform.csv#row=3`

```text
column: platform_name
description: the name of the platform
data format: text
value description: commonsense evidence:
The game platform, or the platform on which a game is played, can have a significant effect on the game. The platform can determine what hardware and software the game can run on, as well as the technical capabilities of the game. The platform can also affect the audience for the game, as different platforms may attract different groups of players.
```

## publisher-id

Locator: `database_description/publisher.csv#row=2`

```text
column: id
description: the unique identifier of the game publisher
data format: integer
```

## publisher-publisher-name

Locator: `database_description/publisher.csv#row=3`

```text
column: publisher_name
description: the name of the publisher
data format: text
value description: commonsense evidence:
The publisher is the company or organization that finances, produces, and distributes the game. The publisher can influence the development of the game by providing resources, guidance, and support to the game's development team. The publisher can also affect the marketing and distribution of the game, as they are responsible for promoting the game and making it available to players.
```

## region-id

Locator: `database_description/region.csv#row=2`

```text
column: id
description: the unique identifier of the region
data format: integer
```

## region-region-name

Locator: `database_description/region.csv#row=3`

```text
column: region_name
description: the region name
data format: text
```

## region-sales-region-id

Locator: `database_description/region_sales.csv#row=2`

```text
column: region_id
description: the id of the region
data format: integer
```

## region-sales-game-platform-id

Locator: `database_description/region_sales.csv#row=3`

```text
column: game_platform_id
expanded name: game platform id
description: the id of the game platform
data format: integer
```

## region-sales-num-sales

Locator: `database_description/region_sales.csv#row=4`

```text
column: num_sales
expanded name: number sales
description: the number of sales in this region
data format: real
value description: commonsense evidence:
The number of games sold in the region = num_sales * 100000.
The game platform with higher num_sales is more popular in the region.
```
