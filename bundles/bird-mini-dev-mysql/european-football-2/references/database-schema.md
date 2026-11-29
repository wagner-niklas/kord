---
type: reference
title: Declared MySQL schema
description: The CREATE TABLE statements of the database, read from its MySQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/european-football-2/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#country
  '@type': Passage
  locator: SHOW CREATE TABLE#Country
  text: "CREATE TABLE `Country` (\n  `id` int NOT NULL AUTO_INCREMENT,\n  `name` varchar(256) DEFAULT NULL,\n  PRIMARY KEY (`id`),\n  UNIQUE KEY `name` (`name`)\n) ENGINE=InnoDB AUTO_INCREMENT=24559 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: f0e09f8165e092860d9266a15f0b1d9caa87fbca8853e7f58fe7daa2b40d263d
  passageSha256: b7192883965e65bfa165cfa2389508eac58e5825a3b76f8933963bc26569a85d
  label: 'Declared MySQL schema: country'
- '@id': references/database-schema#league
  '@type': Passage
  locator: SHOW CREATE TABLE#League
  text: "CREATE TABLE `League` (\n  `id` int NOT NULL AUTO_INCREMENT,\n  `country_id` int DEFAULT NULL,\n  `name` varchar(256) DEFAULT NULL,\n  PRIMARY KEY (`id`),\n  UNIQUE KEY `name` (`name`),\n  KEY `country_id` (`country_id`),\n  CONSTRAINT `league_ibfk_1` FOREIGN KEY (`country_id`) REFERENCES `country` (`id`)\n) ENGINE=InnoDB AUTO_INCREMENT=24559 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: f0e09f8165e092860d9266a15f0b1d9caa87fbca8853e7f58fe7daa2b40d263d
  passageSha256: b2dbae4f7a5f82a4a51cfcbf02bdb37818ef20793b7d3945f50782ef07ace3ec
  label: 'Declared MySQL schema: league'
