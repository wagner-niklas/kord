---
type: reference
title: Declared PostgreSQL schema
description: The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cs-semester/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#course
  '@type': Passage
  locator: information_schema.columns#course
  text: "CREATE TABLE \"course\" (\n    \"course_id\" bigint NOT NULL,\n    \"name\" text,\n    \"credit\" bigint,\n    \"diff\" bigint,\n    PRIMARY KEY (\"course_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 637df853d93b2212f908b1c2c3110667bc7726c3f9889586e29e3163cea5cdfe
  passageSha256: 6f46855c23d53a5b3b348e87ea85e524428c4226d5a6d7efdcec8fc65e669019
  label: 'Declared PostgreSQL schema: course'
- '@id': references/database-schema#prof
  '@type': Passage
  locator: information_schema.columns#prof
  text: "CREATE TABLE \"prof\" (\n    \"prof_id\" bigint NOT NULL,\n    \"gender\" text,\n    \"first_name\" text,\n    \"last_name\" text,\n    \"email\" text,\n    \"popularity\" bigint,\n    \"teachingability\" bigint,\n    \"graduate_from\" text,\n    PRIMARY KEY (\"prof_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 637df853d93b2212f908b1c2c3110667bc7726c3f9889586e29e3163cea5cdfe
  passageSha256: a03a09fabfbf3805745b0e43134e10a9c9b698a25410a15bcec8079c7688aa97
  label: 'Declared PostgreSQL schema: prof'
- '@id': references/database-schema#ra
  '@type': Passage
  locator: information_schema.columns#ra
  text: "CREATE TABLE \"ra\" (\n    \"student_id\" bigint NOT NULL,\n    \"capability\" bigint,\n    \"prof_id\" bigint NOT NULL,\n    \"salary\" text,\n    PRIMARY KEY (\"student_id\", \"prof_id\"),\n    FOREIGN KEY (\"student_id\") REFERENCES \"student\" (\"student_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 637df853d93b2212f908b1c2c3110667bc7726c3f9889586e29e3163cea5cdfe
  passageSha256: 616d011280675b24638422a00cbcbcd316fb9aa2bd204c742062debab375fa50
  label: 'Declared PostgreSQL schema: ra'
- '@id': references/database-schema#registration
  '@type': Passage
  locator: information_schema.columns#registration
  text: "CREATE TABLE \"registration\" (\n    \"course_id\" bigint NOT NULL,\n    \"student_id\" bigint NOT NULL,\n    \"grade\" text,\n    \"sat\" bigint,\n    PRIMARY KEY (\"course_id\", \"student_id\"),\n    FOREIGN KEY (\"student_id\") REFERENCES \"student\" (\"student_id\"),\n    FOREIGN KEY (\"course_id\") REFERENCES \"course\" (\"course_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 637df853d93b2212f908b1c2c3110667bc7726c3f9889586e29e3163cea5cdfe
  passageSha256: 82358947dbf169c560997551b99d540bf02415b45d5b34442b2e1cd78feffe8b
  label: 'Declared PostgreSQL schema: registration'
- '@id': references/database-schema#student
  '@type': Passage
  locator: information_schema.columns#student
  text: "CREATE TABLE \"student\" (\n    \"student_id\" bigint NOT NULL,\n    \"f_name\" text,\n    \"l_name\" text,\n    \"phone_number\" text,\n    \"email\" text,\n    \"intelligence\" bigint,\n    \"gpa\" real,\n    \"type\" text,\n    PRIMARY KEY (\"student_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 637df853d93b2212f908b1c2c3110667bc7726c3f9889586e29e3163cea5cdfe
  passageSha256: db6217df4cf0c085c2c17443fd411d8de76f134af1a72e2d44f9b8cbcc14af0e
  label: 'Declared PostgreSQL schema: student'
---

# Declared PostgreSQL schema

## course

Locator: `information_schema.columns#course`

```text
CREATE TABLE "course" (
    "course_id" bigint NOT NULL,
    "name" text,
    "credit" bigint,
    "diff" bigint,
    PRIMARY KEY ("course_id")
)
```

## prof

Locator: `information_schema.columns#prof`

```text
CREATE TABLE "prof" (
    "prof_id" bigint NOT NULL,
    "gender" text,
    "first_name" text,
    "last_name" text,
    "email" text,
    "popularity" bigint,
    "teachingability" bigint,
    "graduate_from" text,
    PRIMARY KEY ("prof_id")
)
```

## ra

Locator: `information_schema.columns#ra`

```text
CREATE TABLE "ra" (
    "student_id" bigint NOT NULL,
    "capability" bigint,
    "prof_id" bigint NOT NULL,
    "salary" text,
    PRIMARY KEY ("student_id", "prof_id"),
    FOREIGN KEY ("student_id") REFERENCES "student" ("student_id")
)
```

## registration

Locator: `information_schema.columns#registration`

```text
CREATE TABLE "registration" (
    "course_id" bigint NOT NULL,
    "student_id" bigint NOT NULL,
    "grade" text,
    "sat" bigint,
    PRIMARY KEY ("course_id", "student_id"),
    FOREIGN KEY ("student_id") REFERENCES "student" ("student_id"),
    FOREIGN KEY ("course_id") REFERENCES "course" ("course_id")
)
```

## student

Locator: `information_schema.columns#student`

```text
CREATE TABLE "student" (
    "student_id" bigint NOT NULL,
    "f_name" text,
    "l_name" text,
    "phone_number" text,
    "email" text,
    "intelligence" bigint,
    "gpa" real,
    "type" text,
    PRIMARY KEY ("student_id")
)
```
