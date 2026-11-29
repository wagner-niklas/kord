---
type: reference
title: Declared MySQL schema
description: The CREATE TABLE statements of the database, read from its MySQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/movielens/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#actors
  '@type': Passage
  locator: SHOW CREATE TABLE#actors
  text: "CREATE TABLE `actors` (\n  `actorid` int NOT NULL,\n  `a_gender` text NOT NULL,\n  `a_quality` int NOT NULL,\n  PRIMARY KEY (`actorid`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 908dd4a75030a3c83e17e466653a247637dece636dc6e1df745e45b1f505ee09
  passageSha256: ff488f846f1bccdc78a43dfb98154438e1595add976fec8649819e12f4dbff57
  label: 'Declared MySQL schema: actors'
- '@id': references/database-schema#directors
  '@type': Passage
  locator: SHOW CREATE TABLE#directors
  text: "CREATE TABLE `directors` (\n  `directorid` int NOT NULL,\n  `d_quality` int NOT NULL,\n  `avg_revenue` int NOT NULL,\n  PRIMARY KEY (`directorid`),\n  KEY `d_quality` (`d_quality`),\n  KEY `avg_revenue` (`avg_revenue`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 908dd4a75030a3c83e17e466653a247637dece636dc6e1df745e45b1f505ee09
  passageSha256: d838e1d1222e361ada8969e522c4927bbed1eb1903fc4e0a19321d7694f123a9
  label: 'Declared MySQL schema: directors'
- '@id': references/database-schema#movies
  '@type': Passage
  locator: SHOW CREATE TABLE#movies
  text: "CREATE TABLE `movies` (\n  `movieid` int NOT NULL,\n  `year` int NOT NULL,\n  `isEnglish` text NOT NULL,\n  `country` text NOT NULL,\n  `runningtime` int NOT NULL,\n  PRIMARY KEY (`movieid`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 908dd4a75030a3c83e17e466653a247637dece636dc6e1df745e45b1f505ee09
  passageSha256: e06b69618f8a100d4bd3c12fceb307d7a3997100792440fa51ff44c7cbec7dda
  label: 'Declared MySQL schema: movies'
- '@id': references/database-schema#movies2actors
  '@type': Passage
  locator: SHOW CREATE TABLE#movies2actors
  text: "CREATE TABLE `movies2actors` (\n  `movieid` int NOT NULL,\n  `actorid` int NOT NULL,\n  `cast_num` int NOT NULL,\n  PRIMARY KEY (`movieid`,`actorid`),\n  KEY `fk_movies2actors_0` (`actorid`),\n  CONSTRAINT `fk_movies2actors_0` FOREIGN KEY (`actorid`) REFERENCES `actors` (`actorid`),\n  CONSTRAINT `fk_movies2actors_1` FOREIGN KEY (`movieid`) REFERENCES `movies` (`movieid`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 908dd4a75030a3c83e17e466653a247637dece636dc6e1df745e45b1f505ee09
  passageSha256: 21d79f1c0e2331fa317025b3744be37600597fbbcc50febf497d4278af7ba458
  label: 'Declared MySQL schema: movies2actors'
- '@id': references/database-schema#movies2directors
  '@type': Passage
  locator: SHOW CREATE TABLE#movies2directors
  text: "CREATE TABLE `movies2directors` (\n  `movieid` int NOT NULL,\n  `directorid` int NOT NULL,\n  `genre` text NOT NULL,\n  PRIMARY KEY (`movieid`,`directorid`),\n  KEY `fk_movies2directors_0` (`directorid`),\n  CONSTRAINT `fk_movies2directors_0` FOREIGN KEY (`directorid`) REFERENCES `directors` (`directorid`),\n  CONSTRAINT `fk_movies2directors_1` FOREIGN KEY (`movieid`) REFERENCES `movies` (`movieid`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 908dd4a75030a3c83e17e466653a247637dece636dc6e1df745e45b1f505ee09
  passageSha256: 042327b594bd0e6ee8b41514ec032729c8cfef217d41d6d42d0b860117c9467e
  label: 'Declared MySQL schema: movies2directors'