- '@id': references/database-schema#match
  '@type': Passage
  locator: SHOW CREATE TABLE#Match
  text: "CREATE TABLE `Match` (\n  `id` int NOT NULL AUTO_INCREMENT,\n  `country_id` int DEFAULT NULL,\n  `league_id` int DEFAULT NULL,\n  `season` text,\n  `stage` int DEFAULT NULL,\n  `date` text,\n  `match_api_id` int DEFAULT NULL,\n  `home_team_api_id` int DEFAULT NULL,\n  `away_team_api_id` int DEFAULT NULL,\n  `home_team_goal` int DEFAULT NULL,\n  `away_team_goal` int DEFAULT NULL,\n  `home_player_X1` int DEFAULT NULL,\n  `home_player_X2` int DEFAULT NULL,\n  `home_player_X3` int DEFAULT NULL,\n  `home_player_X4` int DEFAULT NULL,\n  `home_player_X5` int DEFAULT NULL,\n  `home_player_X6` int DEFAULT NULL,\n  `home_player_X7` int DEFAULT NULL,\n  `home_player_X8` int DEFAULT NULL,\n  `home_player_X9` int DEFAULT NULL,\n  `home_player_X10` int DEFAULT NULL,\n  `home_player_X11` int DEFAULT NULL,\n  `away_player_X1` int DEFAULT NULL,\n  `away_player_X2` int DEFAULT NULL,\n  `away_player_X3` int DEFAULT NULL,\n  `away_player_X4` int DEFAULT NULL,\n  `away_player_X5` int DEFAULT NULL,\n  `away_player_X6` int DEFAULT NULL,\n  `away_player_X7` int DEFAULT NULL,\n  `away_player_X8` int DEFAULT NULL,\n  `away_player_X9` int DEFAULT NULL,\n  `away_player_X10` int DEFAULT NULL,\n  `away_player_X11` int DEFAULT NULL,\n  `home_player_Y1` int DEFAULT NULL,\n  `home_player_Y2` int DEFAULT NULL,\n  `home_player_Y3` int DEFAULT NULL,\n  `home_player_Y4` int DEFAULT NULL,\n  `home_player_Y5` int DEFAULT NULL,\n  `home_player_Y6` int DEFAULT NULL,\n  `home_player_Y7` int DEFAULT NULL,\n  `home_player_Y8` int DEFAULT NULL,\n  `home_player_Y9` int DEFAULT NULL,\n  `home_player_Y10` int DEFAULT NULL,\n  `home_player_Y11` int DEFAULT NULL,\n  `away_player_Y1` int DEFAULT NULL,\n  `away_player_Y2` int DEFAULT NULL,\n  `away_player_Y3` int DEFAULT NULL,\n  `away_player_Y4` int DEFAULT NULL,\n  `away_player_Y5` int DEFAULT NULL,\n  `away_player_Y6` int DEFAULT NULL,\n  `away_player_Y7` int DEFAULT NULL,\n  `away_player_Y8` int DEFAULT NULL,\n  `away_player_Y9` int DEFAULT NULL,\n  `away_player_Y10` int DEFAULT NULL,\n  `away_player_Y11` int DEFAULT NULL,\n  `home_player_1` int DEFAULT NULL,\n  `home_player_2` int DEFAULT NULL,\n  `home_player_3` int DEFAULT NULL,\n  `home_player_4` int DEFAULT NULL,\n  `home_player_5` int DEFAULT NULL,\n  `home_player_6` int DEFAULT NULL,\n  `home_player_7` int DEFAULT NULL,\n  `home_player_8` int DEFAULT NULL,\n  `home_player_9` int DEFAULT NULL,\n  `home_player_10` int DEFAULT NULL,\n  `home_player_11` int DEFAULT NULL,\n  `away_player_1` int DEFAULT NULL,\n  `away_player_2` int DEFAULT NULL,\n  `away_player_3` int DEFAULT NULL,\n  `away_player_4` int DEFAULT NULL,\n  `away_player_5` int DEFAULT NULL,\n  `away_player_6` int DEFAULT NULL,\n  `away_player_7` int DEFAULT NULL,\n  `away_player_8` int DEFAULT NULL,\n  `away_player_9` int DEFAULT NULL,\n  `away_player_10` int DEFAULT NULL,\n  `away_player_11` int DEFAULT NULL,\n  `goal` text,\n  `shoton` text,\n  `shotoff` text,\n  `foulcommit` text,\n  `card` text,\n  `cross` text,\n  `corner` text,\n  `possession` text,\n  `B365H` double DEFAULT NULL,\n  `B365D` double DEFAULT NULL,\n  `B365A` double DEFAULT NULL,\n  `BWH` double DEFAULT NULL,\n  `BWD` double DEFAULT NULL,\n  `BWA` double DEFAULT NULL,\n  `IWH` double DEFAULT NULL,\n  `IWD` double DEFAULT NULL,\n  `IWA` double DEFAULT NULL,\n  `LBH` double DEFAULT NULL,\n  `LBD` double DEFAULT NULL,\n  `LBA` double DEFAULT NULL,\n  `PSH` double DEFAULT NULL,\n  `PSD` double DEFAULT NULL,\n  `PSA` double DEFAULT NULL,\n  `WHH` double DEFAULT NULL,\n  `WHD` double DEFAULT NULL,\n  `WHA` double DEFAULT NULL,\n  `SJH` double DEFAULT NULL,\n  `SJD` double DEFAULT NULL,\n  `SJA` double DEFAULT NULL,\n  `VCH` double DEFAULT NULL,\n  `VCD` double DEFAULT NULL,\n  `VCA` double DEFAULT NULL,\n  `GBH` double DEFAULT NULL,\n  `GBD` double DEFAULT NULL,\n  `GBA` double DEFAULT NULL,\n  `BSH` double DEFAULT NULL,\n  `BSD` double DEFAULT NULL,\n  `BSA` double DEFAULT NULL,\n  PRIMARY KEY (`id`),\n  UNIQUE KEY `match_api_id` (`match_api_id`)\n) ENGINE=InnoDB AUTO_INCREMENT=25980 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: f0e09f8165e092860d9266a15f0b1d9caa87fbca8853e7f58fe7daa2b40d263d
  passageSha256: 0aef0af838884a89bf0a6037c7fb15b27b0f2ce7522abc2e1cd5ea4ab2d22ad2
  label: 'Declared MySQL schema: match'
