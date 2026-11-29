---
type: reference
title: Declared PostgreSQL schema
description: The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/university/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#country
  '@type': Passage
  locator: information_schema.columns#country
  text: "CREATE TABLE \"country\" (\n    \"id\" bigint NOT NULL,\n    \"country_name\" text,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 1ed43342e78a3ede75bdcea3210dad809487fe8dbdc1f12c4e39ea4f7681a913
  passageSha256: c1a24704358cf2107b5218da1ae685dab4a1c79b0630ad03f9a9066e30ba547d
  label: 'Declared PostgreSQL schema: country'
- '@id': references/database-schema#ranking-criteria
  '@type': Passage
  locator: information_schema.columns#ranking_criteria
  text: "CREATE TABLE \"ranking_criteria\" (\n    \"id\" bigint NOT NULL,\n    \"ranking_system_id\" bigint,\n    \"criteria_name\" text,\n    PRIMARY KEY (\"id\"),\n    FOREIGN KEY (\"ranking_system_id\") REFERENCES \"ranking_system\" (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 1ed43342e78a3ede75bdcea3210dad809487fe8dbdc1f12c4e39ea4f7681a913
  passageSha256: 096b82d8c12e9738862986a21d0f21ba4b53f76d98c677f9f432a94c63c38fba
  label: 'Declared PostgreSQL schema: ranking-criteria'
- '@id': references/database-schema#ranking-system
  '@type': Passage
  locator: information_schema.columns#ranking_system
  text: "CREATE TABLE \"ranking_system\" (\n    \"id\" bigint NOT NULL,\n    \"system_name\" text,\n    PRIMARY KEY (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 1ed43342e78a3ede75bdcea3210dad809487fe8dbdc1f12c4e39ea4f7681a913
  passageSha256: 3e1a0e0a023fcec0e3b3d3d52820f6c14c9293f7f326b59cf60b073bfb698496
  label: 'Declared PostgreSQL schema: ranking-system'
- '@id': references/database-schema#university
  '@type': Passage
  locator: information_schema.columns#university
  text: "CREATE TABLE \"university\" (\n    \"id\" bigint NOT NULL,\n    \"country_id\" bigint,\n    \"university_name\" text,\n    PRIMARY KEY (\"id\"),\n    FOREIGN KEY (\"country_id\") REFERENCES \"country\" (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 1ed43342e78a3ede75bdcea3210dad809487fe8dbdc1f12c4e39ea4f7681a913
  passageSha256: 4b39aad1404e9a1dd944e24b9540d6c8a43117ac0f12391a5ab8ec571f0fd620
  label: 'Declared PostgreSQL schema: university'
- '@id': references/database-schema#university-ranking-year
  '@type': Passage
  locator: information_schema.columns#university_ranking_year
  text: "CREATE TABLE \"university_ranking_year\" (\n    \"university_id\" bigint,\n    \"ranking_criteria_id\" bigint,\n    \"year\" bigint,\n    \"score\" bigint,\n    FOREIGN KEY (\"university_id\") REFERENCES \"university\" (\"id\"),\n    FOREIGN KEY (\"ranking_criteria_id\") REFERENCES \"ranking_criteria\" (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 1ed43342e78a3ede75bdcea3210dad809487fe8dbdc1f12c4e39ea4f7681a913
  passageSha256: c40b6323905024fd8125738bccdcdf284bd52291dcef66f678665e62d8c2b75d
  label: 'Declared PostgreSQL schema: university-ranking-year'
- '@id': references/database-schema#university-year
  '@type': Passage
  locator: information_schema.columns#university_year
  text: "CREATE TABLE \"university_year\" (\n    \"university_id\" bigint,\n    \"year\" bigint,\n    \"num_students\" bigint,\n    \"student_staff_ratio\" real,\n    \"pct_international_students\" bigint,\n    \"pct_female_students\" bigint,\n    FOREIGN KEY (\"university_id\") REFERENCES \"university\" (\"id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 1ed43342e78a3ede75bdcea3210dad809487fe8dbdc1f12c4e39ea4f7681a913
  passageSha256: 093aac1b377179856569337f6eaca2ebc30e60b35dae67719a5b1e7bf4be169e
  label: 'Declared PostgreSQL schema: university-year'
---

# Declared PostgreSQL schema

## country

Locator: `information_schema.columns#country`

```text
CREATE TABLE "country" (
    "id" bigint NOT NULL,
    "country_name" text,
    PRIMARY KEY ("id")
)
```

## ranking-criteria

Locator: `information_schema.columns#ranking_criteria`

```text
CREATE TABLE "ranking_criteria" (
    "id" bigint NOT NULL,
    "ranking_system_id" bigint,
    "criteria_name" text,
    PRIMARY KEY ("id"),
    FOREIGN KEY ("ranking_system_id") REFERENCES "ranking_system" ("id")
)
```

## ranking-system

Locator: `information_schema.columns#ranking_system`

```text
CREATE TABLE "ranking_system" (
    "id" bigint NOT NULL,
    "system_name" text,
    PRIMARY KEY ("id")
)
```

## university

Locator: `information_schema.columns#university`

```text
CREATE TABLE "university" (
    "id" bigint NOT NULL,
    "country_id" bigint,
    "university_name" text,
    PRIMARY KEY ("id"),
    FOREIGN KEY ("country_id") REFERENCES "country" ("id")
)
```

## university-ranking-year

Locator: `information_schema.columns#university_ranking_year`

```text
CREATE TABLE "university_ranking_year" (
    "university_id" bigint,
    "ranking_criteria_id" bigint,
    "year" bigint,
    "score" bigint,
    FOREIGN KEY ("university_id") REFERENCES "university" ("id"),
    FOREIGN KEY ("ranking_criteria_id") REFERENCES "ranking_criteria" ("id")
)
```

## university-year

Locator: `information_schema.columns#university_year`

```text
CREATE TABLE "university_year" (
    "university_id" bigint,
    "year" bigint,
    "num_students" bigint,
    "student_staff_ratio" real,
    "pct_international_students" bigint,
    "pct_female_students" bigint,
    FOREIGN KEY ("university_id") REFERENCES "university" ("id")
)
```
