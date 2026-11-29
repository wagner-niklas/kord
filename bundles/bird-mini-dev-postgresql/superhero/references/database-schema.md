---
type: reference
title: Declared PostgreSQL schema
description: The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#alignment
  '@type': Passage
  locator: information_schema.columns#alignment
  text: "CREATE TABLE \"alignment\" (\n    \"id\" bigint NOT NULL,\n    \"alignment\" text,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: da5bdff9ebfe28d699b1e0be02437daf3434579f6c4a71f42faeb589634b0968
  passageSha256: 88160d88cf2c6073ec02f02e1247ed348cc8cd234730d8bf393c00aa1f33f2b4
  label: 'Declared PostgreSQL schema: alignment'
- '@id': references/database-schema#attribute
  '@type': Passage
  locator: information_schema.columns#attribute
  text: "CREATE TABLE \"attribute\" (\n    \"id\" bigint NOT NULL,\n    \"attribute_name\" text,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: da5bdff9ebfe28d699b1e0be02437daf3434579f6c4a71f42faeb589634b0968
  passageSha256: a010f05ae2c3983bf3d0a095051717ca42f6d8afa2ba7f71b5bebb4458c83d8f
  label: 'Declared PostgreSQL schema: attribute'
- '@id': references/database-schema#colour
  '@type': Passage
  locator: information_schema.columns#colour
  text: "CREATE TABLE \"colour\" (\n    \"id\" bigint NOT NULL,\n    \"colour\" text,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: da5bdff9ebfe28d699b1e0be02437daf3434579f6c4a71f42faeb589634b0968
  passageSha256: 2babaf09beb55cbc38db9c5b96b596cccccbe8ef20db2012cc1517025601f5a0
  label: 'Declared PostgreSQL schema: colour'
- '@id': references/database-schema#gender
  '@type': Passage
  locator: information_schema.columns#gender
  text: "CREATE TABLE \"gender\" (\n    \"id\" bigint NOT NULL,\n    \"gender\" text,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: da5bdff9ebfe28d699b1e0be02437daf3434579f6c4a71f42faeb589634b0968
  passageSha256: 03251664a5681e015a4c022285d5c3fe2355f9ec6bd68f7fc0f5d8812585045d
  label: 'Declared PostgreSQL schema: gender'
- '@id': references/database-schema#hero-attribute
  '@type': Passage
  locator: information_schema.columns#hero_attribute
  text: "CREATE TABLE \"hero_attribute\" (\n    \"hero_id\" bigint,\n    \"attribute_id\" bigint,\n    \"attribute_value\" bigint,\n    FOREIGN KEY (\"attribute_id\") REFERENCES \"attribute\" (\"id\"),\n    FOREIGN KEY (\"hero_id\") REFERENCES \"superhero\" (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: da5bdff9ebfe28d699b1e0be02437daf3434579f6c4a71f42faeb589634b0968
  passageSha256: 9d6a8aa01c0c93553c00bf94b22b7d8f12ff6b9d8f2e39b3dc0c5820a0ee5de7
  label: 'Declared PostgreSQL schema: hero-attribute'
- '@id': references/database-schema#hero-power
  '@type': Passage
  locator: information_schema.columns#hero_power
  text: "CREATE TABLE \"hero_power\" (\n    \"hero_id\" bigint,\n    \"power_id\" bigint,\n    FOREIGN KEY (\"hero_id\") REFERENCES \"superhero\" (\"id\"),\n    FOREIGN KEY (\"power_id\") REFERENCES \"superpower\" (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: da5bdff9ebfe28d699b1e0be02437daf3434579f6c4a71f42faeb589634b0968
  passageSha256: babd3d4ffd60e192a4ff0764fd3d586d3bb55c8d930e305a9a23018616b4daba
  label: 'Declared PostgreSQL schema: hero-power'
- '@id': references/database-schema#publisher
  '@type': Passage
  locator: information_schema.columns#publisher
  text: "CREATE TABLE \"publisher\" (\n    \"id\" bigint NOT NULL,\n    \"publisher_name\" text,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: da5bdff9ebfe28d699b1e0be02437daf3434579f6c4a71f42faeb589634b0968
  passageSha256: 15f7a43e9136fc78466544668160579ea9a6eaa07fa25961fa7f714859d1a576
  label: 'Declared PostgreSQL schema: publisher'
- '@id': references/database-schema#race
  '@type': Passage
  locator: information_schema.columns#race
  text: "CREATE TABLE \"race\" (\n    \"id\" bigint NOT NULL,\n    \"race\" text,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: da5bdff9ebfe28d699b1e0be02437daf3434579f6c4a71f42faeb589634b0968
  passageSha256: 5ad2bec66a7bcb6a0e3e6859c232149fb64d8e233ac6ee25f63ad7cc6c32c0dc
  label: 'Declared PostgreSQL schema: race'