- '@id': references/database-schema#player
  '@type': Passage
  locator: SHOW CREATE TABLE#Player
  text: "CREATE TABLE `Player` (\n  `id` int NOT NULL AUTO_INCREMENT,\n  `player_api_id` int DEFAULT NULL,\n  `player_name` text,\n  `player_fifa_api_id` int DEFAULT NULL,\n  `birthday` text,\n  `height` int DEFAULT NULL,\n  `weight` int DEFAULT NULL,\n  PRIMARY KEY (`id`),\n  UNIQUE KEY `player_api_id` (`player_api_id`),\n  UNIQUE KEY `player_fifa_api_id` (`player_fifa_api_id`)\n) ENGINE=InnoDB AUTO_INCREMENT=11076 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: f0e09f8165e092860d9266a15f0b1d9caa87fbca8853e7f58fe7daa2b40d263d
  passageSha256: 201c88ff9fe7a98b48fde0e34b60895e0039b0d525b3a47f64c6b15121a82ba5
  label: 'Declared MySQL schema: player'
- '@id': references/database-schema#player-attributes
  '@type': Passage
  locator: SHOW CREATE TABLE#Player_Attributes
  text: "CREATE TABLE `Player_Attributes` (\n  `id` int NOT NULL AUTO_INCREMENT,\n  `player_fifa_api_id` int DEFAULT NULL,\n  `player_api_id` int DEFAULT NULL,\n  `date` text,\n  `overall_rating` int DEFAULT NULL,\n  `potential` int DEFAULT NULL,\n  `preferred_foot` text,\n  `attacking_work_rate` text,\n  `defensive_work_rate` text,\n  `crossing` int DEFAULT NULL,\n  `finishing` int DEFAULT NULL,\n  `heading_accuracy` int DEFAULT NULL,\n  `short_passing` int DEFAULT NULL,\n  `volleys` int DEFAULT NULL,\n  `dribbling` int DEFAULT NULL,\n  `curve` int DEFAULT NULL,\n  `free_kick_accuracy` int DEFAULT NULL,\n  `long_passing` int DEFAULT NULL,\n  `ball_control` int DEFAULT NULL,\n  `acceleration` int DEFAULT NULL,\n  `sprint_speed` int DEFAULT NULL,\n  `agility` int DEFAULT NULL,\n  `reactions` int DEFAULT NULL,\n  `balance` int DEFAULT NULL,\n  `shot_power` int DEFAULT NULL,\n  `jumping` int DEFAULT NULL,\n  `stamina` int DEFAULT NULL,\n  `strength` int DEFAULT NULL,\n  `long_shots` int DEFAULT NULL,\n  `aggression` int DEFAULT NULL,\n  `interceptions` int DEFAULT NULL,\n  `positioning` int DEFAULT NULL,\n  `vision` int DEFAULT NULL,\n  `penalties` int DEFAULT NULL,\n  `marking` int DEFAULT NULL,\n  `standing_tackle` int DEFAULT NULL,\n  `sliding_tackle` int DEFAULT NULL,\n  `gk_diving` int DEFAULT NULL,\n  `gk_handling` int DEFAULT NULL,\n  `gk_kicking` int DEFAULT NULL,\n  `gk_positioning` int DEFAULT NULL,\n  `gk_reflexes` int DEFAULT NULL,\n  PRIMARY KEY (`id`),\n  KEY `player_fifa_api_id` (`player_fifa_api_id`),\n  KEY `player_api_id` (`player_api_id`),\n  CONSTRAINT `player_attributes_ibfk_1` FOREIGN KEY (`player_fifa_api_id`) REFERENCES `Player` (`player_fifa_api_id`),\n  CONSTRAINT `player_attributes_ibfk_2` FOREIGN KEY (`player_api_id`) REFERENCES `Player` (`player_api_id`)\n) ENGINE=InnoDB AUTO_INCREMENT=183979 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: f0e09f8165e092860d9266a15f0b1d9caa87fbca8853e7f58fe7daa2b40d263d
  passageSha256: f6c9ca15765e01c7631f900bf7f46007384c199a1e41a58384471a4710d62c1f
  label: 'Declared MySQL schema: player-attributes'
