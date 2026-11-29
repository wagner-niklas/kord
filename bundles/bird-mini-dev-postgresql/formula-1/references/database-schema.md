---
type: reference
title: Declared PostgreSQL schema
description: The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#circuits
  '@type': Passage
  locator: information_schema.columns#circuits
  text: "CREATE TABLE \"circuits\" (\n    \"circuitid\" bigint NOT NULL DEFAULT nextval('circuits_circuitid_seq'::regclass),\n    \"circuitref\" text DEFAULT ''::text,\n    \"name\" text DEFAULT ''::text,\n    \"location\" text,\n    \"country\" text,\n    \"lat\" real,\n    \"lng\" real,\n    \"alt\" bigint,\n    \"url\" text DEFAULT ''::text,\n    PRIMARY KEY (\"circuitid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: b567174054cf1dc077b51a7c89f859e5eb4710a68d108c3b0957c69d232461a5
  passageSha256: 5387a6ebaeffa4bb28ee2d051c7bdac5713847af463906962ce5bd43333d5683
  label: 'Declared PostgreSQL schema: circuits'
- '@id': references/database-schema#constructorresults
  '@type': Passage
  locator: information_schema.columns#constructorresults
  text: "CREATE TABLE \"constructorresults\" (\n    \"constructorresultsid\" bigint NOT NULL DEFAULT nextval('constructorresults_constructorresultsid_seq'::regclass),\n    \"raceid\" bigint DEFAULT '0'::bigint,\n    \"constructorid\" bigint DEFAULT '0'::bigint,\n    \"points\" real,\n    \"status\" text,\n    PRIMARY KEY (\"constructorresultsid\"),\n    FOREIGN KEY (\"constructorid\") REFERENCES \"constructors\" (\"constructorid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: b567174054cf1dc077b51a7c89f859e5eb4710a68d108c3b0957c69d232461a5
  passageSha256: f4bfba73fb32424a4c7452f485f31e3af7f0384a6d44a2bb7e82bc20f5dd0872
  label: 'Declared PostgreSQL schema: constructorresults'
- '@id': references/database-schema#constructors
  '@type': Passage
  locator: information_schema.columns#constructors
  text: "CREATE TABLE \"constructors\" (\n    \"constructorid\" bigint NOT NULL DEFAULT nextval('constructors_constructorid_seq'::regclass),\n    \"constructorref\" text DEFAULT ''::text,\n    \"name\" text DEFAULT ''::text,\n    \"nationality\" text,\n    \"url\" text DEFAULT ''::text,\n    PRIMARY KEY (\"constructorid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: b567174054cf1dc077b51a7c89f859e5eb4710a68d108c3b0957c69d232461a5
  passageSha256: 4a76c381ae8bbd40cee45fc05e35d13477e37fb810c2b5d72bb202d10dd2cdb8
  label: 'Declared PostgreSQL schema: constructors'
- '@id': references/database-schema#constructorstandings
  '@type': Passage
  locator: information_schema.columns#constructorstandings
  text: "CREATE TABLE \"constructorstandings\" (\n    \"constructorstandingsid\" bigint NOT NULL DEFAULT nextval('constructorstandings_constructorstandingsid_seq'::regclass),\n    \"raceid\" bigint DEFAULT '0'::bigint,\n    \"constructorid\" bigint DEFAULT '0'::bigint,\n    \"points\" real DEFAULT '0'::real,\n    \"position\" bigint,\n    \"positiontext\" text,\n    \"wins\" bigint DEFAULT '0'::bigint,\n    PRIMARY KEY (\"constructorstandingsid\"),\n    FOREIGN KEY (\"constructorid\") REFERENCES \"constructors\" (\"constructorid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: b567174054cf1dc077b51a7c89f859e5eb4710a68d108c3b0957c69d232461a5
  passageSha256: e80fbbcc2fca29084774dcc2131454b52c9ba9114be87370a6b663b265f88966
  label: 'Declared PostgreSQL schema: constructorstandings'
