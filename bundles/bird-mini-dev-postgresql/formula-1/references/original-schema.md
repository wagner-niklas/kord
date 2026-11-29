---
type: reference
title: Original SQLite schema
description: The CREATE TABLE statements of the database's original SQLite file formula_1.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': references/original-schema
'@type': Reference
isPartOf: ./
page: references/original-schema.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: original-schema
lifecycle: accepted
passage:
- '@id': references/original-schema#circuits
  '@type': Passage
  locator: sqlite_master#circuits
  text: "CREATE TABLE circuits\n(\n    circuitId  INTEGER\n        primary key autoincrement,\n    circuitRef TEXT default '' not null,\n    name       TEXT default '' not null,\n    location   TEXT,\n    country    TEXT,\n    lat        REAL,\n    lng        REAL,\n    alt        INTEGER,\n    url        TEXT default '' not null\n        unique\n)"
  textKind: verbatim-ddl
  sourceVersion: 79770caf966707e35516fa566e24b40ae515c74ec1ec4631235245645b87b24d
  passageSha256: 54a07586f7bbaa52fe9207fb161b0c27e85f3c6bfe8be10f15c5e550b64e3cdd
  label: 'Original SQLite schema: circuits'
- '@id': references/original-schema#constructorresults
  '@type': Passage
  locator: sqlite_master#constructorResults
  text: "CREATE TABLE constructorResults\n(\n    constructorResultsId INTEGER\n        primary key autoincrement,\n    raceId               INTEGER default 0 not null,\n    constructorId        INTEGER default 0 not null,\n    points               REAL,\n    status               TEXT,\n    foreign key (raceId) references races(raceId),\n    foreign key (constructorId) references constructors(constructorId)\n\n)"
  textKind: verbatim-ddl
  sourceVersion: 79770caf966707e35516fa566e24b40ae515c74ec1ec4631235245645b87b24d
  passageSha256: 5ec4a9486b91147aae72325aaf00f99791bad2ad2db330f66eb3a9900bf4030f
  label: 'Original SQLite schema: constructorresults'
- '@id': references/original-schema#constructorstandings
  '@type': Passage
  locator: sqlite_master#constructorStandings
  text: "CREATE TABLE constructorStandings\n(\n    constructorStandingsId INTEGER\n        primary key autoincrement,\n    raceId                 INTEGER default 0 not null,\n    constructorId          INTEGER default 0 not null,\n    points                 REAL   default 0 not null,\n    position               INTEGER,\n    positionText           TEXT,\n    wins                   INTEGER default 0 not null,\n    foreign key (raceId) references races(raceId),\n    foreign key (constructorId) references constructors(constructorId)\n)"
  textKind: verbatim-ddl
  sourceVersion: 79770caf966707e35516fa566e24b40ae515c74ec1ec4631235245645b87b24d
  passageSha256: 76baaf20b0812619aa2ee3b0515cd0a6f6e6860d824f91119c666b565a79c894
  label: 'Original SQLite schema: constructorstandings'
- '@id': references/original-schema#constructors
  '@type': Passage
  locator: sqlite_master#constructors
  text: "CREATE TABLE constructors\n(\n    constructorId  INTEGER\n        primary key autoincrement,\n    constructorRef TEXT default '' not null,\n    name           TEXT default '' not null\n        unique,\n    nationality    TEXT,\n    url            TEXT default '' not null\n)"
  textKind: verbatim-ddl
  sourceVersion: 79770caf966707e35516fa566e24b40ae515c74ec1ec4631235245645b87b24d
  passageSha256: a6af6059c3fba57f0e332c1c10e198cdc86029756e5e1e7afb6485c873ad9e15
  label: 'Original SQLite schema: constructors'
- '@id': references/original-schema#driverstandings
  '@type': Passage
  locator: sqlite_master#driverStandings
  text: "CREATE TABLE driverStandings\n(\n    driverStandingsId INTEGER\n        primary key autoincrement,\n    raceId            INTEGER default 0 not null,\n    driverId          INTEGER default 0 not null,\n    points            REAL   default 0 not null,\n    position          INTEGER,\n    positionText      TEXT,\n    wins              INTEGER default 0 not null,\n    foreign key (raceId) references races(raceId),\n    foreign key (driverId) references drivers(driverId)\n)"
  textKind: verbatim-ddl
  sourceVersion: 79770caf966707e35516fa566e24b40ae515c74ec1ec4631235245645b87b24d
  passageSha256: 6b2b5ce2894ad2f7e3aeb7795041ba70f4cfc7f376e477118830054614981404
  label: 'Original SQLite schema: driverstandings'