- '@id': references/database-schema#team
  '@type': Passage
  locator: SHOW CREATE TABLE#Team
  text: "CREATE TABLE `Team` (\n  `id` int NOT NULL AUTO_INCREMENT,\n  `team_api_id` int DEFAULT NULL,\n  `team_fifa_api_id` int DEFAULT NULL,\n  `team_long_name` text,\n  `team_short_name` text,\n  PRIMARY KEY (`id`),\n  UNIQUE KEY `team_api_id` (`team_api_id`),\n  UNIQUE KEY `team_fifa_api_id` (`team_fifa_api_id`)\n) ENGINE=InnoDB AUTO_INCREMENT=51607 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: f0e09f8165e092860d9266a15f0b1d9caa87fbca8853e7f58fe7daa2b40d263d
  passageSha256: 8d06336e198be4add13087f7e4ba4e819455ee6bd2b5ecbdbf6e2a0f641c2ecd
  label: 'Declared MySQL schema: team'
- '@id': references/database-schema#team-attributes
  '@type': Passage
  locator: SHOW CREATE TABLE#Team_Attributes
  text: "CREATE TABLE `Team_Attributes` (\n  `id` int NOT NULL AUTO_INCREMENT,\n  `team_fifa_api_id` int DEFAULT NULL,\n  `team_api_id` int DEFAULT NULL,\n  `date` text,\n  `buildUpPlaySpeed` int DEFAULT NULL,\n  `buildUpPlaySpeedClass` text,\n  `buildUpPlayDribbling` int DEFAULT NULL,\n  `buildUpPlayDribblingClass` text,\n  `buildUpPlayPassing` int DEFAULT NULL,\n  `buildUpPlayPassingClass` text,\n  `buildUpPlayPositioningClass` text,\n  `chanceCreationPassing` int DEFAULT NULL,\n  `chanceCreationPassingClass` text,\n  `chanceCreationCrossing` int DEFAULT NULL,\n  `chanceCreationCrossingClass` text,\n  `chanceCreationShooting` int DEFAULT NULL,\n  `chanceCreationShootingClass` text,\n  `chanceCreationPositioningClass` text,\n  `defencePressure` int DEFAULT NULL,\n  `defencePressureClass` text,\n  `defenceAggression` int DEFAULT NULL,\n  `defenceAggressionClass` text,\n  `defenceTeamWidth` int DEFAULT NULL,\n  `defenceTeamWidthClass` text,\n  `defenceDefenderLineClass` text,\n  PRIMARY KEY (`id`),\n  KEY `team_fifa_api_id` (`team_fifa_api_id`),\n  KEY `team_api_id` (`team_api_id`),\n  CONSTRAINT `team_attributes_ibfk_1` FOREIGN KEY (`team_fifa_api_id`) REFERENCES `Team` (`team_fifa_api_id`),\n  CONSTRAINT `team_attributes_ibfk_2` FOREIGN KEY (`team_api_id`) REFERENCES `Team` (`team_api_id`)\n) ENGINE=InnoDB AUTO_INCREMENT=1459 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: f0e09f8165e092860d9266a15f0b1d9caa87fbca8853e7f58fe7daa2b40d263d
  passageSha256: c7b1676dacb6beac27b3f4c9504a012f3dd66451623763133d2e45d30faba3da
  label: 'Declared MySQL schema: team-attributes'
---

# Declared MySQL schema

## country

Locator: `SHOW CREATE TABLE#Country`