- '@id': references/database-schema#drivers
  '@type': Passage
  locator: information_schema.columns#drivers
  text: "CREATE TABLE \"drivers\" (\n    \"driverid\" bigint NOT NULL DEFAULT nextval('drivers_driverid_seq'::regclass),\n    \"driverref\" text DEFAULT ''::text,\n    \"number\" bigint,\n    \"code\" text,\n    \"forename\" text DEFAULT ''::text,\n    \"surname\" text DEFAULT ''::text,\n    \"dob\" date,\n    \"nationality\" text,\n    \"url\" text DEFAULT ''::text,\n    PRIMARY KEY (\"driverid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: b567174054cf1dc077b51a7c89f859e5eb4710a68d108c3b0957c69d232461a5
  passageSha256: 327c605f26d280d3afcbebb752d9e1533e148f62c80721182835a56643ada5da
  label: 'Declared PostgreSQL schema: drivers'
- '@id': references/database-schema#driverstandings
  '@type': Passage
  locator: information_schema.columns#driverstandings
  text: "CREATE TABLE \"driverstandings\" (\n    \"driverstandingsid\" bigint NOT NULL DEFAULT nextval('driverstandings_driverstandingsid_seq'::regclass),\n    \"raceid\" bigint DEFAULT '0'::bigint,\n    \"driverid\" bigint DEFAULT '0'::bigint,\n    \"points\" real DEFAULT '0'::real,\n    \"position\" bigint,\n    \"positiontext\" text,\n    \"wins\" bigint DEFAULT '0'::bigint,\n    PRIMARY KEY (\"driverstandingsid\"),\n    FOREIGN KEY (\"driverid\") REFERENCES \"drivers\" (\"driverid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: b567174054cf1dc077b51a7c89f859e5eb4710a68d108c3b0957c69d232461a5
  passageSha256: 2470bef5b44b5de56aea34c35fdf369991b74f6645f153067d6e388dce64b84f
  label: 'Declared PostgreSQL schema: driverstandings'
- '@id': references/database-schema#laptimes
  '@type': Passage
  locator: information_schema.columns#laptimes
  text: "CREATE TABLE \"laptimes\" (\n    \"raceid\" bigint NOT NULL,\n    \"driverid\" bigint NOT NULL,\n    \"lap\" bigint NOT NULL,\n    \"position\" bigint,\n    \"time\" text,\n    \"milliseconds\" bigint,\n    PRIMARY KEY (\"raceid\", \"driverid\", \"lap\"),\n    FOREIGN KEY (\"driverid\") REFERENCES \"drivers\" (\"driverid\"),\n    FOREIGN KEY (\"raceid\") REFERENCES \"races\" (\"raceid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: b567174054cf1dc077b51a7c89f859e5eb4710a68d108c3b0957c69d232461a5
  passageSha256: bf5774816323c4a1139921e3371749f280135b5f7f6bcfc8627b945d9ae840c6
  label: 'Declared PostgreSQL schema: laptimes'
- '@id': references/database-schema#pitstops
  '@type': Passage
  locator: information_schema.columns#pitstops
  text: "CREATE TABLE \"pitstops\" (\n    \"raceid\" bigint NOT NULL,\n    \"driverid\" bigint NOT NULL,\n    \"stop\" bigint NOT NULL,\n    \"lap\" bigint,\n    \"time\" text,\n    \"duration\" text,\n    \"milliseconds\" bigint,\n    PRIMARY KEY (\"raceid\", \"driverid\", \"stop\"),\n    FOREIGN KEY (\"driverid\") REFERENCES \"drivers\" (\"driverid\"),\n    FOREIGN KEY (\"raceid\") REFERENCES \"races\" (\"raceid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: b567174054cf1dc077b51a7c89f859e5eb4710a68d108c3b0957c69d232461a5
  passageSha256: 5df11800b6172865b5307c33ecb0a92549474f34b2a3c805d1b30cf337a3e3da
  label: 'Declared PostgreSQL schema: pitstops'
- '@id': references/database-schema#qualifying
  '@type': Passage
  locator: information_schema.columns#qualifying
  text: "CREATE TABLE \"qualifying\" (\n    \"qualifyid\" bigint NOT NULL DEFAULT nextval('qualifying_qualifyid_seq'::regclass),\n    \"raceid\" bigint DEFAULT '0'::bigint,\n    \"driverid\" bigint DEFAULT '0'::bigint,\n    \"constructorid\" bigint DEFAULT '0'::bigint,\n    \"number\" bigint DEFAULT '0'::bigint,\n    \"position\" bigint,\n    \"q1\" text,\n    \"q2\" text,\n    \"q3\" text,\n    PRIMARY KEY (\"qualifyid\"),\n    FOREIGN KEY (\"constructorid\") REFERENCES \"constructors\" (\"constructorid\"),\n    FOREIGN KEY (\"driverid\") REFERENCES \"drivers\" (\"driverid\"),\n    FOREIGN KEY (\"raceid\") REFERENCES \"races\" (\"raceid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: b567174054cf1dc077b51a7c89f859e5eb4710a68d108c3b0957c69d232461a5
  passageSha256: c8a77623b492d4ac0e9c7b1b541728a647ebb56084ad3052baf54bf05cee0f3e
  label: 'Declared PostgreSQL schema: qualifying'
