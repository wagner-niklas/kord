---
type: reference
title: Declared PostgreSQL schema
description: The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#employee
  '@type': Passage
  locator: information_schema.columns#employee
  text: "CREATE TABLE \"employee\" (\n    \"employee_id\" bigint NOT NULL,\n    \"first_name\" text,\n    \"last_name\" text,\n    \"address\" text,\n    \"city\" text,\n    \"state\" text,\n    \"zip\" bigint,\n    \"phone\" text,\n    \"title\" text,\n    \"salary\" bigint,\n    \"supervisor\" bigint,\n    PRIMARY KEY (\"employee_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: e4f0068f7bb1f4164cda568f99f012aa03bef93afad39e653e896b56205ab11b
  passageSha256: 2e1e50cee6fc9a8cadbe1baed553e985375c915035750ae3bab5ea2f8310eba2
  label: 'Declared PostgreSQL schema: employee'
- '@id': references/database-schema#establishment
  '@type': Passage
  locator: information_schema.columns#establishment
  text: "CREATE TABLE \"establishment\" (\n    \"license_no\" bigint NOT NULL,\n    \"dba_name\" text,\n    \"aka_name\" text,\n    \"facility_type\" text,\n    \"risk_level\" bigint,\n    \"address\" text,\n    \"city\" text,\n    \"state\" text,\n    \"zip\" bigint,\n    \"latitude\" real,\n    \"longitude\" real,\n    \"ward\" bigint,\n    PRIMARY KEY (\"license_no\")\n)"
  textKind: verbatim-ddl
  sourceVersion: e4f0068f7bb1f4164cda568f99f012aa03bef93afad39e653e896b56205ab11b
  passageSha256: cb06d8da64acc926c33ef67c0d84eec18287e80d43c147fa9a3e9ed5268fb6ac
  label: 'Declared PostgreSQL schema: establishment'
- '@id': references/database-schema#inspection
  '@type': Passage
  locator: information_schema.columns#inspection
  text: "CREATE TABLE \"inspection\" (\n    \"inspection_id\" bigint NOT NULL,\n    \"inspection_date\" date,\n    \"inspection_type\" text,\n    \"results\" text,\n    \"employee_id\" bigint,\n    \"license_no\" bigint,\n    \"followup_to\" bigint,\n    PRIMARY KEY (\"inspection_id\"),\n    FOREIGN KEY (\"followup_to\") REFERENCES \"inspection\" (\"inspection_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: e4f0068f7bb1f4164cda568f99f012aa03bef93afad39e653e896b56205ab11b
  passageSha256: 4557c0caac7315da6dfc57fa26d5068582b304ff591157a0cebf899d9088ce00
  label: 'Declared PostgreSQL schema: inspection'
- '@id': references/database-schema#inspection-point
  '@type': Passage
  locator: information_schema.columns#inspection_point
  text: "CREATE TABLE \"inspection_point\" (\n    \"point_id\" bigint NOT NULL,\n    \"description\" text,\n    \"category\" text,\n    \"code\" text,\n    \"fine\" bigint,\n    \"point_level\" text,\n    PRIMARY KEY (\"point_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: e4f0068f7bb1f4164cda568f99f012aa03bef93afad39e653e896b56205ab11b
  passageSha256: bd4ddbf106560f12c866253ed8cf0fbfc0faa29f90b82ac83fcc6642702f077f
  label: 'Declared PostgreSQL schema: inspection-point'
- '@id': references/database-schema#violation
  '@type': Passage
  locator: information_schema.columns#violation
  text: "CREATE TABLE \"violation\" (\n    \"inspection_id\" bigint NOT NULL,\n    \"point_id\" bigint NOT NULL,\n    \"fine\" bigint,\n    \"inspector_comment\" text,\n    PRIMARY KEY (\"inspection_id\", \"point_id\"),\n    FOREIGN KEY (\"point_id\") REFERENCES \"inspection_point\" (\"point_id\"),\n    FOREIGN KEY (\"inspection_id\") REFERENCES \"inspection\" (\"inspection_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: e4f0068f7bb1f4164cda568f99f012aa03bef93afad39e653e896b56205ab11b
  passageSha256: 5dcb7800c579e00ecbb72c85a9da94e1bdf24c6e78902da9df662b47ae2c1f46
  label: 'Declared PostgreSQL schema: violation'
---

# Declared PostgreSQL schema

## employee

Locator: `information_schema.columns#employee`

```text
CREATE TABLE "employee" (
    "employee_id" bigint NOT NULL,
    "first_name" text,
    "last_name" text,
    "address" text,
    "city" text,
    "state" text,
    "zip" bigint,
    "phone" text,
    "title" text,
    "salary" bigint,
    "supervisor" bigint,
    PRIMARY KEY ("employee_id")
)
```

## establishment

Locator: `information_schema.columns#establishment`

```text
CREATE TABLE "establishment" (
    "license_no" bigint NOT NULL,
    "dba_name" text,
    "aka_name" text,
    "facility_type" text,
    "risk_level" bigint,
    "address" text,
    "city" text,
    "state" text,
    "zip" bigint,
    "latitude" real,
    "longitude" real,
    "ward" bigint,
    PRIMARY KEY ("license_no")
)
```

## inspection

Locator: `information_schema.columns#inspection`

```text
CREATE TABLE "inspection" (
    "inspection_id" bigint NOT NULL,
    "inspection_date" date,
    "inspection_type" text,
    "results" text,
    "employee_id" bigint,
    "license_no" bigint,
    "followup_to" bigint,
    PRIMARY KEY ("inspection_id"),
    FOREIGN KEY ("followup_to") REFERENCES "inspection" ("inspection_id")
)
```

## inspection-point

Locator: `information_schema.columns#inspection_point`

```text
CREATE TABLE "inspection_point" (
    "point_id" bigint NOT NULL,
    "description" text,
    "category" text,
    "code" text,
    "fine" bigint,
    "point_level" text,
    PRIMARY KEY ("point_id")
)
```

## violation

Locator: `information_schema.columns#violation`

```text
CREATE TABLE "violation" (
    "inspection_id" bigint NOT NULL,
    "point_id" bigint NOT NULL,
    "fine" bigint,
    "inspector_comment" text,
    PRIMARY KEY ("inspection_id", "point_id"),
    FOREIGN KEY ("point_id") REFERENCES "inspection_point" ("point_id"),
    FOREIGN KEY ("inspection_id") REFERENCES "inspection" ("inspection_id")
)
```