```text
CREATE TABLE `Country` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(256) DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB AUTO_INCREMENT=24559 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## league

Locator: `SHOW CREATE TABLE#League`

```text
CREATE TABLE `League` (
  `id` int NOT NULL AUTO_INCREMENT,
  `country_id` int DEFAULT NULL,
  `name` varchar(256) DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`),
  KEY `country_id` (`country_id`),
  CONSTRAINT `league_ibfk_1` FOREIGN KEY (`country_id`) REFERENCES `country` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=24559 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## match

Locator: `SHOW CREATE TABLE#Match`

```text
CREATE TABLE `Match` (
  `id` int NOT NULL AUTO_INCREMENT,
  `country_id` int DEFAULT NULL,
  `league_id` int DEFAULT NULL,
  `season` text,
  `stage` int DEFAULT NULL,
  `date` text,
  `match_api_id` int DEFAULT NULL,
  `home_team_api_id` int DEFAULT NULL,
  `away_team_api_id` int DEFAULT NULL,
  `home_team_goal` int DEFAULT NULL,
  `away_team_goal` int DEFAULT NULL,
  `home_player_X1` int DEFAULT NULL,
  `home_player_X2` int DEFAULT NULL,
  `home_player_X3` int DEFAULT NULL,
  `home_player_X4` int DEFAULT NULL,
  `home_player_X5` int DEFAULT NULL,
  `home_player_X6` int DEFAULT NULL,
  `home_player_X7` int DEFAULT NULL,
  `home_player_X8` int DEFAULT NULL,
  `home_player_X9` int DEFAULT NULL,
  `home_player_X10` int DEFAULT NULL,
  `home_player_X11` int DEFAULT NULL,
  `away_player_X1` int DEFAULT NULL,
  `away_player_X2` int DEFAULT NULL,
  `away_player_X3` int DEFAULT NULL,
  `away_player_X4` int DEFAULT NULL,
  `away_player_X5` int DEFAULT NULL,
  `away_player_X6` int DEFAULT NULL,
  `away_player_X7` int DEFAULT NULL,
  `away_player_X8` int DEFAULT NULL,
  `away_player_X9` int DEFAULT NULL,
  `away_player_X10` int DEFAULT NULL,
  `away_player_X11` int DEFAULT NULL,
  `home_player_Y1` int DEFAULT NULL,
  `home_player_Y2` int DEFAULT NULL,
  `home_player_Y3` int DEFAULT NULL,
  `home_player_Y4` int DEFAULT NULL,
  `home_player_Y5` int DEFAULT NULL,
  `home_player_Y6` int DEFAULT NULL,
  `home_player_Y7` int DEFAULT NULL,
  `home_player_Y8` int DEFAULT NULL,
  `home_player_Y9` int DEFAULT NULL,
  `home_player_Y10` int DEFAULT NULL,
  `home_player_Y11` int DEFAULT NULL,
  `away_player_Y1` int DEFAULT NULL,
  `away_player_Y2` int DEFAULT NULL,
  `away_player_Y3` int DEFAULT NULL,
  `away_player_Y4` int DEFAULT NULL,
  `away_player_Y5` int DEFAULT NULL,
  `away_player_Y6` int DEFAULT NULL,
  `away_player_Y7` int DEFAULT NULL,
  `away_player_Y8` int DEFAULT NULL,
  `away_player_Y9` int DEFAULT NULL,
  `away_player_Y10` int DEFAULT NULL,
  `away_player_Y11` int DEFAULT NULL,
  `home_player_1` int DEFAULT NULL,
  `home_player_2` int DEFAULT NULL,
  `home_player_3` int DEFAULT NULL,
  `home_player_4` int DEFAULT NULL,
  `home_player_5` int DEFAULT NULL,
  `home_player_6` int DEFAULT NULL,
  `home_player_7` int DEFAULT NULL,
  `home_player_8` int DEFAULT NULL,
  `home_player_9` int DEFAULT NULL,
  `home_player_10` int DEFAULT NULL,
  `home_player_11` int DEFAULT NULL,
  `away_player_1` int DEFAULT NULL,
  `away_player_2` int DEFAULT NULL,
  `away_player_3` int DEFAULT NULL,
  `away_player_4` int DEFAULT NULL,
  `away_player_5` int DEFAULT NULL,
  `away_player_6` int DEFAULT NULL,
  `away_player_7` int DEFAULT NULL,
  `away_player_8` int DEFAULT NULL,
  `away_player_9` int DEFAULT NULL,
  `away_player_10` int DEFAULT NULL,
  `away_player_11` int DEFAULT NULL,
  `goal` text,
  `shoton` text,
  `shotoff` text,
  `foulcommit` text,
  `card` text,
  `cross` text,
  `corner` text,
  `possession` text,
  `B365H` double DEFAULT NULL,
  `B365D` double DEFAULT NULL,
  `B365A` double DEFAULT NULL,
  `BWH` double DEFAULT NULL,
  `BWD` double DEFAULT NULL,
  `BWA` double DEFAULT NULL,
  `IWH` double DEFAULT NULL,
  `IWD` double DEFAULT NULL,
  `IWA` double DEFAULT NULL,
  `LBH` double DEFAULT NULL,
  `LBD` double DEFAULT NULL,
  `LBA` double DEFAULT NULL,
  `PSH` double DEFAULT NULL,
  `PSD` double DEFAULT NULL,
  `PSA` double DEFAULT NULL,
  `WHH` double DEFAULT NULL,
  `WHD` double DEFAULT NULL,
  `WHA` double DEFAULT NULL,
  `SJH` double DEFAULT NULL,
  `SJD` double DEFAULT NULL,
  `SJA` double DEFAULT NULL,
  `VCH` double DEFAULT NULL,
  `VCD` double DEFAULT NULL,
  `VCA` double DEFAULT NULL,
  `GBH` double DEFAULT NULL,
  `GBD` double DEFAULT NULL,
  `GBA` double DEFAULT NULL,
  `BSH` double DEFAULT NULL,
  `BSD` double DEFAULT NULL,
  `BSA` double DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `match_api_id` (`match_api_id`)
) ENGINE=InnoDB AUTO_INCREMENT=25980 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## player

Locator: `SHOW CREATE TABLE#Player`