- '@id': references/database-schema#races
  '@type': Passage
  locator: information_schema.columns#races
  text: "CREATE TABLE \"races\" (\n    \"raceid\" bigint NOT NULL DEFAULT nextval('races_raceid_seq'::regclass),\n    \"year\" bigint DEFAULT '0'::bigint,\n    \"round\" bigint DEFAULT '0'::bigint,\n    \"circuitid\" bigint DEFAULT '0'::bigint,\n    \"name\" text DEFAULT ''::text,\n    \"date\" date,\n    \"time\" text,\n    \"url\" text,\n    PRIMARY KEY (\"raceid\"),\n    FOREIGN KEY (\"circuitid\") REFERENCES \"circuits\" (\"circuitid\"),\n    FOREIGN KEY (\"year\") REFERENCES \"seasons\" (\"year\")\n)"
  textKind: verbatim-ddl
  sourceVersion: b567174054cf1dc077b51a7c89f859e5eb4710a68d108c3b0957c69d232461a5
  passageSha256: dc658ccba42f85d523ef907ebb6fc147937dd50788bd7630622c4a3f159fe6b2
  label: 'Declared PostgreSQL schema: races'
- '@id': references/database-schema#results
  '@type': Passage
  locator: information_schema.columns#results
  text: "CREATE TABLE \"results\" (\n    \"resultid\" bigint NOT NULL DEFAULT nextval('results_resultid_seq'::regclass),\n    \"raceid\" bigint DEFAULT '0'::bigint,\n    \"driverid\" bigint DEFAULT '0'::bigint,\n    \"constructorid\" bigint DEFAULT '0'::bigint,\n    \"number\" bigint,\n    \"grid\" bigint DEFAULT '0'::bigint,\n    \"position\" bigint,\n    \"positiontext\" text DEFAULT ''::text,\n    \"positionorder\" bigint DEFAULT '0'::bigint,\n    \"points\" real DEFAULT '0'::real,\n    \"laps\" bigint DEFAULT '0'::bigint,\n    \"time\" text,\n    \"milliseconds\" bigint,\n    \"fastestlap\" bigint,\n    \"rank\" bigint DEFAULT '0'::bigint,\n    \"fastestlaptime\" text,\n    \"fastestlapspeed\" text,\n    \"statusid\" bigint DEFAULT '0'::bigint,\n    PRIMARY KEY (\"resultid\"),\n    FOREIGN KEY (\"constructorid\") REFERENCES \"constructors\" (\"constructorid\"),\n    FOREIGN KEY (\"driverid\") REFERENCES \"drivers\" (\"driverid\"),\n    FOREIGN KEY (\"raceid\") REFERENCES \"races\" (\"raceid\"),\n    FOREIGN KEY (\"statusid\") REFERENCES \"status\" (\"statusid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: b567174054cf1dc077b51a7c89f859e5eb4710a68d108c3b0957c69d232461a5
  passageSha256: 18465ac62a127f58957c3761e3fc0a2aa8c825f020f60101073e08c833b65ee3
  label: 'Declared PostgreSQL schema: results'
- '@id': references/database-schema#seasons
  '@type': Passage
  locator: information_schema.columns#seasons
  text: "CREATE TABLE \"seasons\" (\n    \"year\" bigint NOT NULL DEFAULT '0'::bigint,\n    \"url\" text DEFAULT ''::text,\n    PRIMARY KEY (\"year\")\n)"
  textKind: verbatim-ddl
  sourceVersion: b567174054cf1dc077b51a7c89f859e5eb4710a68d108c3b0957c69d232461a5
  passageSha256: a50c06224047deb140091a2881cb591b2195c3c17dacebcf9938c7721d392ba6
  label: 'Declared PostgreSQL schema: seasons'
