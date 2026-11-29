---
type: reference
title: Declared PostgreSQL schema
description: The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cookbook/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#ingredient
  '@type': Passage
  locator: information_schema.columns#ingredient
  text: "CREATE TABLE \"ingredient\" (\n    \"ingredient_id\" bigint NOT NULL,\n    \"category\" text,\n    \"name\" text,\n    \"plural\" text,\n    PRIMARY KEY (\"ingredient_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: ee76d27e104c1b31993332a6024cbe12e7f4a762f588d1993e752db5fee98a43
  passageSha256: b41737ac4f61b217738d638d0f493388de54f48dff1e72ea444f316260f80837
  label: 'Declared PostgreSQL schema: ingredient'
- '@id': references/database-schema#nutrition
  '@type': Passage
  locator: information_schema.columns#nutrition
  text: "CREATE TABLE \"nutrition\" (\n    \"recipe_id\" bigint NOT NULL,\n    \"protein\" real,\n    \"carbo\" real,\n    \"alcohol\" real,\n    \"total_fat\" real,\n    \"sat_fat\" real,\n    \"cholestrl\" real,\n    \"sodium\" real,\n    \"iron\" real,\n    \"vitamin_c\" real,\n    \"vitamin_a\" real,\n    \"fiber\" real,\n    \"pcnt_cal_carb\" real,\n    \"pcnt_cal_fat\" real,\n    \"pcnt_cal_prot\" real,\n    \"calories\" real,\n    PRIMARY KEY (\"recipe_id\"),\n    FOREIGN KEY (\"recipe_id\") REFERENCES \"recipe\" (\"recipe_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: ee76d27e104c1b31993332a6024cbe12e7f4a762f588d1993e752db5fee98a43
  passageSha256: f05c97cb95fb47a7b1b8b71554020ef360c2fd8d04e5f8e41dad0fa144df44a7
  label: 'Declared PostgreSQL schema: nutrition'
- '@id': references/database-schema#quantity
  '@type': Passage
  locator: information_schema.columns#quantity
  text: "CREATE TABLE \"quantity\" (\n    \"quantity_id\" bigint NOT NULL,\n    \"recipe_id\" bigint,\n    \"ingredient_id\" bigint,\n    \"max_qty\" real,\n    \"min_qty\" real,\n    \"unit\" text,\n    \"preparation\" text,\n    \"optional\" text,\n    PRIMARY KEY (\"quantity_id\"),\n    FOREIGN KEY (\"recipe_id\") REFERENCES \"nutrition\" (\"recipe_id\"),\n    FOREIGN KEY (\"ingredient_id\") REFERENCES \"ingredient\" (\"ingredient_id\"),\n    FOREIGN KEY (\"recipe_id\") REFERENCES \"recipe\" (\"recipe_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: ee76d27e104c1b31993332a6024cbe12e7f4a762f588d1993e752db5fee98a43
  passageSha256: f6c9e5a786b100288940fd1523128b2bba4b34cbf41036f70a497f9328b532ae
  label: 'Declared PostgreSQL schema: quantity'
- '@id': references/database-schema#recipe
  '@type': Passage
  locator: information_schema.columns#recipe
  text: "CREATE TABLE \"recipe\" (\n    \"recipe_id\" bigint NOT NULL,\n    \"title\" text,\n    \"subtitle\" text,\n    \"servings\" bigint,\n    \"yield_unit\" text,\n    \"prep_min\" bigint,\n    \"cook_min\" bigint,\n    \"stnd_min\" bigint,\n    \"source\" text,\n    \"intro\" text,\n    \"directions\" text,\n    PRIMARY KEY (\"recipe_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: ee76d27e104c1b31993332a6024cbe12e7f4a762f588d1993e752db5fee98a43
  passageSha256: 2338cab6c72c835d964f25cc1452dd9af866e741f0bcff53e905ecc0233f39fe
  label: 'Declared PostgreSQL schema: recipe'
---

# Declared PostgreSQL schema

## ingredient

Locator: `information_schema.columns#ingredient`

```text
CREATE TABLE "ingredient" (
    "ingredient_id" bigint NOT NULL,
    "category" text,
    "name" text,
    "plural" text,
    PRIMARY KEY ("ingredient_id")
)
```

## nutrition

Locator: `information_schema.columns#nutrition`

```text
CREATE TABLE "nutrition" (
    "recipe_id" bigint NOT NULL,
    "protein" real,
    "carbo" real,
    "alcohol" real,
    "total_fat" real,
    "sat_fat" real,
    "cholestrl" real,
    "sodium" real,
    "iron" real,
    "vitamin_c" real,
    "vitamin_a" real,
    "fiber" real,
    "pcnt_cal_carb" real,
    "pcnt_cal_fat" real,
    "pcnt_cal_prot" real,
    "calories" real,
    PRIMARY KEY ("recipe_id"),
    FOREIGN KEY ("recipe_id") REFERENCES "recipe" ("recipe_id")
)
```

## quantity

Locator: `information_schema.columns#quantity`

```text
CREATE TABLE "quantity" (
    "quantity_id" bigint NOT NULL,
    "recipe_id" bigint,
    "ingredient_id" bigint,
    "max_qty" real,
    "min_qty" real,
    "unit" text,
    "preparation" text,
    "optional" text,
    PRIMARY KEY ("quantity_id"),
    FOREIGN KEY ("recipe_id") REFERENCES "nutrition" ("recipe_id"),
    FOREIGN KEY ("ingredient_id") REFERENCES "ingredient" ("ingredient_id"),
    FOREIGN KEY ("recipe_id") REFERENCES "recipe" ("recipe_id")
)
```

## recipe

Locator: `information_schema.columns#recipe`

```text
CREATE TABLE "recipe" (
    "recipe_id" bigint NOT NULL,
    "title" text,
    "subtitle" text,
    "servings" bigint,
    "yield_unit" text,
    "prep_min" bigint,
    "cook_min" bigint,
    "stnd_min" bigint,
    "source" text,
    "intro" text,
    "directions" text,
    PRIMARY KEY ("recipe_id")
)
```