```text
CREATE TABLE `Player` (
  `id` int NOT NULL AUTO_INCREMENT,
  `player_api_id` int DEFAULT NULL,
  `player_name` text,
  `player_fifa_api_id` int DEFAULT NULL,
  `birthday` text,
  `height` int DEFAULT NULL,
  `weight` int DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `player_api_id` (`player_api_id`),
  UNIQUE KEY `player_fifa_api_id` (`player_fifa_api_id`)
) ENGINE=InnoDB AUTO_INCREMENT=11076 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## player-attributes

Locator: `SHOW CREATE TABLE#Player_Attributes`

```text
CREATE TABLE `Player_Attributes` (
  `id` int NOT NULL AUTO_INCREMENT,
  `player_fifa_api_id` int DEFAULT NULL,
  `player_api_id` int DEFAULT NULL,
  `date` text,
  `overall_rating` int DEFAULT NULL,
  `potential` int DEFAULT NULL,
  `preferred_foot` text,
  `attacking_work_rate` text,
  `defensive_work_rate` text,
  `crossing` int DEFAULT NULL,
  `finishing` int DEFAULT NULL,
  `heading_accuracy` int DEFAULT NULL,
  `short_passing` int DEFAULT NULL,
  `volleys` int DEFAULT NULL,
  `dribbling` int DEFAULT NULL,
  `curve` int DEFAULT NULL,
  `free_kick_accuracy` int DEFAULT NULL,
  `long_passing` int DEFAULT NULL,
  `ball_control` int DEFAULT NULL,
  `acceleration` int DEFAULT NULL,
  `sprint_speed` int DEFAULT NULL,
  `agility` int DEFAULT NULL,
  `reactions` int DEFAULT NULL,
  `balance` int DEFAULT NULL,
  `shot_power` int DEFAULT NULL,
  `jumping` int DEFAULT NULL,
  `stamina` int DEFAULT NULL,
  `strength` int DEFAULT NULL,
  `long_shots` int DEFAULT NULL,
  `aggression` int DEFAULT NULL,
  `interceptions` int DEFAULT NULL,
  `positioning` int DEFAULT NULL,
  `vision` int DEFAULT NULL,
  `penalties` int DEFAULT NULL,
  `marking` int DEFAULT NULL,
  `standing_tackle` int DEFAULT NULL,
  `sliding_tackle` int DEFAULT NULL,
  `gk_diving` int DEFAULT NULL,
  `gk_handling` int DEFAULT NULL,
  `gk_kicking` int DEFAULT NULL,
  `gk_positioning` int DEFAULT NULL,
  `gk_reflexes` int DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `player_fifa_api_id` (`player_fifa_api_id`),
  KEY `player_api_id` (`player_api_id`),
  CONSTRAINT `player_attributes_ibfk_1` FOREIGN KEY (`player_fifa_api_id`) REFERENCES `Player` (`player_fifa_api_id`),
  CONSTRAINT `player_attributes_ibfk_2` FOREIGN KEY (`player_api_id`) REFERENCES `Player` (`player_api_id`)
) ENGINE=InnoDB AUTO_INCREMENT=183979 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## team

Locator: `SHOW CREATE TABLE#Team`

