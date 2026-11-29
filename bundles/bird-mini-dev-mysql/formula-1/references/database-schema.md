---
type: reference
title: Declared MySQL schema
description: The CREATE TABLE statements of the database, read from its MySQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/formula-1/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#circuits
  '@type': Passage
  locator: SHOW CREATE TABLE#circuits
  text: "CREATE TABLE `circuits` (\n  `circuitId` int NOT NULL AUTO_INCREMENT,\n  `circuitRef` varchar(256) NOT NULL DEFAULT '',\n  `name` varchar(256) NOT NULL DEFAULT '',\n  `location` text,\n  `country` text,\n  `lat` double DEFAULT NULL,\n  `lng` double DEFAULT NULL,\n  `alt` int DEFAULT NULL,\n  `url` varchar(256) NOT NULL DEFAULT '',\n  PRIMARY KEY (`circuitId`),\n  UNIQUE KEY `url` (`url`)\n) ENGINE=InnoDB AUTO_INCREMENT=74 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 103617f7cbcc671761be3b25a067f9c9d15fd0052fe05d2ea29abbea2c522810
  passageSha256: 902032ac0e869a700f3cbd9fa5eb2157c9b2012b03d255dc02adf9ee645d066f
  label: 'Declared MySQL schema: circuits'
- '@id': references/database-schema#constructorresults
  '@type': Passage
  locator: SHOW CREATE TABLE#constructorResults
  text: "CREATE TABLE `constructorResults` (\n  `constructorResultsId` int NOT NULL AUTO_INCREMENT,\n  `raceId` int NOT NULL DEFAULT '0',\n  `constructorId` int NOT NULL DEFAULT '0',\n  `points` double DEFAULT NULL,\n  `status` text,\n  PRIMARY KEY (`constructorResultsId`),\n  KEY `raceId` (`raceId`),\n  KEY `constructorId` (`constructorId`),\n  CONSTRAINT `constructorresults_ibfk_1` FOREIGN KEY (`raceId`) REFERENCES `races` (`raceId`),\n  CONSTRAINT `constructorresults_ibfk_2` FOREIGN KEY (`constructorId`) REFERENCES `constructors` (`constructorId`)\n) ENGINE=InnoDB AUTO_INCREMENT=15580 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 103617f7cbcc671761be3b25a067f9c9d15fd0052fe05d2ea29abbea2c522810
  passageSha256: f6b7c8b390ffae68d054f1087df6462fa633fd40a3544c244202ef78d3c0fcdc
  label: 'Declared MySQL schema: constructorresults'
- '@id': references/database-schema#constructorstandings
  '@type': Passage
  locator: SHOW CREATE TABLE#constructorStandings
  text: "CREATE TABLE `constructorStandings` (\n  `constructorStandingsId` int NOT NULL AUTO_INCREMENT,\n  `raceId` int NOT NULL DEFAULT '0',\n  `constructorId` int NOT NULL DEFAULT '0',\n  `points` double NOT NULL DEFAULT '0',\n  `position` int DEFAULT NULL,\n  `positionText` text,\n  `wins` int NOT NULL DEFAULT '0',\n  PRIMARY KEY (`constructorStandingsId`),\n  KEY `raceId` (`raceId`),\n  KEY `constructorId` (`constructorId`),\n  CONSTRAINT `constructorstandings_ibfk_1` FOREIGN KEY (`raceId`) REFERENCES `races` (`raceId`),\n  CONSTRAINT `constructorstandings_ibfk_2` FOREIGN KEY (`constructorId`) REFERENCES `constructors` (`constructorId`)\n) ENGINE=InnoDB AUTO_INCREMENT=26873 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 103617f7cbcc671761be3b25a067f9c9d15fd0052fe05d2ea29abbea2c522810
  passageSha256: 6707272917ef75dc3fd3382e4f26ed34b8aa7ba81e0065fb2619f4f9a6fb74d5
  label: 'Declared MySQL schema: constructorstandings'
