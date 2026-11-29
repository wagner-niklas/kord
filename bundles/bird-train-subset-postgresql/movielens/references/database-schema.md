---
type: reference
title: Declared PostgreSQL schema
description: The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#actors
  '@type': Passage
  locator: information_schema.columns#actors
  text: "CREATE TABLE \"actors\" (\n    \"actorid\" bigint NOT NULL,\n    \"a_gender\" text NOT NULL,\n    \"a_quality\" bigint NOT NULL,\n    PRIMARY KEY (\"actorid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 164bf4c85b7a360b6f68a523e80b3306946c0fa80719675e6db8a73013401362
  passageSha256: 7bcd43e273b4c24cfa2d3568621ece5bd3f32f6ea8e7b9e2b61fde90f60ed2df
  label: 'Declared PostgreSQL schema: actors'
- '@id': references/database-schema#directors
  '@type': Passage
  locator: information_schema.columns#directors
  text: "CREATE TABLE \"directors\" (\n    \"directorid\" bigint NOT NULL,\n    \"d_quality\" bigint NOT NULL,\n    \"avg_revenue\" bigint NOT NULL,\n    PRIMARY KEY (\"directorid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 164bf4c85b7a360b6f68a523e80b3306946c0fa80719675e6db8a73013401362
  passageSha256: d5c5a05290d580a129f13a43e104673f3fcabf56647f168e6f7cfeafd933fe17
  label: 'Declared PostgreSQL schema: directors'
- '@id': references/database-schema#movies
  '@type': Passage
  locator: information_schema.columns#movies
  text: "CREATE TABLE \"movies\" (\n    \"movieid\" bigint NOT NULL,\n    \"year\" bigint NOT NULL,\n    \"isenglish\" text NOT NULL,\n    \"country\" text NOT NULL,\n    \"runningtime\" bigint NOT NULL,\n    PRIMARY KEY (\"movieid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 164bf4c85b7a360b6f68a523e80b3306946c0fa80719675e6db8a73013401362
  passageSha256: 9a6bfb76852711676810af0f46c516d364a2dbdbc9ba79248aeedee5429d6ff7
  label: 'Declared PostgreSQL schema: movies'
- '@id': references/database-schema#movies2actors
  '@type': Passage
  locator: information_schema.columns#movies2actors
  text: "CREATE TABLE \"movies2actors\" (\n    \"movieid\" bigint NOT NULL,\n    \"actorid\" bigint NOT NULL,\n    \"cast_num\" bigint NOT NULL,\n    PRIMARY KEY (\"movieid\", \"actorid\"),\n    FOREIGN KEY (\"actorid\") REFERENCES \"actors\" (\"actorid\"),\n    FOREIGN KEY (\"movieid\") REFERENCES \"movies\" (\"movieid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 164bf4c85b7a360b6f68a523e80b3306946c0fa80719675e6db8a73013401362
  passageSha256: 2add68305e8e3aa03ed6597ce4db4de9ab1022f4fabfb78866e75387f8cd7d35
  label: 'Declared PostgreSQL schema: movies2actors'
- '@id': references/database-schema#movies2directors
  '@type': Passage
  locator: information_schema.columns#movies2directors
  text: "CREATE TABLE \"movies2directors\" (\n    \"movieid\" bigint NOT NULL,\n    \"directorid\" bigint NOT NULL,\n    \"genre\" text NOT NULL,\n    PRIMARY KEY (\"movieid\", \"directorid\"),\n    FOREIGN KEY (\"directorid\") REFERENCES \"directors\" (\"directorid\"),\n    FOREIGN KEY (\"movieid\") REFERENCES \"movies\" (\"movieid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 164bf4c85b7a360b6f68a523e80b3306946c0fa80719675e6db8a73013401362
  passageSha256: e6c7cc94464d5afba8bc270eaeefafa1926afa832353964376ab560b44e239e2
  label: 'Declared PostgreSQL schema: movies2directors'