- '@id': references/database-schema#status
  '@type': Passage
  locator: information_schema.columns#status
  text: "CREATE TABLE \"status\" (\n    \"statusid\" bigint NOT NULL DEFAULT nextval('status_statusid_seq'::regclass),\n    \"status\" text DEFAULT ''::text,\n    PRIMARY KEY (\"statusid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: b567174054cf1dc077b51a7c89f859e5eb4710a68d108c3b0957c69d232461a5
  passageSha256: ca9dbfd001aa1fcc77ae20baa487910041aa5e9b0e31b34cfd7360ed5c8bd787
  label: 'Declared PostgreSQL schema: status'
---

# Declared PostgreSQL schema

## circuits

Locator: `information_schema.columns#circuits`

```text
CREATE TABLE "circuits" (
    "circuitid" bigint NOT NULL DEFAULT nextval('circuits_circuitid_seq'::regclass),
    "circuitref" text DEFAULT ''::text,
    "name" text DEFAULT ''::text,
    "location" text,
    "country" text,
    "lat" real,
    "lng" real,
    "alt" bigint,
    "url" text DEFAULT ''::text,
    PRIMARY KEY ("circuitid")
)
```

## constructorresults

Locator: `information_schema.columns#constructorresults`

```text
CREATE TABLE "constructorresults" (
    "constructorresultsid" bigint NOT NULL DEFAULT nextval('constructorresults_constructorresultsid_seq'::regclass),
    "raceid" bigint DEFAULT '0'::bigint,
    "constructorid" bigint DEFAULT '0'::bigint,
    "points" real,
    "status" text,
    PRIMARY KEY ("constructorresultsid"),
    FOREIGN KEY ("constructorid") REFERENCES "constructors" ("constructorid")
)
```

## constructors

Locator: `information_schema.columns#constructors`

```text
CREATE TABLE "constructors" (
    "constructorid" bigint NOT NULL DEFAULT nextval('constructors_constructorid_seq'::regclass),
    "constructorref" text DEFAULT ''::text,
    "name" text DEFAULT ''::text,
    "nationality" text,
    "url" text DEFAULT ''::text,
    PRIMARY KEY ("constructorid")
)
```

## constructorstandings

Locator: `information_schema.columns#constructorstandings`

```text
CREATE TABLE "constructorstandings" (
    "constructorstandingsid" bigint NOT NULL DEFAULT nextval('constructorstandings_constructorstandingsid_seq'::regclass),
    "raceid" bigint DEFAULT '0'::bigint,
    "constructorid" bigint DEFAULT '0'::bigint,
    "points" real DEFAULT '0'::real,
    "position" bigint,
    "positiontext" text,
    "wins" bigint DEFAULT '0'::bigint,
    PRIMARY KEY ("constructorstandingsid"),
    FOREIGN KEY ("constructorid") REFERENCES "constructors" ("constructorid")
)
```

## drivers

Locator: `information_schema.columns#drivers`

```text
CREATE TABLE "drivers" (
    "driverid" bigint NOT NULL DEFAULT nextval('drivers_driverid_seq'::regclass),
    "driverref" text DEFAULT ''::text,
    "number" bigint,
    "code" text,
    "forename" text DEFAULT ''::text,
    "surname" text DEFAULT ''::text,
    "dob" date,
    "nationality" text,
    "url" text DEFAULT ''::text,
    PRIMARY KEY ("driverid")
)
```

## driverstandings

Locator: `information_schema.columns#driverstandings`

```text
CREATE TABLE "driverstandings" (
    "driverstandingsid" bigint NOT NULL DEFAULT nextval('driverstandings_driverstandingsid_seq'::regclass),
    "raceid" bigint DEFAULT '0'::bigint,
    "driverid" bigint DEFAULT '0'::bigint,
    "points" real DEFAULT '0'::real,
    "position" bigint,
    "positiontext" text,
    "wins" bigint DEFAULT '0'::bigint,
    PRIMARY KEY ("driverstandingsid"),
    FOREIGN KEY ("driverid") REFERENCES "drivers" ("driverid")
)
```

## laptimes

Locator: `information_schema.columns#laptimes`