- '@id': references/database-schema#constructors
  '@type': Passage
  locator: SHOW CREATE TABLE#constructors
  text: "CREATE TABLE `constructors` (\n  `constructorId` int NOT NULL AUTO_INCREMENT,\n  `constructorRef` varchar(256) NOT NULL DEFAULT '',\n  `name` varchar(256) NOT NULL DEFAULT '',\n  `nationality` varchar(256) DEFAULT NULL,\n  `url` varchar(256) NOT NULL DEFAULT '',\n  PRIMARY KEY (`constructorId`),\n  UNIQUE KEY `name` (`name`)\n) ENGINE=InnoDB AUTO_INCREMENT=211 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 103617f7cbcc671761be3b25a067f9c9d15fd0052fe05d2ea29abbea2c522810
  passageSha256: c80dac9a0949be6856d50c87f2cb7bfc4aa4e9bc24fef6cced2ff755c98d533f
  label: 'Declared MySQL schema: constructors'
- '@id': references/database-schema#driverstandings
  '@type': Passage
  locator: SHOW CREATE TABLE#driverStandings
  text: "CREATE TABLE `driverStandings` (\n  `driverStandingsId` int NOT NULL AUTO_INCREMENT,\n  `raceId` int NOT NULL DEFAULT '0',\n  `driverId` int NOT NULL DEFAULT '0',\n  `points` double NOT NULL DEFAULT '0',\n  `position` int DEFAULT NULL,\n  `positionText` text,\n  `wins` int NOT NULL DEFAULT '0',\n  PRIMARY KEY (`driverStandingsId`),\n  KEY `raceId` (`raceId`),\n  KEY `driverId` (`driverId`),\n  CONSTRAINT `driverstandings_ibfk_1` FOREIGN KEY (`raceId`) REFERENCES `races` (`raceId`),\n  CONSTRAINT `driverstandings_ibfk_2` FOREIGN KEY (`driverId`) REFERENCES `drivers` (`driverId`)\n) ENGINE=InnoDB AUTO_INCREMENT=68461 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 103617f7cbcc671761be3b25a067f9c9d15fd0052fe05d2ea29abbea2c522810
  passageSha256: fcda545671fe90836649ef5955f7b264a782c888aab3634970e1e5c061c7c827
  label: 'Declared MySQL schema: driverstandings'
- '@id': references/database-schema#drivers
  '@type': Passage
  locator: SHOW CREATE TABLE#drivers
  text: "CREATE TABLE `drivers` (\n  `driverId` int NOT NULL AUTO_INCREMENT,\n  `driverRef` varchar(256) NOT NULL DEFAULT '',\n  `number` int DEFAULT NULL,\n  `code` text,\n  `forename` varchar(256) NOT NULL DEFAULT '',\n  `surname` varchar(256) NOT NULL DEFAULT '',\n  `dob` date DEFAULT NULL,\n  `nationality` text,\n  `url` varchar(256) NOT NULL DEFAULT '',\n  PRIMARY KEY (`driverId`),\n  UNIQUE KEY `url` (`url`)\n) ENGINE=InnoDB AUTO_INCREMENT=842 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 103617f7cbcc671761be3b25a067f9c9d15fd0052fe05d2ea29abbea2c522810
  passageSha256: 74bc3a97ea90c1d275f6a6dce0bceb8cdf3d0fe5272b33e05460887915e036b9
  label: 'Declared MySQL schema: drivers'