- '@id': references/database-schema#u2base
  '@type': Passage
  locator: SHOW CREATE TABLE#u2base
  text: "CREATE TABLE `u2base` (\n  `userid` int NOT NULL,\n  `movieid` int NOT NULL,\n  `rating` text NOT NULL,\n  PRIMARY KEY (`userid`,`movieid`),\n  KEY `fk_u2base_0` (`movieid`),\n  CONSTRAINT `fk_u2base_0` FOREIGN KEY (`movieid`) REFERENCES `movies` (`movieid`),\n  CONSTRAINT `fk_u2base_1` FOREIGN KEY (`userid`) REFERENCES `users` (`userid`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 908dd4a75030a3c83e17e466653a247637dece636dc6e1df745e45b1f505ee09
  passageSha256: c6a3249bf73f72e44c529ceeb874c38bb63e8fee957dc04251338842011edcd2
  label: 'Declared MySQL schema: u2base'
- '@id': references/database-schema#users
  '@type': Passage
  locator: SHOW CREATE TABLE#users
  text: "CREATE TABLE `users` (\n  `userid` int NOT NULL,\n  `age` text NOT NULL,\n  `u_gender` text NOT NULL,\n  `occupation` text NOT NULL,\n  PRIMARY KEY (`userid`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 908dd4a75030a3c83e17e466653a247637dece636dc6e1df745e45b1f505ee09
  passageSha256: fe5913e982b93f484964bc53aef51e24c28c387b9b0c9b9a5993fb75525962a5
  label: 'Declared MySQL schema: users'
---

# Declared MySQL schema

## actors

Locator: `SHOW CREATE TABLE#actors`

```text
CREATE TABLE `actors` (
  `actorid` int NOT NULL,
  `a_gender` text NOT NULL,
  `a_quality` int NOT NULL,
  PRIMARY KEY (`actorid`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## directors

Locator: `SHOW CREATE TABLE#directors`

```text
CREATE TABLE `directors` (
  `directorid` int NOT NULL,
  `d_quality` int NOT NULL,
  `avg_revenue` int NOT NULL,
  PRIMARY KEY (`directorid`),
  KEY `d_quality` (`d_quality`),
  KEY `avg_revenue` (`avg_revenue`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## movies

Locator: `SHOW CREATE TABLE#movies`

```text
CREATE TABLE `movies` (
  `movieid` int NOT NULL,
  `year` int NOT NULL,
  `isEnglish` text NOT NULL,
  `country` text NOT NULL,
  `runningtime` int NOT NULL,
  PRIMARY KEY (`movieid`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## movies2actors

Locator: `SHOW CREATE TABLE#movies2actors`

```text
CREATE TABLE `movies2actors` (
  `movieid` int NOT NULL,
  `actorid` int NOT NULL,
  `cast_num` int NOT NULL,
  PRIMARY KEY (`movieid`,`actorid`),
  KEY `fk_movies2actors_0` (`actorid`),
  CONSTRAINT `fk_movies2actors_0` FOREIGN KEY (`actorid`) REFERENCES `actors` (`actorid`),
  CONSTRAINT `fk_movies2actors_1` FOREIGN KEY (`movieid`) REFERENCES `movies` (`movieid`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## movies2directors

Locator: `SHOW CREATE TABLE#movies2directors`

```text
CREATE TABLE `movies2directors` (
  `movieid` int NOT NULL,
  `directorid` int NOT NULL,
  `genre` text NOT NULL,
  PRIMARY KEY (`movieid`,`directorid`),
  KEY `fk_movies2directors_0` (`directorid`),
  CONSTRAINT `fk_movies2directors_0` FOREIGN KEY (`directorid`) REFERENCES `directors` (`directorid`),
  CONSTRAINT `fk_movies2directors_1` FOREIGN KEY (`movieid`) REFERENCES `movies` (`movieid`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## u2base

Locator: `SHOW CREATE TABLE#u2base`

```text
CREATE TABLE `u2base` (
  `userid` int NOT NULL,
  `movieid` int NOT NULL,
  `rating` text NOT NULL,
  PRIMARY KEY (`userid`,`movieid`),
  KEY `fk_u2base_0` (`movieid`),
  CONSTRAINT `fk_u2base_0` FOREIGN KEY (`movieid`) REFERENCES `movies` (`movieid`),
  CONSTRAINT `fk_u2base_1` FOREIGN KEY (`userid`) REFERENCES `users` (`userid`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## users

Locator: `SHOW CREATE TABLE#users`

```text
CREATE TABLE `users` (
  `userid` int NOT NULL,
  `age` text NOT NULL,
  `u_gender` text NOT NULL,
  `occupation` text NOT NULL,
  PRIMARY KEY (`userid`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```
