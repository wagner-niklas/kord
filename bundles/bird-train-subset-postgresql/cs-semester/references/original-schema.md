---
type: reference
title: Original SQLite schema
description: The CREATE TABLE statements of the database's original SQLite file cs_semester.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cs-semester/
'@id': references/original-schema
'@type': Reference
isPartOf: ./
page: references/original-schema.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: original-schema
lifecycle: accepted
passage:
- '@id': references/original-schema#ra
  '@type': Passage
  locator: sqlite_master#RA
  text: "CREATE TABLE RA\n(\n    student_id INTEGER,\n    capability INTEGER,\n    prof_id    INTEGER,\n    salary     TEXT,\n    primary key (student_id, prof_id),\n    foreign key (prof_id) references prof(prof_id),\n    foreign key (student_id) references student(student_id)\n)"
  textKind: verbatim-ddl
  sourceVersion: c6b199692b7169678682ad9e327762d0a0cafff1ac8f3d61505c7b2fed28b5eb
  passageSha256: 106eb89fec5027ee812cb9a3028298cc676f9fb5712c937152db5f7f1d8121c4
  label: 'Original SQLite schema: ra'
- '@id': references/original-schema#course
  '@type': Passage
  locator: sqlite_master#course
  text: "CREATE TABLE \"course\"\n(\n    course_id INTEGER\n        constraint course_pk\n            primary key,\n    name      TEXT,\n    credit    INTEGER,\n    diff      INTEGER\n)"
  textKind: verbatim-ddl
  sourceVersion: c6b199692b7169678682ad9e327762d0a0cafff1ac8f3d61505c7b2fed28b5eb
  passageSha256: c49461c406db694c7b2a8d485dc58340d1c3e8388131908b206f0512f2395ba9
  label: 'Original SQLite schema: course'
- '@id': references/original-schema#prof
  '@type': Passage
  locator: sqlite_master#prof
  text: "CREATE TABLE prof\n(\n    prof_id         INTEGER\n        constraint prof_pk\n            primary key,\n    gender          TEXT,\n    first_name      TEXT,\n    last_name       TEXT,\n    email           TEXT,\n    popularity      INTEGER,\n    teachingability INTEGER,\n    graduate_from   TEXT\n)"
  textKind: verbatim-ddl
  sourceVersion: c6b199692b7169678682ad9e327762d0a0cafff1ac8f3d61505c7b2fed28b5eb
  passageSha256: fe407ecd94ab8ebbc7fae1a9bcaa81c4a1dda9bdf1fa8fc580f50d6cc261ebeb
  label: 'Original SQLite schema: prof'
- '@id': references/original-schema#registration
  '@type': Passage
  locator: sqlite_master#registration
  text: "CREATE TABLE registration\n(\n    course_id  INTEGER,\n    student_id INTEGER,\n    grade      TEXT,\n    sat        INTEGER,\n    primary key (course_id, student_id),\n    foreign key (course_id) references course(course_id),\n    foreign key (student_id) references student(student_id)\n)"
  textKind: verbatim-ddl
  sourceVersion: c6b199692b7169678682ad9e327762d0a0cafff1ac8f3d61505c7b2fed28b5eb
  passageSha256: a0703bd4083e02edcdf864798cb93cac854408f90a35c53b0c30d24cf9846570
  label: 'Original SQLite schema: registration'
- '@id': references/original-schema#student
  '@type': Passage
  locator: sqlite_master#student
  text: "CREATE TABLE student\n(\n    student_id   INTEGER\n            primary key,\n    f_name       TEXT,\n    l_name       TEXT,\n    phone_number TEXT,\n    email        TEXT,\n    intelligence INTEGER,\n    gpa          REAL,\n    type         TEXT\n)"
  textKind: verbatim-ddl
  sourceVersion: c6b199692b7169678682ad9e327762d0a0cafff1ac8f3d61505c7b2fed28b5eb
  passageSha256: ad99630ea72f90974c9052a821241c9a7388253ab29fde9a68c9726f4227cfd9
  label: 'Original SQLite schema: student'
---

# Original SQLite schema

## ra

Locator: `sqlite_master#RA`

```text
CREATE TABLE RA
(
    student_id INTEGER,
    capability INTEGER,
    prof_id    INTEGER,
    salary     TEXT,
    primary key (student_id, prof_id),
    foreign key (prof_id) references prof(prof_id),
    foreign key (student_id) references student(student_id)
)
```

## course

Locator: `sqlite_master#course`

```text
CREATE TABLE "course"
(
    course_id INTEGER
        constraint course_pk
            primary key,
    name      TEXT,
    credit    INTEGER,
    diff      INTEGER
)
```

## prof

Locator: `sqlite_master#prof`

```text
CREATE TABLE prof
(
    prof_id         INTEGER
        constraint prof_pk
            primary key,
    gender          TEXT,
    first_name      TEXT,
    last_name       TEXT,
    email           TEXT,
    popularity      INTEGER,
    teachingability INTEGER,
    graduate_from   TEXT
)
```

## registration

Locator: `sqlite_master#registration`

```text
CREATE TABLE registration
(
    course_id  INTEGER,
    student_id INTEGER,
    grade      TEXT,
    sat        INTEGER,
    primary key (course_id, student_id),
    foreign key (course_id) references course(course_id),
    foreign key (student_id) references student(student_id)
)
```

## student

Locator: `sqlite_master#student`

```text
CREATE TABLE student
(
    student_id   INTEGER
            primary key,
    f_name       TEXT,
    l_name       TEXT,
    phone_number TEXT,
    email        TEXT,
    intelligence INTEGER,
    gpa          REAL,
    type         TEXT
)
```