- '@id': references/database-schema#laptimes
  '@type': Passage
  locator: SHOW CREATE TABLE#lapTimes
  text: "CREATE TABLE `lapTimes` (\n  `raceId` int NOT NULL,\n  `driverId` int NOT NULL,\n  `lap` int NOT NULL,\n  `position` int DEFAULT NULL,\n  `time` text,\n  `milliseconds` int DEFAULT NULL,\n  PRIMARY KEY (`raceId`,`driverId`,`lap`),\n  KEY `driverId` (`driverId`),\n  CONSTRAINT `laptimes_ibfk_1` FOREIGN KEY (`raceId`) REFERENCES `races` (`raceId`),\n  CONSTRAINT `laptimes_ibfk_2` FOREIGN KEY (`driverId`) REFERENCES `drivers` (`driverId`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 103617f7cbcc671761be3b25a067f9c9d15fd0052fe05d2ea29abbea2c522810
  passageSha256: c3b06028bb7c14e8adda4f68b9a8c186cdb52bea82bf5740dcea4a4406a7c54d
  label: 'Declared MySQL schema: laptimes'
- '@id': references/database-schema#pitstops
  '@type': Passage
  locator: SHOW CREATE TABLE#pitStops
  text: "CREATE TABLE `pitStops` (\n  `raceId` int NOT NULL,\n  `driverId` int NOT NULL,\n  `stop` int NOT NULL,\n  `lap` int NOT NULL,\n  `time` text NOT NULL,\n  `duration` text,\n  `milliseconds` int DEFAULT NULL,\n  PRIMARY KEY (`raceId`,`driverId`,`stop`),\n  KEY `driverId` (`driverId`),\n  CONSTRAINT `pitstops_ibfk_1` FOREIGN KEY (`raceId`) REFERENCES `races` (`raceId`),\n  CONSTRAINT `pitstops_ibfk_2` FOREIGN KEY (`driverId`) REFERENCES `drivers` (`driverId`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 103617f7cbcc671761be3b25a067f9c9d15fd0052fe05d2ea29abbea2c522810
  passageSha256: cebdef1c154897847de62c30664accd32389dfa1866029385404fead056c2faf
  label: 'Declared MySQL schema: pitstops'
- '@id': references/database-schema#qualifying
  '@type': Passage
  locator: SHOW CREATE TABLE#qualifying
  text: "CREATE TABLE `qualifying` (\n  `qualifyId` int NOT NULL AUTO_INCREMENT,\n  `raceId` int NOT NULL DEFAULT '0',\n  `driverId` int NOT NULL DEFAULT '0',\n  `constructorId` int NOT NULL DEFAULT '0',\n  `number` int NOT NULL DEFAULT '0',\n  `position` int DEFAULT NULL,\n  `q1` text,\n  `q2` text,\n  `q3` text,\n  PRIMARY KEY (`qualifyId`),\n  KEY `raceId` (`raceId`),\n  KEY `driverId` (`driverId`),\n  KEY `constructorId` (`constructorId`),\n  CONSTRAINT `qualifying_ibfk_1` FOREIGN KEY (`raceId`) REFERENCES `races` (`raceId`),\n  CONSTRAINT `qualifying_ibfk_2` FOREIGN KEY (`driverId`) REFERENCES `drivers` (`driverId`),\n  CONSTRAINT `qualifying_ibfk_3` FOREIGN KEY (`constructorId`) REFERENCES `constructors` (`constructorId`)\n) ENGINE=InnoDB AUTO_INCREMENT=7420 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 103617f7cbcc671761be3b25a067f9c9d15fd0052fe05d2ea29abbea2c522810
  passageSha256: 344d8231a15873b42f23c2325f35ba043a667df0eafa738fa4c325fe280ca6c7
  label: 'Declared MySQL schema: qualifying'
