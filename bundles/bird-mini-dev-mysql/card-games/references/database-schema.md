---
type: reference
title: Declared MySQL schema
description: The CREATE TABLE statements of the database, read from its MySQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/card-games/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#cards
  '@type': Passage
  locator: SHOW CREATE TABLE#cards
  text: "CREATE TABLE `cards` (\n  `id` int NOT NULL AUTO_INCREMENT,\n  `artist` text,\n  `asciiName` text,\n  `availability` text,\n  `borderColor` text,\n  `cardKingdomFoilId` text,\n  `cardKingdomId` text,\n  `colorIdentity` text,\n  `colorIndicator` text,\n  `colors` text,\n  `convertedManaCost` double DEFAULT NULL,\n  `duelDeck` text,\n  `edhrecRank` int DEFAULT NULL,\n  `faceConvertedManaCost` double DEFAULT NULL,\n  `faceName` text,\n  `flavorName` text,\n  `flavorText` text,\n  `frameEffects` text,\n  `frameVersion` text,\n  `hand` text,\n  `hasAlternativeDeckLimit` int NOT NULL DEFAULT '0',\n  `hasContentWarning` int NOT NULL DEFAULT '0',\n  `hasFoil` int NOT NULL DEFAULT '0',\n  `hasNonFoil` int NOT NULL DEFAULT '0',\n  `isAlternative` int NOT NULL DEFAULT '0',\n  `isFullArt` int NOT NULL DEFAULT '0',\n  `isOnlineOnly` int NOT NULL DEFAULT '0',\n  `isOversized` int NOT NULL DEFAULT '0',\n  `isPromo` int NOT NULL DEFAULT '0',\n  `isReprint` int NOT NULL DEFAULT '0',\n  `isReserved` int NOT NULL DEFAULT '0',\n  `isStarter` int NOT NULL DEFAULT '0',\n  `isStorySpotlight` int NOT NULL DEFAULT '0',\n  `isTextless` int NOT NULL DEFAULT '0',\n  `isTimeshifted` int NOT NULL DEFAULT '0',\n  `keywords` text,\n  `layout` text,\n  `leadershipSkills` text,\n  `life` text,\n  `loyalty` text,\n  `manaCost` text,\n  `mcmId` text,\n  `mcmMetaId` text,\n  `mtgArenaId` text,\n  `mtgjsonV4Id` text,\n  `mtgoFoilId` text,\n  `mtgoId` text,\n  `multiverseId` text,\n  `name` text,\n  `number` text,\n  `originalReleaseDate` text,\n  `originalText` text,\n  `originalType` text,\n  `otherFaceIds` text,\n  `power` text,\n  `printings` text,\n  `promoTypes` text,\n  `purchaseUrls` text,\n  `rarity` text,\n  `scryfallId` text,\n  `scryfallIllustrationId` text,\n  `scryfallOracleId` text,\n  `setCode` text,\n  `side` text,\n  `subtypes` text,\n  `supertypes` text,\n  `tcgplayerProductId` text,\n  `text` text,\n  `toughness` text,\n  `type` text,\n  `types` text,\n  `uuid` varchar(256) NOT NULL,\n  `variations` text,\n  `watermark` text,\n  PRIMARY KEY (`id`),\n  UNIQUE KEY `uuid` (`uuid`)\n) ENGINE=InnoDB AUTO_INCREMENT=56833 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 08f7eb4f9d0b44b764539f07ac22029143326fa42960fb66208eb9e0bccad080
  passageSha256: f4ee94a010b784ffc67dbf8989141b08b61ad5c49f25ea7834f19998da1ccf00
  label: 'Declared MySQL schema: cards'
- '@id': references/database-schema#foreign-data
  '@type': Passage
  locator: SHOW CREATE TABLE#foreign_data
  text: "CREATE TABLE `foreign_data` (\n  `id` int NOT NULL AUTO_INCREMENT,\n  `flavorText` text,\n  `language` text,\n  `multiverseid` int DEFAULT NULL,\n  `name` text,\n  `text` text,\n  `type` text,\n  `uuid` varchar(256) DEFAULT NULL,\n  PRIMARY KEY (`id`)\n) ENGINE=InnoDB AUTO_INCREMENT=229206 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 08f7eb4f9d0b44b764539f07ac22029143326fa42960fb66208eb9e0bccad080
  passageSha256: 5213ccec3d53113ca382f3b9f539c32bbfb98d85148f929888121378d470a234
  label: 'Declared MySQL schema: foreign-data'
