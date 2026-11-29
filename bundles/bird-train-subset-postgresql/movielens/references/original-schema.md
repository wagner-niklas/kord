---
type: reference
title: Original SQLite schema
description: The CREATE TABLE statements of the database's original SQLite file movielens.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': references/original-schema
'@type': Reference
isPartOf: ./
page: references/original-schema.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: original-schema
lifecycle: accepted
passage:
- '@id': references/original-schema#actors
  '@type': Passage
  locator: sqlite_master#actors
  text: "CREATE TABLE \"actors\"\n(\n    actorid   INTEGER not null\n        primary key,\n    a_gender  TEXT    not null,\n    a_quality INTEGER not null\n)"
  textKind: verbatim-ddl
  sourceVersion: 7c0f4f556f28e787eef6ed52ad2745f05124302c9405a977643ceb5f190ee431
  passageSha256: c5f574ed16c8bdedb9605af98744ff2df4b5f1b5696a2502c838a6dcbb315794
  label: 'Original SQLite schema: actors'
- '@id': references/original-schema#directors
  '@type': Passage
  locator: sqlite_master#directors
  text: "CREATE TABLE \"directors\"\n(\n    directorid  INTEGER not null\n        primary key,\n    d_quality   INTEGER not null,\n    avg_revenue INTEGER not null\n)"
  textKind: verbatim-ddl
  sourceVersion: 7c0f4f556f28e787eef6ed52ad2745f05124302c9405a977643ceb5f190ee431
  passageSha256: 3ed14ad7d5d990c620552aad61fdaf4fead784404791c0932bc4209f466a1982
  label: 'Original SQLite schema: directors'
- '@id': references/original-schema#movies
  '@type': Passage
  locator: sqlite_master#movies
  text: "CREATE TABLE \"movies\"\n(\n    movieid     INTEGER default 0 not null\n        primary key,\n    year        INTEGER           not null,\n    isEnglish   TEXT              not null,\n    country     TEXT              not null,\n    runningtime INTEGER           not null\n)"
  textKind: verbatim-ddl
  sourceVersion: 7c0f4f556f28e787eef6ed52ad2745f05124302c9405a977643ceb5f190ee431
  passageSha256: da71091e819025e1205d181e96c166975adb8858210e90b088be2b9e9c9f5678
  label: 'Original SQLite schema: movies'
- '@id': references/original-schema#movies2actors
  '@type': Passage
  locator: sqlite_master#movies2actors
  text: "CREATE TABLE \"movies2actors\"\n(\n    movieid  INTEGER not null\n        references movies\n            on update cascade on delete cascade,\n    actorid  INTEGER not null\n        references actors\n            on update cascade on delete cascade,\n    cast_num INTEGER not null,\n    primary key (movieid, actorid)\n)"
  textKind: verbatim-ddl
  sourceVersion: 7c0f4f556f28e787eef6ed52ad2745f05124302c9405a977643ceb5f190ee431
  passageSha256: 006def47281fb24d62b8b43b09b394591fb0d11287f73b9f24ec6e9bfb7b76e6
  label: 'Original SQLite schema: movies2actors'
- '@id': references/original-schema#movies2directors
  '@type': Passage
  locator: sqlite_master#movies2directors
  text: "CREATE TABLE \"movies2directors\"\n(\n    movieid    INTEGER not null\n        references movies\n            on update cascade on delete cascade,\n    directorid INTEGER not null\n        references directors\n            on update cascade on delete cascade,\n    genre      TEXT    not null,\n    primary key (movieid, directorid)\n)"
  textKind: verbatim-ddl
  sourceVersion: 7c0f4f556f28e787eef6ed52ad2745f05124302c9405a977643ceb5f190ee431
  passageSha256: 4803792b76b418aa0fb20b00540bf668afea6c4ae5db4105597e27ce93e66d59
  label: 'Original SQLite schema: movies2directors'
- '@id': references/original-schema#u2base
  '@type': Passage
  locator: sqlite_master#u2base
  text: "CREATE TABLE \"u2base\"\n(\n    userid  INTEGER default 0 not null\n        references users\n            on update cascade on delete cascade,\n    movieid INTEGER           not null\n        references movies\n            on update cascade on delete cascade,\n    rating  TEXT              not null,\n    primary key (userid, movieid)\n)"
  textKind: verbatim-ddl
  sourceVersion: 7c0f4f556f28e787eef6ed52ad2745f05124302c9405a977643ceb5f190ee431
  passageSha256: 7a230d813fe277a1f79ae22f16b458dba2432d5745872ba9932886af7307d113
  label: 'Original SQLite schema: u2base'
- '@id': references/original-schema#users
  '@type': Passage
  locator: sqlite_master#users
  text: "CREATE TABLE users\n(\n    userid     INTEGER default 0 not null\n        primary key,\n    age        TEXT    not null,\n    u_gender   TEXT    not null,\n    occupation TEXT   not null\n)"
  textKind: verbatim-ddl
  sourceVersion: 7c0f4f556f28e787eef6ed52ad2745f05124302c9405a977643ceb5f190ee431
  passageSha256: e146862facfd9abe777ec24af375c2df0407907eab09dd5d156fdadf43280bc2
  label: 'Original SQLite schema: users'
---

# Original SQLite schema

## actors

Locator: `sqlite_master#actors`

```text
CREATE TABLE "actors"
(
    actorid   INTEGER not null
        primary key,
    a_gender  TEXT    not null,
    a_quality INTEGER not null
)
```

## directors

Locator: `sqlite_master#directors`

```text
CREATE TABLE "directors"
(
    directorid  INTEGER not null
        primary key,
    d_quality   INTEGER not null,
    avg_revenue INTEGER not null
)
```

## movies

Locator: `sqlite_master#movies`

```text
CREATE TABLE "movies"
(
    movieid     INTEGER default 0 not null
        primary key,
    year        INTEGER           not null,
    isEnglish   TEXT              not null,
    country     TEXT              not null,
    runningtime INTEGER           not null
)
```

## movies2actors

Locator: `sqlite_master#movies2actors`

```text
CREATE TABLE "movies2actors"
(
    movieid  INTEGER not null
        references movies
            on update cascade on delete cascade,
    actorid  INTEGER not null
        references actors
            on update cascade on delete cascade,
    cast_num INTEGER not null,
    primary key (movieid, actorid)
)
```

## movies2directors

Locator: `sqlite_master#movies2directors`

```text
CREATE TABLE "movies2directors"
(
    movieid    INTEGER not null
        references movies
            on update cascade on delete cascade,
    directorid INTEGER not null
        references directors
            on update cascade on delete cascade,
    genre      TEXT    not null,
    primary key (movieid, directorid)
)
```

## u2base

Locator: `sqlite_master#u2base`

```text
CREATE TABLE "u2base"
(
    userid  INTEGER default 0 not null
        references users
            on update cascade on delete cascade,
    movieid INTEGER           not null
        references movies
            on update cascade on delete cascade,
    rating  TEXT              not null,
    primary key (userid, movieid)
)
```

## users

Locator: `sqlite_master#users`

```text
CREATE TABLE users
(
    userid     INTEGER default 0 not null
        primary key,
    age        TEXT    not null,
    u_gender   TEXT    not null,
    occupation TEXT   not null
)
```