- '@id': references/database-schema#races
  '@type': Passage
  locator: SHOW CREATE TABLE#races
  text: "CREATE TABLE `races` (\n  `raceId` int NOT NULL AUTO_INCREMENT,\n  `year` int NOT NULL DEFAULT '0',\n  `round` int NOT NULL DEFAULT '0',\n  `circuitId` int NOT NULL DEFAULT '0',\n  `name` varchar(256) NOT NULL DEFAULT '',\n  `date` date NOT NULL,\n  `time` text,\n  `url` varchar(256) DEFAULT NULL,\n  PRIMARY KEY (`raceId`),\n  UNIQUE KEY `url` (`url`),\n  KEY `year` (`year`),\n  KEY `circuitId` (`circuitId`),\n  CONSTRAINT `races_ibfk_1` FOREIGN KEY (`year`) REFERENCES `seasons` (`year`),\n  CONSTRAINT `races_ibfk_2` FOREIGN KEY (`circuitId`) REFERENCES `circuits` (`circuitId`)\n) ENGINE=InnoDB AUTO_INCREMENT=989 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 103617f7cbcc671761be3b25a067f9c9d15fd0052fe05d2ea29abbea2c522810
  passageSha256: 39e4971967c70bfd7f583ddc0ad0ed45f5a37016533b7082048805ac09ac8414
  label: 'Declared MySQL schema: races'
- '@id': references/database-schema#results
  '@type': Passage
  locator: SHOW CREATE TABLE#results
  text: "CREATE TABLE `results` (\n  `resultId` int NOT NULL AUTO_INCREMENT,\n  `raceId` int NOT NULL DEFAULT '0',\n  `driverId` int NOT NULL DEFAULT '0',\n  `constructorId` int NOT NULL DEFAULT '0',\n  `number` int DEFAULT NULL,\n  `grid` int NOT NULL DEFAULT '0',\n  `position` int DEFAULT NULL,\n  `positionText` varchar(256) NOT NULL DEFAULT '',\n  `positionOrder` int NOT NULL DEFAULT '0',\n  `points` double NOT NULL DEFAULT '0',\n  `laps` int NOT NULL DEFAULT '0',\n  `time` text,\n  `milliseconds` int DEFAULT NULL,\n  `fastestLap` int DEFAULT NULL,\n  `rank` int DEFAULT '0',\n  `fastestLapTime` text,\n  `fastestLapSpeed` text,\n  `statusId` int NOT NULL DEFAULT '0',\n  PRIMARY KEY (`resultId`),\n  KEY `raceId` (`raceId`),\n  KEY `driverId` (`driverId`),\n  KEY `constructorId` (`constructorId`),\n  KEY `statusId` (`statusId`),\n  CONSTRAINT `results_ibfk_1` FOREIGN KEY (`raceId`) REFERENCES `races` (`raceId`),\n  CONSTRAINT `results_ibfk_2` FOREIGN KEY (`driverId`) REFERENCES `drivers` (`driverId`),\n  CONSTRAINT `results_ibfk_3` FOREIGN KEY (`constructorId`) REFERENCES `constructors` (`constructorId`),\n  CONSTRAINT `results_ibfk_4` FOREIGN KEY (`statusId`) REFERENCES `status` (`statusId`)\n) ENGINE=InnoDB AUTO_INCREMENT=23662 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 103617f7cbcc671761be3b25a067f9c9d15fd0052fe05d2ea29abbea2c522810
  passageSha256: d5aa2097ebcf1ceb07faafc77a4e31064b51828a1b1f9136c12abb653def487d
  label: 'Declared MySQL schema: results'
- '@id': references/database-schema#seasons
  '@type': Passage
  locator: SHOW CREATE TABLE#seasons
  text: "CREATE TABLE `seasons` (\n  `year` int NOT NULL DEFAULT '0',\n  `url` varchar(256) NOT NULL DEFAULT '',\n  PRIMARY KEY (`year`),\n  UNIQUE KEY `url` (`url`)\n) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 103617f7cbcc671761be3b25a067f9c9d15fd0052fe05d2ea29abbea2c522810
  passageSha256: a66230e2b8aa8339ba954554095d2c30c43af19d8eb57a4fd4c22567de091987
  label: 'Declared MySQL schema: seasons'