- '@id': references/original-schema#drivers
  '@type': Passage
  locator: sqlite_master#drivers
  text: "CREATE TABLE drivers\n(\n    driverId    INTEGER\n        primary key autoincrement,\n    driverRef   TEXT default '' not null,\n    number      INTEGER,\n    code        TEXT,\n    forename    TEXT default '' not null,\n    surname     TEXT default '' not null,\n    dob         DATE,\n    nationality TEXT,\n    url         TEXT default '' not null\n        unique\n)"
  textKind: verbatim-ddl
  sourceVersion: 79770caf966707e35516fa566e24b40ae515c74ec1ec4631235245645b87b24d
  passageSha256: 76af6693a5ffef1d2ed62dcc8ce0a27e800984660a40be5f2b43d67e9cd4fc59
  label: 'Original SQLite schema: drivers'
- '@id': references/original-schema#laptimes
  '@type': Passage
  locator: sqlite_master#lapTimes
  text: "CREATE TABLE lapTimes\n(\n    raceId       INTEGER not null,\n    driverId     INTEGER not null,\n    lap          INTEGER not null,\n    position     INTEGER,\n    time         TEXT,\n    milliseconds INTEGER,\n    primary key (raceId, driverId, lap),\n    foreign key (raceId) references races(raceId),\n    foreign key (driverId) references drivers(driverId)\n)"
  textKind: verbatim-ddl
  sourceVersion: 79770caf966707e35516fa566e24b40ae515c74ec1ec4631235245645b87b24d
  passageSha256: 7e559a80c5daf88e526dc55c162cf7d1d30c78c041d7311ef28ea30133be687f
  label: 'Original SQLite schema: laptimes'
- '@id': references/original-schema#pitstops
  '@type': Passage
  locator: sqlite_master#pitStops
  text: "CREATE TABLE pitStops\n(\n    raceId       INTEGER not null,\n    driverId     INTEGER not null,\n    stop         INTEGER not null,\n    lap          INTEGER not null,\n    time         TEXT    not null,\n    duration     TEXT,\n    milliseconds INTEGER,\n    primary key (raceId, driverId, stop),\n    foreign key (raceId) references races(raceId),\n    foreign key (driverId) references drivers(driverId)\n)"
  textKind: verbatim-ddl
  sourceVersion: 79770caf966707e35516fa566e24b40ae515c74ec1ec4631235245645b87b24d
  passageSha256: 16019cda05a114c5e21c9514d874d11df79d14401b1b36bbc3945ddadb86f04b
  label: 'Original SQLite schema: pitstops'
- '@id': references/original-schema#qualifying
  '@type': Passage
  locator: sqlite_master#qualifying
  text: "CREATE TABLE qualifying\n(\n    qualifyId     INTEGER\n        primary key autoincrement,\n    raceId        INTEGER default 0 not null,\n    driverId      INTEGER default 0 not null,\n    constructorId INTEGER default 0 not null,\n    number        INTEGER default 0 not null,\n    position      INTEGER,\n    q1            TEXT,\n    q2            TEXT,\n    q3            TEXT,\n    foreign key (raceId) references races(raceId),\n    foreign key (driverId) references drivers(driverId),\n    foreign key (constructorId) references constructors(constructorId)\n)"
  textKind: verbatim-ddl
  sourceVersion: 79770caf966707e35516fa566e24b40ae515c74ec1ec4631235245645b87b24d
  passageSha256: 741214e940231ac44a6c7096ae443666c8f67f728c8487831335c67a0c9d4501
  label: 'Original SQLite schema: qualifying'
- '@id': references/original-schema#races
  '@type': Passage
  locator: sqlite_master#races
  text: "CREATE TABLE races\n(\n    raceId    INTEGER\n        primary key autoincrement,\n    year      INTEGER default 0            not null,\n    round     INTEGER default 0            not null,\n    circuitId INTEGER default 0            not null,\n    name      TEXT    default ''           not null,\n    date      DATE    default '0000-00-00' not null,\n    time      TEXT,\n    url       TEXT unique,\n    foreign key (year) references seasons(year),\n    foreign key (circuitId) references circuits(circuitId)\n)"
  textKind: verbatim-ddl
  sourceVersion: 79770caf966707e35516fa566e24b40ae515c74ec1ec4631235245645b87b24d
  passageSha256: 3bac754d1f792e302abb366a711bf25e76b0c71a37f4d8ebb0d46a41ab101116
  label: 'Original SQLite schema: races'
