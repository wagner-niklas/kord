---
type: reference
title: Original SQLite schema
description: The CREATE TABLE statements of the database's original SQLite file university.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/university/
'@id': references/original-schema
'@type': Reference
isPartOf: ./
page: references/original-schema.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: original-schema
lifecycle: accepted
passage:
- '@id': references/original-schema#country
  '@type': Passage
  locator: sqlite_master#country
  text: "CREATE TABLE country\n(\n    id           INTEGER not null\n            primary key,\n    country_name TEXT default NULL\n)"
  textKind: verbatim-ddl
  sourceVersion: 295afab81225bea2df72f5b779e4da0b6c5fb691ff8f7e9f448ed20e54555e18
  passageSha256: a7b60896ae1fb3035b89e3ab7c300d9fdae12a4bf2e0ef057595d4339af838cd
  label: 'Original SQLite schema: country'
- '@id': references/original-schema#ranking-criteria
  '@type': Passage
  locator: sqlite_master#ranking_criteria
  text: "CREATE TABLE ranking_criteria\n(\n    id                INTEGER not null\n            primary key,\n    ranking_system_id INTEGER          default NULL,\n    criteria_name     TEXT default NULL,\n    foreign key (ranking_system_id) references ranking_system(id)\n)"
  textKind: verbatim-ddl
  sourceVersion: 295afab81225bea2df72f5b779e4da0b6c5fb691ff8f7e9f448ed20e54555e18
  passageSha256: 40b60616363fbbc78284d97ecd4f396382a003b83cab750de086139dbe3cf8c0
  label: 'Original SQLite schema: ranking-criteria'
- '@id': references/original-schema#ranking-system
  '@type': Passage
  locator: sqlite_master#ranking_system
  text: "CREATE TABLE ranking_system\n(\n    id          INTEGER not null\n            primary key,\n    system_name TEXT default NULL\n)"
  textKind: verbatim-ddl
  sourceVersion: 295afab81225bea2df72f5b779e4da0b6c5fb691ff8f7e9f448ed20e54555e18
  passageSha256: b960e59ec240aa0adef68dfcadd19c81c9132acf34a29d2ae54fb6f869d2a750
  label: 'Original SQLite schema: ranking-system'
- '@id': references/original-schema#university
  '@type': Passage
  locator: sqlite_master#university
  text: "CREATE TABLE university\n(\n    id              INTEGER not null\n            primary key,\n    country_id      INTEGER          default NULL,\n    university_name TEXT default NULL,\n    foreign key (country_id) references country(id)\n)"
  textKind: verbatim-ddl
  sourceVersion: 295afab81225bea2df72f5b779e4da0b6c5fb691ff8f7e9f448ed20e54555e18
  passageSha256: 32483ed6af11599e2bc39d4afa78afe3d775d8d12afc4fbddcdd7889d54d8c5c
  label: 'Original SQLite schema: university'
- '@id': references/original-schema#university-ranking-year
  '@type': Passage
  locator: sqlite_master#university_ranking_year
  text: "CREATE TABLE university_ranking_year\n(\n    university_id       INTEGER default NULL,\n    ranking_criteria_id INTEGER default NULL,\n    year                INTEGER default NULL,\n    score               INTEGER default NULL,\n    foreign key (ranking_criteria_id) references ranking_criteria(id),\n    foreign key (university_id) references university(id)\n)"
  textKind: verbatim-ddl
  sourceVersion: 295afab81225bea2df72f5b779e4da0b6c5fb691ff8f7e9f448ed20e54555e18
  passageSha256: 3fee48ed0c5180d3aa233609d65d2e518f5956131f0b48d65b20e7396bf3a951
  label: 'Original SQLite schema: university-ranking-year'
- '@id': references/original-schema#university-year
  '@type': Passage
  locator: sqlite_master#university_year
  text: "CREATE TABLE university_year\n(\n    university_id              INTEGER           default NULL,\n    year                       INTEGER           default NULL,\n    num_students               INTEGER           default NULL,\n    student_staff_ratio        REAL default NULL,\n    pct_international_students INTEGER           default NULL,\n    pct_female_students        INTEGER           default NULL,\n    foreign key (university_id) references university(id)\n)"
  textKind: verbatim-ddl
  sourceVersion: 295afab81225bea2df72f5b779e4da0b6c5fb691ff8f7e9f448ed20e54555e18
  passageSha256: d26775d46755b3f9d1d186ac01f7a920009697a81e47add22ddd4cb48b71e7fc
  label: 'Original SQLite schema: university-year'
---

# Original SQLite schema

## country

Locator: `sqlite_master#country`

```text
CREATE TABLE country
(
    id           INTEGER not null
            primary key,
    country_name TEXT default NULL
)
```

## ranking-criteria

Locator: `sqlite_master#ranking_criteria`

```text
CREATE TABLE ranking_criteria
(
    id                INTEGER not null
            primary key,
    ranking_system_id INTEGER          default NULL,
    criteria_name     TEXT default NULL,
    foreign key (ranking_system_id) references ranking_system(id)
)
```

## ranking-system

Locator: `sqlite_master#ranking_system`

```text
CREATE TABLE ranking_system
(
    id          INTEGER not null
            primary key,
    system_name TEXT default NULL
)
```

## university

Locator: `sqlite_master#university`

```text
CREATE TABLE university
(
    id              INTEGER not null
            primary key,
    country_id      INTEGER          default NULL,
    university_name TEXT default NULL,
    foreign key (country_id) references country(id)
)
```

## university-ranking-year

Locator: `sqlite_master#university_ranking_year`

```text
CREATE TABLE university_ranking_year
(
    university_id       INTEGER default NULL,
    ranking_criteria_id INTEGER default NULL,
    year                INTEGER default NULL,
    score               INTEGER default NULL,
    foreign key (ranking_criteria_id) references ranking_criteria(id),
    foreign key (university_id) references university(id)
)
```

## university-year

Locator: `sqlite_master#university_year`

```text
CREATE TABLE university_year
(
    university_id              INTEGER           default NULL,
    year                       INTEGER           default NULL,
    num_students               INTEGER           default NULL,
    student_staff_ratio        REAL default NULL,
    pct_international_students INTEGER           default NULL,
    pct_female_students        INTEGER           default NULL,
    foreign key (university_id) references university(id)
)
```