- '@id': references/database-schema#status
  '@type': Passage
  locator: SHOW CREATE TABLE#status
  text: "CREATE TABLE `status` (\n  `statusId` int NOT NULL AUTO_INCREMENT,\n  `status` varchar(256) NOT NULL DEFAULT '',\n  PRIMARY KEY (`statusId`)\n) ENGINE=InnoDB AUTO_INCREMENT=137 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci"
  textKind: verbatim-ddl
  sourceVersion: 103617f7cbcc671761be3b25a067f9c9d15fd0052fe05d2ea29abbea2c522810
  passageSha256: a60e108491bdf9d4483f88f623e83526d62198ef037a78ab20cfd19377058e4f
  label: 'Declared MySQL schema: status'
---

# Declared MySQL schema

## circuits

Locator: `SHOW CREATE TABLE#circuits`

```text
CREATE TABLE `circuits` (
  `circuitId` int NOT NULL AUTO_INCREMENT,
  `circuitRef` varchar(256) NOT NULL DEFAULT '',
  `name` varchar(256) NOT NULL DEFAULT '',
  `location` text,
  `country` text,
  `lat` double DEFAULT NULL,
  `lng` double DEFAULT NULL,
  `alt` int DEFAULT NULL,
  `url` varchar(256) NOT NULL DEFAULT '',
  PRIMARY KEY (`circuitId`),
  UNIQUE KEY `url` (`url`)
) ENGINE=InnoDB AUTO_INCREMENT=74 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## constructorresults

Locator: `SHOW CREATE TABLE#constructorResults`

```text
CREATE TABLE `constructorResults` (
  `constructorResultsId` int NOT NULL AUTO_INCREMENT,
  `raceId` int NOT NULL DEFAULT '0',
  `constructorId` int NOT NULL DEFAULT '0',
  `points` double DEFAULT NULL,
  `status` text,
  PRIMARY KEY (`constructorResultsId`),
  KEY `raceId` (`raceId`),
  KEY `constructorId` (`constructorId`),
  CONSTRAINT `constructorresults_ibfk_1` FOREIGN KEY (`raceId`) REFERENCES `races` (`raceId`),
  CONSTRAINT `constructorresults_ibfk_2` FOREIGN KEY (`constructorId`) REFERENCES `constructors` (`constructorId`)
) ENGINE=InnoDB AUTO_INCREMENT=15580 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## constructorstandings

Locator: `SHOW CREATE TABLE#constructorStandings`

```text
CREATE TABLE `constructorStandings` (
  `constructorStandingsId` int NOT NULL AUTO_INCREMENT,
  `raceId` int NOT NULL DEFAULT '0',
  `constructorId` int NOT NULL DEFAULT '0',
  `points` double NOT NULL DEFAULT '0',
  `position` int DEFAULT NULL,
  `positionText` text,
  `wins` int NOT NULL DEFAULT '0',
  PRIMARY KEY (`constructorStandingsId`),
  KEY `raceId` (`raceId`),
  KEY `constructorId` (`constructorId`),
  CONSTRAINT `constructorstandings_ibfk_1` FOREIGN KEY (`raceId`) REFERENCES `races` (`raceId`),
  CONSTRAINT `constructorstandings_ibfk_2` FOREIGN KEY (`constructorId`) REFERENCES `constructors` (`constructorId`)
) ENGINE=InnoDB AUTO_INCREMENT=26873 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## constructors

Locator: `SHOW CREATE TABLE#constructors`

```text
CREATE TABLE `constructors` (
  `constructorId` int NOT NULL AUTO_INCREMENT,
  `constructorRef` varchar(256) NOT NULL DEFAULT '',
  `name` varchar(256) NOT NULL DEFAULT '',
  `nationality` varchar(256) DEFAULT NULL,
  `url` varchar(256) NOT NULL DEFAULT '',
  PRIMARY KEY (`constructorId`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB AUTO_INCREMENT=211 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## driverstandings

Locator: `SHOW CREATE TABLE#driverStandings`