- '@id': references/original-schema#results
  '@type': Passage
  locator: sqlite_master#results
  text: "CREATE TABLE results\n(\n    resultId        INTEGER\n        primary key autoincrement,\n    raceId          INTEGER default 0  not null,\n    driverId        INTEGER default 0  not null,\n    constructorId   INTEGER default 0  not null,\n    number          INTEGER,\n    grid            INTEGER default 0  not null,\n    position        INTEGER,\n    positionText    TEXT    default '' not null,\n    positionOrder   INTEGER default 0  not null,\n    points          REAL   default 0  not null,\n    laps            INTEGER default 0  not null,\n    time            TEXT,\n    milliseconds    INTEGER,\n    fastestLap      INTEGER,\n    rank            INTEGER default 0,\n    fastestLapTime  TEXT,\n    fastestLapSpeed TEXT,\n    statusId        INTEGER default 0  not null,\n    foreign key (raceId) references races(raceId),\n    foreign key (driverId) references drivers(driverId),\n    foreign key (constructorId) references constructors(constructorId),\n    foreign key (statusId) references status(statusId)\n)"
  textKind: verbatim-ddl
  sourceVersion: 79770caf966707e35516fa566e24b40ae515c74ec1ec4631235245645b87b24d
  passageSha256: f2c849ff06b0457f5c369f781ccb5e5758ee78bae74d6254332cdd13b631c1f8
  label: 'Original SQLite schema: results'
- '@id': references/original-schema#seasons
  '@type': Passage
  locator: sqlite_master#seasons
  text: "CREATE TABLE seasons\n(\n    year INTEGER default 0  not null\n        primary key,\n    url  TEXT    default '' not null\n        unique\n)"
  textKind: verbatim-ddl
  sourceVersion: 79770caf966707e35516fa566e24b40ae515c74ec1ec4631235245645b87b24d
  passageSha256: 8ea9090fb462e758129f18a5a7c86ad837b3ba5e0a8f56254eaefbd04845a7d9
  label: 'Original SQLite schema: seasons'
- '@id': references/original-schema#status
  '@type': Passage
  locator: sqlite_master#status
  text: "CREATE TABLE status\n(\n    statusId INTEGER\n        primary key autoincrement,\n    status   TEXT default '' not null\n)"
  textKind: verbatim-ddl
  sourceVersion: 79770caf966707e35516fa566e24b40ae515c74ec1ec4631235245645b87b24d
  passageSha256: 839a16a6731d9d25df84778dd9b778a346b7de8fd36fd2a4461a4a83ee1c3197
  label: 'Original SQLite schema: status'
---

# Original SQLite schema

## circuits

Locator: `sqlite_master#circuits`

```text
CREATE TABLE circuits
(
    circuitId  INTEGER
        primary key autoincrement,
    circuitRef TEXT default '' not null,
    name       TEXT default '' not null,
    location   TEXT,
    country    TEXT,
    lat        REAL,
    lng        REAL,
    alt        INTEGER,
    url        TEXT default '' not null
        unique
)
```

## constructorresults

Locator: `sqlite_master#constructorResults`

```text
CREATE TABLE constructorResults
(
    constructorResultsId INTEGER
        primary key autoincrement,
    raceId               INTEGER default 0 not null,
    constructorId        INTEGER default 0 not null,
    points               REAL,
    status               TEXT,
    foreign key (raceId) references races(raceId),
    foreign key (constructorId) references constructors(constructorId)

)
```

## constructorstandings

Locator: `sqlite_master#constructorStandings`

```text
CREATE TABLE constructorStandings
(
    constructorStandingsId INTEGER
        primary key autoincrement,
    raceId                 INTEGER default 0 not null,
    constructorId          INTEGER default 0 not null,
    points                 REAL   default 0 not null,
    position               INTEGER,
    positionText           TEXT,
    wins                   INTEGER default 0 not null,
    foreign key (raceId) references races(raceId),
    foreign key (constructorId) references constructors(constructorId)
)
```

## constructors

Locator: `sqlite_master#constructors`

```text
CREATE TABLE constructors
(
    constructorId  INTEGER
        primary key autoincrement,
    constructorRef TEXT default '' not null,
    name           TEXT default '' not null
        unique,
    nationality    TEXT,
    url            TEXT default '' not null
)
```