```text
CREATE TABLE "laptimes" (
    "raceid" bigint NOT NULL,
    "driverid" bigint NOT NULL,
    "lap" bigint NOT NULL,
    "position" bigint,
    "time" text,
    "milliseconds" bigint,
    PRIMARY KEY ("raceid", "driverid", "lap"),
    FOREIGN KEY ("driverid") REFERENCES "drivers" ("driverid"),
    FOREIGN KEY ("raceid") REFERENCES "races" ("raceid")
)
```

## pitstops

Locator: `information_schema.columns#pitstops`

```text
CREATE TABLE "pitstops" (
    "raceid" bigint NOT NULL,
    "driverid" bigint NOT NULL,
    "stop" bigint NOT NULL,
    "lap" bigint,
    "time" text,
    "duration" text,
    "milliseconds" bigint,
    PRIMARY KEY ("raceid", "driverid", "stop"),
    FOREIGN KEY ("driverid") REFERENCES "drivers" ("driverid"),
    FOREIGN KEY ("raceid") REFERENCES "races" ("raceid")
)
```

## qualifying

Locator: `information_schema.columns#qualifying`

```text
CREATE TABLE "qualifying" (
    "qualifyid" bigint NOT NULL DEFAULT nextval('qualifying_qualifyid_seq'::regclass),
    "raceid" bigint DEFAULT '0'::bigint,
    "driverid" bigint DEFAULT '0'::bigint,
    "constructorid" bigint DEFAULT '0'::bigint,
    "number" bigint DEFAULT '0'::bigint,
    "position" bigint,
    "q1" text,
    "q2" text,
    "q3" text,
    PRIMARY KEY ("qualifyid"),
    FOREIGN KEY ("constructorid") REFERENCES "constructors" ("constructorid"),
    FOREIGN KEY ("driverid") REFERENCES "drivers" ("driverid"),
    FOREIGN KEY ("raceid") REFERENCES "races" ("raceid")
)
```

## races

Locator: `information_schema.columns#races`

```text
CREATE TABLE "races" (
    "raceid" bigint NOT NULL DEFAULT nextval('races_raceid_seq'::regclass),
    "year" bigint DEFAULT '0'::bigint,
    "round" bigint DEFAULT '0'::bigint,
    "circuitid" bigint DEFAULT '0'::bigint,
    "name" text DEFAULT ''::text,
    "date" date,
    "time" text,
    "url" text,
    PRIMARY KEY ("raceid"),
    FOREIGN KEY ("circuitid") REFERENCES "circuits" ("circuitid"),
    FOREIGN KEY ("year") REFERENCES "seasons" ("year")
)
```

## results

Locator: `information_schema.columns#results`

```text
CREATE TABLE "results" (
    "resultid" bigint NOT NULL DEFAULT nextval('results_resultid_seq'::regclass),
    "raceid" bigint DEFAULT '0'::bigint,
    "driverid" bigint DEFAULT '0'::bigint,
    "constructorid" bigint DEFAULT '0'::bigint,
    "number" bigint,
    "grid" bigint DEFAULT '0'::bigint,
    "position" bigint,
    "positiontext" text DEFAULT ''::text,
    "positionorder" bigint DEFAULT '0'::bigint,
    "points" real DEFAULT '0'::real,
    "laps" bigint DEFAULT '0'::bigint,
    "time" text,
    "milliseconds" bigint,
    "fastestlap" bigint,
    "rank" bigint DEFAULT '0'::bigint,
    "fastestlaptime" text,
    "fastestlapspeed" text,
    "statusid" bigint DEFAULT '0'::bigint,
    PRIMARY KEY ("resultid"),
    FOREIGN KEY ("constructorid") REFERENCES "constructors" ("constructorid"),
    FOREIGN KEY ("driverid") REFERENCES "drivers" ("driverid"),
    FOREIGN KEY ("raceid") REFERENCES "races" ("raceid"),
    FOREIGN KEY ("statusid") REFERENCES "status" ("statusid")
)
```

## seasons

Locator: `information_schema.columns#seasons`

```text
CREATE TABLE "seasons" (
    "year" bigint NOT NULL DEFAULT '0'::bigint,
    "url" text DEFAULT ''::text,
    PRIMARY KEY ("year")
)
```

## status

Locator: `information_schema.columns#status`

```text
CREATE TABLE "status" (
    "statusid" bigint NOT NULL DEFAULT nextval('status_statusid_seq'::regclass),
    "status" text DEFAULT ''::text,
    PRIMARY KEY ("statusid")
)
```