```text
CREATE TABLE `driverStandings` (
  `driverStandingsId` int NOT NULL AUTO_INCREMENT,
  `raceId` int NOT NULL DEFAULT '0',
  `driverId` int NOT NULL DEFAULT '0',
  `points` double NOT NULL DEFAULT '0',
  `position` int DEFAULT NULL,
  `positionText` text,
  `wins` int NOT NULL DEFAULT '0',
  PRIMARY KEY (`driverStandingsId`),
  KEY `raceId` (`raceId`),
  KEY `driverId` (`driverId`),
  CONSTRAINT `driverstandings_ibfk_1` FOREIGN KEY (`raceId`) REFERENCES `races` (`raceId`),
  CONSTRAINT `driverstandings_ibfk_2` FOREIGN KEY (`driverId`) REFERENCES `drivers` (`driverId`)
) ENGINE=InnoDB AUTO_INCREMENT=68461 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## drivers

Locator: `SHOW CREATE TABLE#drivers`

```text
CREATE TABLE `drivers` (
  `driverId` int NOT NULL AUTO_INCREMENT,
  `driverRef` varchar(256) NOT NULL DEFAULT '',
  `number` int DEFAULT NULL,
  `code` text,
  `forename` varchar(256) NOT NULL DEFAULT '',
  `surname` varchar(256) NOT NULL DEFAULT '',
  `dob` date DEFAULT NULL,
  `nationality` text,
  `url` varchar(256) NOT NULL DEFAULT '',
  PRIMARY KEY (`driverId`),
  UNIQUE KEY `url` (`url`)
) ENGINE=InnoDB AUTO_INCREMENT=842 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## laptimes

Locator: `SHOW CREATE TABLE#lapTimes`

```text
CREATE TABLE `lapTimes` (
  `raceId` int NOT NULL,
  `driverId` int NOT NULL,
  `lap` int NOT NULL,
  `position` int DEFAULT NULL,
  `time` text,
  `milliseconds` int DEFAULT NULL,
  PRIMARY KEY (`raceId`,`driverId`,`lap`),
  KEY `driverId` (`driverId`),
  CONSTRAINT `laptimes_ibfk_1` FOREIGN KEY (`raceId`) REFERENCES `races` (`raceId`),
  CONSTRAINT `laptimes_ibfk_2` FOREIGN KEY (`driverId`) REFERENCES `drivers` (`driverId`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## pitstops

Locator: `SHOW CREATE TABLE#pitStops`

```text
CREATE TABLE `pitStops` (
  `raceId` int NOT NULL,
  `driverId` int NOT NULL,
  `stop` int NOT NULL,
  `lap` int NOT NULL,
  `time` text NOT NULL,
  `duration` text,
  `milliseconds` int DEFAULT NULL,
  PRIMARY KEY (`raceId`,`driverId`,`stop`),
  KEY `driverId` (`driverId`),
  CONSTRAINT `pitstops_ibfk_1` FOREIGN KEY (`raceId`) REFERENCES `races` (`raceId`),
  CONSTRAINT `pitstops_ibfk_2` FOREIGN KEY (`driverId`) REFERENCES `drivers` (`driverId`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## qualifying

Locator: `SHOW CREATE TABLE#qualifying`

```text
CREATE TABLE `qualifying` (
  `qualifyId` int NOT NULL AUTO_INCREMENT,
  `raceId` int NOT NULL DEFAULT '0',
  `driverId` int NOT NULL DEFAULT '0',
  `constructorId` int NOT NULL DEFAULT '0',
  `number` int NOT NULL DEFAULT '0',
  `position` int DEFAULT NULL,
  `q1` text,
  `q2` text,
  `q3` text,
  PRIMARY KEY (`qualifyId`),
  KEY `raceId` (`raceId`),
  KEY `driverId` (`driverId`),
  KEY `constructorId` (`constructorId`),
  CONSTRAINT `qualifying_ibfk_1` FOREIGN KEY (`raceId`) REFERENCES `races` (`raceId`),
  CONSTRAINT `qualifying_ibfk_2` FOREIGN KEY (`driverId`) REFERENCES `drivers` (`driverId`),
  CONSTRAINT `qualifying_ibfk_3` FOREIGN KEY (`constructorId`) REFERENCES `constructors` (`constructorId`)
) ENGINE=InnoDB AUTO_INCREMENT=7420 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## races

Locator: `SHOW CREATE TABLE#races`