- '@id': references/database-schema#legalities
  '@type': Passage
  locator: SHOW CREATE TABLE#legalities
  text: "CREATE TABLE `legalities` (\n  `id` int NOT NULL AUTO_INCREMENT,\n  `format` text,\n  `status` text,\n  `uuid` varchar(256) DEFAULT NULL,\n  PRIMARY KEY (`id`)\n) ENGINE=InnoDB AUTO_INCREMENT=427908 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 08f7eb4f9d0b44b764539f07ac22029143326fa42960fb66208eb9e0bccad080
  passageSha256: bd124d20717ad0160460355983afb44592fad559caad81062bd495494a4d2978
  label: 'Declared MySQL schema: legalities'
- '@id': references/database-schema#rulings
  '@type': Passage
  locator: SHOW CREATE TABLE#rulings
  text: "CREATE TABLE `rulings` (\n  `id` int NOT NULL AUTO_INCREMENT,\n  `date` date DEFAULT NULL,\n  `text` text,\n  `uuid` varchar(256) DEFAULT NULL,\n  PRIMARY KEY (`id`)\n) ENGINE=InnoDB AUTO_INCREMENT=87770 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 08f7eb4f9d0b44b764539f07ac22029143326fa42960fb66208eb9e0bccad080
  passageSha256: 33558424fadca9241529ee4245bf06b457385d2e635adeb21cea98cf45f4ba5a
  label: 'Declared MySQL schema: rulings'
- '@id': references/database-schema#set-translations
  '@type': Passage
  locator: SHOW CREATE TABLE#set_translations
  text: "CREATE TABLE `set_translations` (\n  `id` int NOT NULL AUTO_INCREMENT,\n  `language` text,\n  `setCode` text,\n  `translation` text,\n  PRIMARY KEY (`id`)\n) ENGINE=InnoDB AUTO_INCREMENT=1211 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 08f7eb4f9d0b44b764539f07ac22029143326fa42960fb66208eb9e0bccad080
  passageSha256: b9901eb03d1045e9252f42d1d8d4fca89ff840c52a89a8bca292c3912ffb1f1c
  label: 'Declared MySQL schema: set-translations'
- '@id': references/database-schema#sets
  '@type': Passage
  locator: SHOW CREATE TABLE#sets
  text: "CREATE TABLE `sets` (\n  `id` int NOT NULL AUTO_INCREMENT,\n  `baseSetSize` int DEFAULT NULL,\n  `block` text,\n  `booster` text,\n  `code` varchar(256) NOT NULL,\n  `isFoilOnly` int NOT NULL DEFAULT '0',\n  `isForeignOnly` int NOT NULL DEFAULT '0',\n  `isNonFoilOnly` int NOT NULL DEFAULT '0',\n  `isOnlineOnly` int NOT NULL DEFAULT '0',\n  `isPartialPreview` int NOT NULL DEFAULT '0',\n  `keyruneCode` text,\n  `mcmId` int DEFAULT NULL,\n  `mcmIdExtras` int DEFAULT NULL,\n  `mcmName` text,\n  `mtgoCode` text,\n  `name` text,\n  `parentCode` text,\n  `releaseDate` date DEFAULT NULL,\n  `tcgplayerGroupId` int DEFAULT NULL,\n  `totalSetSize` int DEFAULT NULL,\n  `type` text,\n  PRIMARY KEY (`id`),\n  UNIQUE KEY `code` (`code`)\n) ENGINE=InnoDB AUTO_INCREMENT=552 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 08f7eb4f9d0b44b764539f07ac22029143326fa42960fb66208eb9e0bccad080
  passageSha256: 73a5ab3399d1bdb620a2f758995baffe94262c4dff86065e56b5759a037968b9
  label: 'Declared MySQL schema: sets'
---

# Declared MySQL schema

## cards

Locator: `SHOW CREATE TABLE#cards`