```text
CREATE TABLE `Team` (
  `id` int NOT NULL AUTO_INCREMENT,
  `team_api_id` int DEFAULT NULL,
  `team_fifa_api_id` int DEFAULT NULL,
  `team_long_name` text,
  `team_short_name` text,
  PRIMARY KEY (`id`),
  UNIQUE KEY `team_api_id` (`team_api_id`),
  UNIQUE KEY `team_fifa_api_id` (`team_fifa_api_id`)
) ENGINE=InnoDB AUTO_INCREMENT=51607 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## team-attributes

Locator: `SHOW CREATE TABLE#Team_Attributes`

```text
CREATE TABLE `Team_Attributes` (
  `id` int NOT NULL AUTO_INCREMENT,
  `team_fifa_api_id` int DEFAULT NULL,
  `team_api_id` int DEFAULT NULL,
  `date` text,
  `buildUpPlaySpeed` int DEFAULT NULL,
  `buildUpPlaySpeedClass` text,
  `buildUpPlayDribbling` int DEFAULT NULL,
  `buildUpPlayDribblingClass` text,
  `buildUpPlayPassing` int DEFAULT NULL,
  `buildUpPlayPassingClass` text,
  `buildUpPlayPositioningClass` text,
  `chanceCreationPassing` int DEFAULT NULL,
  `chanceCreationPassingClass` text,
  `chanceCreationCrossing` int DEFAULT NULL,
  `chanceCreationCrossingClass` text,
  `chanceCreationShooting` int DEFAULT NULL,
  `chanceCreationShootingClass` text,
  `chanceCreationPositioningClass` text,
  `defencePressure` int DEFAULT NULL,
  `defencePressureClass` text,
  `defenceAggression` int DEFAULT NULL,
  `defenceAggressionClass` text,
  `defenceTeamWidth` int DEFAULT NULL,
  `defenceTeamWidthClass` text,
  `defenceDefenderLineClass` text,
  PRIMARY KEY (`id`),
  KEY `team_fifa_api_id` (`team_fifa_api_id`),
  KEY `team_api_id` (`team_api_id`),
  CONSTRAINT `team_attributes_ibfk_1` FOREIGN KEY (`team_fifa_api_id`) REFERENCES `Team` (`team_fifa_api_id`),
  CONSTRAINT `team_attributes_ibfk_2` FOREIGN KEY (`team_api_id`) REFERENCES `Team` (`team_api_id`)
) ENGINE=InnoDB AUTO_INCREMENT=1459 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```