- '@id': references/database-schema#superhero
  '@type': Passage
  locator: information_schema.columns#superhero
  text: "CREATE TABLE \"superhero\" (\n    \"id\" bigint NOT NULL,\n    \"superhero_name\" text,\n    \"full_name\" text,\n    \"gender_id\" bigint,\n    \"eye_colour_id\" bigint,\n    \"hair_colour_id\" bigint,\n    \"skin_colour_id\" bigint,\n    \"race_id\" bigint,\n    \"publisher_id\" bigint,\n    \"alignment_id\" bigint,\n    \"height_cm\" bigint,\n    \"weight_kg\" bigint,\n    PRIMARY KEY (\"id\"),\n    FOREIGN KEY (\"alignment_id\") REFERENCES \"alignment\" (\"id\"),\n    FOREIGN KEY (\"eye_colour_id\") REFERENCES \"colour\" (\"id\"),\n    FOREIGN KEY (\"gender_id\") REFERENCES \"gender\" (\"id\"),\n    FOREIGN KEY (\"hair_colour_id\") REFERENCES \"colour\" (\"id\"),\n    FOREIGN KEY (\"publisher_id\") REFERENCES \"publisher\" (\"id\"),\n    FOREIGN KEY (\"race_id\") REFERENCES \"race\" (\"id\"),\n    FOREIGN KEY (\"skin_colour_id\") REFERENCES \"colour\" (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: da5bdff9ebfe28d699b1e0be02437daf3434579f6c4a71f42faeb589634b0968
  passageSha256: 633f544fd9d31d63d8ec18d25e04825a071217fa91e3adcc4a62aeff4342f569
  label: 'Declared PostgreSQL schema: superhero'
- '@id': references/database-schema#superpower
  '@type': Passage
  locator: information_schema.columns#superpower
  text: "CREATE TABLE \"superpower\" (\n    \"id\" bigint NOT NULL,\n    \"power_name\" text,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: da5bdff9ebfe28d699b1e0be02437daf3434579f6c4a71f42faeb589634b0968
  passageSha256: 31a06264e673702d50c39dbe1fc771d5afe54ce2f972d061941c865a9bd5e89d
  label: 'Declared PostgreSQL schema: superpower'
---

# Declared PostgreSQL schema

## alignment

Locator: `information_schema.columns#alignment`

```text
CREATE TABLE "alignment" (
    "id" bigint NOT NULL,
    "alignment" text,
    PRIMARY KEY ("id")
)
```

## attribute

Locator: `information_schema.columns#attribute`

```text
CREATE TABLE "attribute" (
    "id" bigint NOT NULL,
    "attribute_name" text,
    PRIMARY KEY ("id")
)
```

## colour

Locator: `information_schema.columns#colour`

```text
CREATE TABLE "colour" (
    "id" bigint NOT NULL,
    "colour" text,
    PRIMARY KEY ("id")
)
```

## gender

Locator: `information_schema.columns#gender`

```text
CREATE TABLE "gender" (
    "id" bigint NOT NULL,
    "gender" text,
    PRIMARY KEY ("id")
)
```

## hero-attribute

Locator: `information_schema.columns#hero_attribute`

```text
CREATE TABLE "hero_attribute" (
    "hero_id" bigint,
    "attribute_id" bigint,
    "attribute_value" bigint,
    FOREIGN KEY ("attribute_id") REFERENCES "attribute" ("id"),
    FOREIGN KEY ("hero_id") REFERENCES "superhero" ("id")
)
```

## hero-power

Locator: `information_schema.columns#hero_power`

```text
CREATE TABLE "hero_power" (
    "hero_id" bigint,
    "power_id" bigint,
    FOREIGN KEY ("hero_id") REFERENCES "superhero" ("id"),
    FOREIGN KEY ("power_id") REFERENCES "superpower" ("id")
)
```

## publisher

Locator: `information_schema.columns#publisher`

```text
CREATE TABLE "publisher" (
    "id" bigint NOT NULL,
    "publisher_name" text,
    PRIMARY KEY ("id")
)
```

## race

Locator: `information_schema.columns#race`

```text
CREATE TABLE "race" (
    "id" bigint NOT NULL,
    "race" text,
    PRIMARY KEY ("id")
)
```

## superhero

Locator: `information_schema.columns#superhero`

```text
CREATE TABLE "superhero" (
    "id" bigint NOT NULL,
    "superhero_name" text,
    "full_name" text,
    "gender_id" bigint,
    "eye_colour_id" bigint,
    "hair_colour_id" bigint,
    "skin_colour_id" bigint,
    "race_id" bigint,
    "publisher_id" bigint,
    "alignment_id" bigint,
    "height_cm" bigint,
    "weight_kg" bigint,
    PRIMARY KEY ("id"),
    FOREIGN KEY ("alignment_id") REFERENCES "alignment" ("id"),
    FOREIGN KEY ("eye_colour_id") REFERENCES "colour" ("id"),
    FOREIGN KEY ("gender_id") REFERENCES "gender" ("id"),
    FOREIGN KEY ("hair_colour_id") REFERENCES "colour" ("id"),
    FOREIGN KEY ("publisher_id") REFERENCES "publisher" ("id"),
    FOREIGN KEY ("race_id") REFERENCES "race" ("id"),
    FOREIGN KEY ("skin_colour_id") REFERENCES "colour" ("id")
)
```

## superpower

Locator: `information_schema.columns#superpower`

```text
CREATE TABLE "superpower" (
    "id" bigint NOT NULL,
    "power_name" text,
    PRIMARY KEY ("id")
)
```