```text
CREATE TABLE `races` (
  `raceId` int NOT NULL AUTO_INCREMENT,
  `year` int NOT NULL DEFAULT '0',
  `round` int NOT NULL DEFAULT '0',
  `circuitId` int NOT NULL DEFAULT '0',
  `name` varchar(256) NOT NULL DEFAULT '',
  `date` date NOT NULL,
  `time` text,
  `url` varchar(256) DEFAULT NULL,
  PRIMARY KEY (`raceId`),
  UNIQUE KEY `url` (`url`),
  KEY `year` (`year`),
  KEY `circuitId` (`circuitId`),
  CONSTRAINT `races_ibfk_1` FOREIGN KEY (`year`) REFERENCES `seasons` (`year`),
  CONSTRAINT `races_ibfk_2` FOREIGN KEY (`circuitId`) REFERENCES `circuits` (`circuitId`)
) ENGINE=InnoDB AUTO_INCREMENT=989 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## results

Locator: `SHOW CREATE TABLE#results`

```text
CREATE TABLE `results` (
  `resultId` int NOT NULL AUTO_INCREMENT,
  `raceId` int NOT NULL DEFAULT '0',
  `driverId` int NOT NULL DEFAULT '0',
  `constructorId` int NOT NULL DEFAULT '0',
  `number` int DEFAULT NULL,
  `grid` int NOT NULL DEFAULT '0',
  `position` int DEFAULT NULL,
  `positionText` varchar(256) NOT NULL DEFAULT '',
  `positionOrder` int NOT NULL DEFAULT '0',
  `points` double NOT NULL DEFAULT '0',
  `laps` int NOT NULL DEFAULT '0',
  `time` text,
  `milliseconds` int DEFAULT NULL,
  `fastestLap` int DEFAULT NULL,
  `rank` int DEFAULT '0',
  `fastestLapTime` text,
  `fastestLapSpeed` text,
  `statusId` int NOT NULL DEFAULT '0',
  PRIMARY KEY (`resultId`),
  KEY `raceId` (`raceId`),
  KEY `driverId` (`driverId`),
  KEY `constructorId` (`constructorId`),
  KEY `statusId` (`statusId`),
  CONSTRAINT `results_ibfk_1` FOREIGN KEY (`raceId`) REFERENCES `races` (`raceId`),
  CONSTRAINT `results_ibfk_2` FOREIGN KEY (`driverId`) REFERENCES `drivers` (`driverId`),
  CONSTRAINT `results_ibfk_3` FOREIGN KEY (`constructorId`) REFERENCES `constructors` (`constructorId`),
  CONSTRAINT `results_ibfk_4` FOREIGN KEY (`statusId`) REFERENCES `status` (`statusId`)
) ENGINE=InnoDB AUTO_INCREMENT=23662 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## seasons

Locator: `SHOW CREATE TABLE#seasons`

```text
CREATE TABLE `seasons` (
  `year` int NOT NULL DEFAULT '0',
  `url` varchar(256) NOT NULL DEFAULT '',
  PRIMARY KEY (`year`),
  UNIQUE KEY `url` (`url`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```

## status

Locator: `SHOW CREATE TABLE#status`

```text
CREATE TABLE `status` (
  `statusId` int NOT NULL AUTO_INCREMENT,
  `status` varchar(256) NOT NULL DEFAULT '',
  PRIMARY KEY (`statusId`)
) ENGINE=InnoDB AUTO_INCREMENT=137 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci
```
