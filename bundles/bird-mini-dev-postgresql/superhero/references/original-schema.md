---
type: reference
title: Original SQLite schema
description: The CREATE TABLE statements of the database's original SQLite file superhero.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': references/original-schema
'@type': Reference
isPartOf: ./
page: references/original-schema.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: original-schema
lifecycle: accepted
passage:
- '@id': references/original-schema#alignment
  '@type': Passage
  locator: sqlite_master#alignment
  text: "CREATE TABLE alignment\n(\n    id        INTEGER not null\n            primary key,\n    alignment TEXT default NULL\n)"
  textKind: verbatim-ddl
  sourceVersion: 75e94a2c3236ee3bb2c01fb97a1c4b4c1c269bcefd4eab1d04be323d2d0825b1
  passageSha256: 72b137bdb10cf3b7289e4eee3729ecef8597511620a3dc4394e5a0bfc9d04d6b
  label: 'Original SQLite schema: alignment'
- '@id': references/original-schema#attribute
  '@type': Passage
  locator: sqlite_master#attribute
  text: "CREATE TABLE attribute\n(\n    id             INTEGER not null\n            primary key,\n    attribute_name TEXT default NULL\n)"
  textKind: verbatim-ddl
  sourceVersion: 75e94a2c3236ee3bb2c01fb97a1c4b4c1c269bcefd4eab1d04be323d2d0825b1
  passageSha256: a9ebe9e1a168db10b7fa8e0682b57b52d3d9c7a79f2688f20de4fd31ba7137cb
  label: 'Original SQLite schema: attribute'
- '@id': references/original-schema#colour
  '@type': Passage
  locator: sqlite_master#colour
  text: "CREATE TABLE colour\n(\n    id     INTEGER not null\n            primary key,\n    colour TEXT default NULL\n)"
  textKind: verbatim-ddl
  sourceVersion: 75e94a2c3236ee3bb2c01fb97a1c4b4c1c269bcefd4eab1d04be323d2d0825b1
  passageSha256: 49de7eb569a05ee52df9ed6337296bb54a8baaf896533854fcedf1cca09d0457
  label: 'Original SQLite schema: colour'
- '@id': references/original-schema#gender
  '@type': Passage
  locator: sqlite_master#gender
  text: "CREATE TABLE gender\n(\n    id     INTEGER not null\n            primary key,\n    gender TEXT default NULL\n)"
  textKind: verbatim-ddl
  sourceVersion: 75e94a2c3236ee3bb2c01fb97a1c4b4c1c269bcefd4eab1d04be323d2d0825b1
  passageSha256: f0f4fac7e577a481df17ca8f3f5f90b2779a6d262233718a499333a244920af2
  label: 'Original SQLite schema: gender'
- '@id': references/original-schema#hero-attribute
  '@type': Passage
  locator: sqlite_master#hero_attribute
  text: "CREATE TABLE hero_attribute\n(\n    hero_id         INTEGER default NULL,\n    attribute_id    INTEGER default NULL,\n    attribute_value INTEGER default NULL,\n    foreign key (attribute_id) references attribute(id),\n    foreign key (hero_id) references superhero(id)\n)"
  textKind: verbatim-ddl
  sourceVersion: 75e94a2c3236ee3bb2c01fb97a1c4b4c1c269bcefd4eab1d04be323d2d0825b1
  passageSha256: 5f63ed85140d98d3a2092302509c6f37ea8b871d824a9b0c6e0455ec04a0476c
  label: 'Original SQLite schema: hero-attribute'
- '@id': references/original-schema#hero-power
  '@type': Passage
  locator: sqlite_master#hero_power
  text: "CREATE TABLE hero_power\n(\n    hero_id  INTEGER default NULL,\n    power_id INTEGER default NULL,\n    foreign key (hero_id) references superhero(id),\n    foreign key (power_id) references superpower(id)\n)"
  textKind: verbatim-ddl
  sourceVersion: 75e94a2c3236ee3bb2c01fb97a1c4b4c1c269bcefd4eab1d04be323d2d0825b1
  passageSha256: e0772ee3ac9031a7c6992cff84b959412ab61c92cce071d6937fb8e8bfe27a1a
  label: 'Original SQLite schema: hero-power'
- '@id': references/original-schema#publisher
  '@type': Passage
  locator: sqlite_master#publisher
  text: "CREATE TABLE publisher\n(\n    id             INTEGER not null\n            primary key,\n    publisher_name TEXT default NULL\n)"
  textKind: verbatim-ddl
  sourceVersion: 75e94a2c3236ee3bb2c01fb97a1c4b4c1c269bcefd4eab1d04be323d2d0825b1
  passageSha256: 0478deda778d1ff64970cd1de319501476a509f9338133413b2fbd8bac00d9f9
  label: 'Original SQLite schema: publisher'
- '@id': references/original-schema#race
  '@type': Passage
  locator: sqlite_master#race
  text: "CREATE TABLE race\n(\n    id   INTEGER not null\n            primary key,\n    race TEXT default NULL\n)"
  textKind: verbatim-ddl
  sourceVersion: 75e94a2c3236ee3bb2c01fb97a1c4b4c1c269bcefd4eab1d04be323d2d0825b1
  passageSha256: 1af06ecb84615bfeec70d82df9a454f361107f4a4c48720a5cccdac9c6d75731
  label: 'Original SQLite schema: race'