- '@id': references/database-schema#u2base
  '@type': Passage
  locator: information_schema.columns#u2base
  text: "CREATE TABLE \"u2base\" (\n    \"userid\" bigint NOT NULL,\n    \"movieid\" bigint NOT NULL,\n    \"rating\" text NOT NULL,\n    PRIMARY KEY (\"userid\", \"movieid\"),\n    FOREIGN KEY (\"movieid\") REFERENCES \"movies\" (\"movieid\"),\n    FOREIGN KEY (\"userid\") REFERENCES \"users\" (\"userid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 164bf4c85b7a360b6f68a523e80b3306946c0fa80719675e6db8a73013401362
  passageSha256: b969b9e0b8b7d2cfe1c1cae0d7a96d93cc2024a4e2bba00db07e06e9493a3a38
  label: 'Declared PostgreSQL schema: u2base'
- '@id': references/database-schema#users
  '@type': Passage
  locator: information_schema.columns#users
  text: "CREATE TABLE \"users\" (\n    \"userid\" bigint NOT NULL,\n    \"age\" text NOT NULL,\n    \"u_gender\" text NOT NULL,\n    \"occupation\" text NOT NULL,\n    PRIMARY KEY (\"userid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 164bf4c85b7a360b6f68a523e80b3306946c0fa80719675e6db8a73013401362
  passageSha256: 008fb1be96a95190e25f9db4b463c7c316f677433fc764fa6f65aea210d2a7c9
  label: 'Declared PostgreSQL schema: users'
---

# Declared PostgreSQL schema

## actors

Locator: `information_schema.columns#actors`

```text
CREATE TABLE "actors" (
    "actorid" bigint NOT NULL,
    "a_gender" text NOT NULL,
    "a_quality" bigint NOT NULL,
    PRIMARY KEY ("actorid")
)
```

## directors

Locator: `information_schema.columns#directors`

```text
CREATE TABLE "directors" (
    "directorid" bigint NOT NULL,
    "d_quality" bigint NOT NULL,
    "avg_revenue" bigint NOT NULL,
    PRIMARY KEY ("directorid")
)
```

## movies

Locator: `information_schema.columns#movies`

```text
CREATE TABLE "movies" (
    "movieid" bigint NOT NULL,
    "year" bigint NOT NULL,
    "isenglish" text NOT NULL,
    "country" text NOT NULL,
    "runningtime" bigint NOT NULL,
    PRIMARY KEY ("movieid")
)
```

## movies2actors

Locator: `information_schema.columns#movies2actors`

```text
CREATE TABLE "movies2actors" (
    "movieid" bigint NOT NULL,
    "actorid" bigint NOT NULL,
    "cast_num" bigint NOT NULL,
    PRIMARY KEY ("movieid", "actorid"),
    FOREIGN KEY ("actorid") REFERENCES "actors" ("actorid"),
    FOREIGN KEY ("movieid") REFERENCES "movies" ("movieid")
)
```

## movies2directors

Locator: `information_schema.columns#movies2directors`

```text
CREATE TABLE "movies2directors" (
    "movieid" bigint NOT NULL,
    "directorid" bigint NOT NULL,
    "genre" text NOT NULL,
    PRIMARY KEY ("movieid", "directorid"),
    FOREIGN KEY ("directorid") REFERENCES "directors" ("directorid"),
    FOREIGN KEY ("movieid") REFERENCES "movies" ("movieid")
)
```

## u2base

Locator: `information_schema.columns#u2base`

```text
CREATE TABLE "u2base" (
    "userid" bigint NOT NULL,
    "movieid" bigint NOT NULL,
    "rating" text NOT NULL,
    PRIMARY KEY ("userid", "movieid"),
    FOREIGN KEY ("movieid") REFERENCES "movies" ("movieid"),
    FOREIGN KEY ("userid") REFERENCES "users" ("userid")
)
```

## users

Locator: `information_schema.columns#users`

```text
CREATE TABLE "users" (
    "userid" bigint NOT NULL,
    "age" text NOT NULL,
    "u_gender" text NOT NULL,
    "occupation" text NOT NULL,
    PRIMARY KEY ("userid")
)
```
