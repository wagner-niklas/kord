---
type: reference
title: Original SQLite schema
description: The CREATE TABLE statements of the database's original SQLite file cookbook.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cookbook/
'@id': references/original-schema
'@type': Reference
isPartOf: ./
page: references/original-schema.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: original-schema
lifecycle: accepted
passage:
- '@id': references/original-schema#ingredient
  '@type': Passage
  locator: sqlite_master#Ingredient
  text: "CREATE TABLE Ingredient\n(\n    ingredient_id INTEGER\n            primary key,\n    category      TEXT,\n    name          TEXT,\n    plural        TEXT\n)"
  textKind: verbatim-ddl
  sourceVersion: bff5b9b84f633be89f7954eb4067e246f4ba7441ad4ffb33374ca8a8efe206da
  passageSha256: 0621cee9840c4f24e1482bf889458b37e34abd62cb5643762505d15e2766dcf5
  label: 'Original SQLite schema: ingredient'
- '@id': references/original-schema#nutrition
  '@type': Passage
  locator: sqlite_master#Nutrition
  text: "CREATE TABLE Nutrition\n(\n    recipe_id     INTEGER\n            primary key,\n    protein       REAL,\n    carbo         REAL,\n    alcohol       REAL,\n    total_fat     REAL,\n    sat_fat       REAL,\n    cholestrl     REAL,\n    sodium        REAL,\n    iron          REAL,\n    vitamin_c     REAL,\n    vitamin_a     REAL,\n    fiber         REAL,\n    pcnt_cal_carb REAL,\n    pcnt_cal_fat  REAL,\n    pcnt_cal_prot REAL,\n    calories      REAL,\n    foreign key (recipe_id) references Recipe(recipe_id)\n)"
  textKind: verbatim-ddl
  sourceVersion: bff5b9b84f633be89f7954eb4067e246f4ba7441ad4ffb33374ca8a8efe206da
  passageSha256: 825809cf9802a2dc1984d854a10cabdbcfdeaf53d130ea7e747e777c1d6f9b34
  label: 'Original SQLite schema: nutrition'
- '@id': references/original-schema#quantity
  '@type': Passage
  locator: sqlite_master#Quantity
  text: "CREATE TABLE Quantity\n(\n    quantity_id   INTEGER\n            primary key,\n    recipe_id     INTEGER,\n    ingredient_id INTEGER,\n    max_qty       REAL,\n    min_qty       REAL,\n    unit          TEXT,\n    preparation   TEXT,\n    optional      TEXT,\n    foreign key (recipe_id) references Recipe(recipe_id),\n    foreign key (ingredient_id) references Ingredient(ingredient_id),\n    foreign key (recipe_id) references Nutrition(recipe_id)\n)"
  textKind: verbatim-ddl
  sourceVersion: bff5b9b84f633be89f7954eb4067e246f4ba7441ad4ffb33374ca8a8efe206da
  passageSha256: 0498a019cf40fb7bde90dce9267822997deb9358708647589e7c0a826b93b508
  label: 'Original SQLite schema: quantity'
- '@id': references/original-schema#recipe
  '@type': Passage
  locator: sqlite_master#Recipe
  text: "CREATE TABLE Recipe\n(\n    recipe_id  INTEGER\n            primary key,\n    title      TEXT,\n    subtitle   TEXT,\n    servings   INTEGER,\n    yield_unit TEXT,\n    prep_min   INTEGER,\n    cook_min   INTEGER,\n    stnd_min   INTEGER,\n    source     TEXT,\n    intro      TEXT,\n    directions TEXT\n)"
  textKind: verbatim-ddl
  sourceVersion: bff5b9b84f633be89f7954eb4067e246f4ba7441ad4ffb33374ca8a8efe206da
  passageSha256: 9229a6099395b16180ce9e2e845776fa95d3e53de02e0492305473b9359854c9
  label: 'Original SQLite schema: recipe'
---

# Original SQLite schema

## ingredient

Locator: `sqlite_master#Ingredient`

```text
CREATE TABLE Ingredient
(
    ingredient_id INTEGER
            primary key,
    category      TEXT,
    name          TEXT,
    plural        TEXT
)
```

## nutrition

Locator: `sqlite_master#Nutrition`

```text
CREATE TABLE Nutrition
(
    recipe_id     INTEGER
            primary key,
    protein       REAL,
    carbo         REAL,
    alcohol       REAL,
    total_fat     REAL,
    sat_fat       REAL,
    cholestrl     REAL,
    sodium        REAL,
    iron          REAL,
    vitamin_c     REAL,
    vitamin_a     REAL,
    fiber         REAL,
    pcnt_cal_carb REAL,
    pcnt_cal_fat  REAL,
    pcnt_cal_prot REAL,
    calories      REAL,
    foreign key (recipe_id) references Recipe(recipe_id)
)
```

## quantity

Locator: `sqlite_master#Quantity`

```text
CREATE TABLE Quantity
(
    quantity_id   INTEGER
            primary key,
    recipe_id     INTEGER,
    ingredient_id INTEGER,
    max_qty       REAL,
    min_qty       REAL,
    unit          TEXT,
    preparation   TEXT,
    optional      TEXT,
    foreign key (recipe_id) references Recipe(recipe_id),
    foreign key (ingredient_id) references Ingredient(ingredient_id),
    foreign key (recipe_id) references Nutrition(recipe_id)
)
```

## recipe

Locator: `sqlite_master#Recipe`

```text
CREATE TABLE Recipe
(
    recipe_id  INTEGER
            primary key,
    title      TEXT,
    subtitle   TEXT,
    servings   INTEGER,
    yield_unit TEXT,
    prep_min   INTEGER,
    cook_min   INTEGER,
    stnd_min   INTEGER,
    source     TEXT,
    intro      TEXT,
    directions TEXT
)
```