## driverstandings

Locator: `sqlite_master#driverStandings`

```text
CREATE TABLE driverStandings
(
    driverStandingsId INTEGER
        primary key autoincrement,
    raceId            INTEGER default 0 not null,
    driverId          INTEGER default 0 not null,
    points            REAL   default 0 not null,
    position          INTEGER,
    positionText      TEXT,
    wins              INTEGER default 0 not null,
    foreign key (raceId) references races(raceId),
    foreign key (driverId) references drivers(driverId)
)
```

## drivers

Locator: `sqlite_master#drivers`

```text
CREATE TABLE drivers
(
    driverId    INTEGER
        primary key autoincrement,
    driverRef   TEXT default '' not null,
    number      INTEGER,
    code        TEXT,
    forename    TEXT default '' not null,
    surname     TEXT default '' not null,
    dob         DATE,
    nationality TEXT,
    url         TEXT default '' not null
        unique
)
```

## laptimes

Locator: `sqlite_master#lapTimes`

```text
CREATE TABLE lapTimes
(
    raceId       INTEGER not null,
    driverId     INTEGER not null,
    lap          INTEGER not null,
    position     INTEGER,
    time         TEXT,
    milliseconds INTEGER,
    primary key (raceId, driverId, lap),
    foreign key (raceId) references races(raceId),
    foreign key (driverId) references drivers(driverId)
)
```

## pitstops

Locator: `sqlite_master#pitStops`

```text
CREATE TABLE pitStops
(
    raceId       INTEGER not null,
    driverId     INTEGER not null,
    stop         INTEGER not null,
    lap          INTEGER not null,
    time         TEXT    not null,
    duration     TEXT,
    milliseconds INTEGER,
    primary key (raceId, driverId, stop),
    foreign key (raceId) references races(raceId),
    foreign key (driverId) references drivers(driverId)
)
```

## qualifying

Locator: `sqlite_master#qualifying`

```text
CREATE TABLE qualifying
(
    qualifyId     INTEGER
        primary key autoincrement,
    raceId        INTEGER default 0 not null,
    driverId      INTEGER default 0 not null,
    constructorId INTEGER default 0 not null,
    number        INTEGER default 0 not null,
    position      INTEGER,
    q1            TEXT,
    q2            TEXT,
    q3            TEXT,
    foreign key (raceId) references races(raceId),
    foreign key (driverId) references drivers(driverId),
    foreign key (constructorId) references constructors(constructorId)
)
```

## races

Locator: `sqlite_master#races`

```text
CREATE TABLE races
(
    raceId    INTEGER
        primary key autoincrement,
    year      INTEGER default 0            not null,
    round     INTEGER default 0            not null,
    circuitId INTEGER default 0            not null,
    name      TEXT    default ''           not null,
    date      DATE    default '0000-00-00' not null,
    time      TEXT,
    url       TEXT unique,
    foreign key (year) references seasons(year),
    foreign key (circuitId) references circuits(circuitId)
)
```

## results

Locator: `sqlite_master#results`

```text
CREATE TABLE results
(
    resultId        INTEGER
        primary key autoincrement,
    raceId          INTEGER default 0  not null,
    driverId        INTEGER default 0  not null,
    constructorId   INTEGER default 0  not null,
    number          INTEGER,
    grid            INTEGER default 0  not null,
    position        INTEGER,
    positionText    TEXT    default '' not null,
    positionOrder   INTEGER default 0  not null,
    points          REAL   default 0  not null,
    laps            INTEGER default 0  not null,
    time            TEXT,
    milliseconds    INTEGER,
    fastestLap      INTEGER,
    rank            INTEGER default 0,
    fastestLapTime  TEXT,
    fastestLapSpeed TEXT,
    statusId        INTEGER default 0  not null,
    foreign key (raceId) references races(raceId),
    foreign key (driverId) references drivers(driverId),
    foreign key (constructorId) references constructors(constructorId),
    foreign key (statusId) references status(statusId)
)
```

## seasons

Locator: `sqlite_master#seasons`

```text
CREATE TABLE seasons
(
    year INTEGER default 0  not null
        primary key,
    url  TEXT    default '' not null
        unique
)
```

## status

Locator: `sqlite_master#status`

```text
CREATE TABLE status
(
    statusId INTEGER
        primary key autoincrement,
    status   TEXT default '' not null
)
```