- '@id': references/original-schema#superhero
  '@type': Passage
  locator: sqlite_master#superhero
  text: "CREATE TABLE superhero\n(\n    id             INTEGER not null\n            primary key,\n    superhero_name TEXT default NULL,\n    full_name      TEXT default NULL,\n    gender_id      INTEGER          default NULL,\n    eye_colour_id  INTEGER          default NULL,\n    hair_colour_id INTEGER          default NULL,\n    skin_colour_id INTEGER          default NULL,\n    race_id        INTEGER          default NULL,\n    publisher_id   INTEGER          default NULL,\n    alignment_id   INTEGER          default NULL,\n    height_cm      INTEGER          default NULL,\n    weight_kg      INTEGER          default NULL,\n    foreign key (alignment_id) references alignment(id),\n    foreign key (eye_colour_id) references colour(id),\n    foreign key (gender_id) references gender(id),\n    foreign key (hair_colour_id) references colour(id),\n    foreign key (publisher_id) references publisher(id),\n    foreign key (race_id) references race(id),\n    foreign key (skin_colour_id) references colour(id)\n)"
  textKind: verbatim-ddl
  sourceVersion: 75e94a2c3236ee3bb2c01fb97a1c4b4c1c269bcefd4eab1d04be323d2d0825b1
  passageSha256: 63c010701fd8680a44772d1152bc79ba7c68ad7a7f61343985a2a40370512490
  label: 'Original SQLite schema: superhero'
- '@id': references/original-schema#superpower
  '@type': Passage
  locator: sqlite_master#superpower
  text: "CREATE TABLE superpower\n(\n    id         INTEGER not null\n            primary key,\n    power_name TEXT default NULL\n)"
  textKind: verbatim-ddl
  sourceVersion: 75e94a2c3236ee3bb2c01fb97a1c4b4c1c269bcefd4eab1d04be323d2d0825b1
  passageSha256: 743f59c5b19c5b3c57a95019455745355048770b4b962f34ebdaccfb2dace705
  label: 'Original SQLite schema: superpower'
---

# Original SQLite schema

## alignment

Locator: `sqlite_master#alignment`

```text
CREATE TABLE alignment
(
    id        INTEGER not null
            primary key,
    alignment TEXT default NULL
)
```

## attribute

Locator: `sqlite_master#attribute`

```text
CREATE TABLE attribute
(
    id             INTEGER not null
            primary key,
    attribute_name TEXT default NULL
)
```

## colour

Locator: `sqlite_master#colour`

```text
CREATE TABLE colour
(
    id     INTEGER not null
            primary key,
    colour TEXT default NULL
)
```

## gender

Locator: `sqlite_master#gender`

```text
CREATE TABLE gender
(
    id     INTEGER not null
            primary key,
    gender TEXT default NULL
)
```

## hero-attribute

Locator: `sqlite_master#hero_attribute`

```text
CREATE TABLE hero_attribute
(
    hero_id         INTEGER default NULL,
    attribute_id    INTEGER default NULL,
    attribute_value INTEGER default NULL,
    foreign key (attribute_id) references attribute(id),
    foreign key (hero_id) references superhero(id)
)
```

## hero-power

Locator: `sqlite_master#hero_power`

```text
CREATE TABLE hero_power
(
    hero_id  INTEGER default NULL,
    power_id INTEGER default NULL,
    foreign key (hero_id) references superhero(id),
    foreign key (power_id) references superpower(id)
)
```

## publisher

Locator: `sqlite_master#publisher`

```text
CREATE TABLE publisher
(
    id             INTEGER not null
            primary key,
    publisher_name TEXT default NULL
)
```

## race

Locator: `sqlite_master#race`

```text
CREATE TABLE race
(
    id   INTEGER not null
            primary key,
    race TEXT default NULL
)
```

## superhero

Locator: `sqlite_master#superhero`

```text
CREATE TABLE superhero
(
    id             INTEGER not null
            primary key,
    superhero_name TEXT default NULL,
    full_name      TEXT default NULL,
    gender_id      INTEGER          default NULL,
    eye_colour_id  INTEGER          default NULL,
    hair_colour_id INTEGER          default NULL,
    skin_colour_id INTEGER          default NULL,
    race_id        INTEGER          default NULL,
    publisher_id   INTEGER          default NULL,
    alignment_id   INTEGER          default NULL,
    height_cm      INTEGER          default NULL,
    weight_kg      INTEGER          default NULL,
    foreign key (alignment_id) references alignment(id),
    foreign key (eye_colour_id) references colour(id),
    foreign key (gender_id) references gender(id),
    foreign key (hair_colour_id) references colour(id),
    foreign key (publisher_id) references publisher(id),
    foreign key (race_id) references race(id),
    foreign key (skin_colour_id) references colour(id)
)
```

## superpower

Locator: `sqlite_master#superpower`

```text
CREATE TABLE superpower
(
    id         INTEGER not null
            primary key,
    power_name TEXT default NULL
)
```