```text
CREATE TABLE `cards` (
  `id` int NOT NULL AUTO_INCREMENT,
  `artist` text,
  `asciiName` text,
  `availability` text,
  `borderColor` text,
  `cardKingdomFoilId` text,
  `cardKingdomId` text,
  `colorIdentity` text,
  `colorIndicator` text,
  `colors` text,
  `convertedManaCost` double DEFAULT NULL,
  `duelDeck` text,
  `edhrecRank` int DEFAULT NULL,
  `faceConvertedManaCost` double DEFAULT NULL,
  `faceName` text,
  `flavorName` text,
  `flavorText` text,
  `frameEffects` text,
  `frameVersion` text,
  `hand` text,
  `hasAlternativeDeckLimit` int NOT NULL DEFAULT '0',
  `hasContentWarning` int NOT NULL DEFAULT '0',
  `hasFoil` int NOT NULL DEFAULT '0',
  `hasNonFoil` int NOT NULL DEFAULT '0',
  `isAlternative` int NOT NULL DEFAULT '0',
  `isFullArt` int NOT NULL DEFAULT '0',
  `isOnlineOnly` int NOT NULL DEFAULT '0',
  `isOversized` int NOT NULL DEFAULT '0',
  `isPromo` int NOT NULL DEFAULT '0',
  `isReprint` int NOT NULL DEFAULT '0',
  `isReserved` int NOT NULL DEFAULT '0',
  `isStarter` int NOT NULL DEFAULT '0',
  `isStorySpotlight` int NOT NULL DEFAULT '0',
  `isTextless` int NOT NULL DEFAULT '0',
  `isTimeshifted` int NOT NULL DEFAULT '0',
  `keywords` text,
  `layout` text,
  `leadershipSkills` text,
  `life` text,
  `loyalty` text,
  `manaCost` text,
  `mcmId` text,
  `mcmMetaId` text,
  `mtgArenaId` text,
  `mtgjsonV4Id` text,
  `mtgoFoilId` text,
  `mtgoId` text,
  `multiverseId` text,
  `name` text,
  `number` text,
  `originalReleaseDate` text,
  `originalText` text,
  `originalType` text,
  `otherFaceIds` text,
  `power` text,
  `printings` text,
  `promoTypes` text,
  `purchaseUrls` text,
  `rarity` text,
  `scryfallId` text,
  `scryfallIllustrationId` text,
  `scryfallOracleId` text,
  `setCode` text,
  `side` text,
  `subtypes` text,
  `supertypes` text,
  `tcgplayerProductId` text,
  `text` text,
  `toughness` text,
  `type` text,
  `types` text,
  `uuid` varchar(256) NOT NULL,
  `variations` text,
  `watermark` text,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uuid` (`uuid`)
) ENGINE=InnoDB AUTO_INCREMENT=56833 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## foreign-data

Locator: `SHOW CREATE TABLE#foreign_data`

```text
CREATE TABLE `foreign_data` (
  `id` int NOT NULL AUTO_INCREMENT,
  `flavorText` text,
  `language` text,
  `multiverseid` int DEFAULT NULL,
  `name` text,
  `text` text,
  `type` text,
  `uuid` varchar(256) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=229206 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## legalities

Locator: `SHOW CREATE TABLE#legalities`

```text
CREATE TABLE `legalities` (
  `id` int NOT NULL AUTO_INCREMENT,
  `format` text,
  `status` text,
  `uuid` varchar(256) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=427908 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## rulings

Locator: `SHOW CREATE TABLE#rulings`

```text
CREATE TABLE `rulings` (
  `id` int NOT NULL AUTO_INCREMENT,
  `date` date DEFAULT NULL,
  `text` text,
  `uuid` varchar(256) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=87770 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## set-translations

Locator: `SHOW CREATE TABLE#set_translations`

```text
CREATE TABLE `set_translations` (
  `id` int NOT NULL AUTO_INCREMENT,
  `language` text,
  `setCode` text,
  `translation` text,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=1211 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## sets

Locator: `SHOW CREATE TABLE#sets`

```text
CREATE TABLE `sets` (
  `id` int NOT NULL AUTO_INCREMENT,
  `baseSetSize` int DEFAULT NULL,
  `block` text,
  `booster` text,
  `code` varchar(256) NOT NULL,
  `isFoilOnly` int NOT NULL DEFAULT '0',
  `isForeignOnly` int NOT NULL DEFAULT '0',
  `isNonFoilOnly` int NOT NULL DEFAULT '0',
  `isOnlineOnly` int NOT NULL DEFAULT '0',
  `isPartialPreview` int NOT NULL DEFAULT '0',
  `keyruneCode` text,
  `mcmId` int DEFAULT NULL,
  `mcmIdExtras` int DEFAULT NULL,
  `mcmName` text,
  `mtgoCode` text,
  `name` text,
  `parentCode` text,
  `releaseDate` date DEFAULT NULL,
  `tcgplayerGroupId` int DEFAULT NULL,
  `totalSetSize` int DEFAULT NULL,
  `type` text,
  PRIMARY KEY (`id`),
  UNIQUE KEY `code` (`code`)
) ENGINE=InnoDB AUTO_INCREMENT=552 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```
