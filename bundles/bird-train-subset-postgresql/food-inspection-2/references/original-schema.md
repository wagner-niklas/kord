---
type: reference
title: Original SQLite schema
description: The CREATE TABLE statements of the database's original SQLite file food_inspection_2.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': references/original-schema
'@type': Reference
isPartOf: ./
page: references/original-schema.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: original-schema
lifecycle: accepted
passage:
- '@id': references/original-schema#employee
  '@type': Passage
  locator: sqlite_master#employee
  text: "CREATE TABLE employee\n(\n    employee_id INTEGER\n            primary key,\n    first_name  TEXT,\n    last_name   TEXT,\n    address     TEXT,\n    city        TEXT,\n    state       TEXT,\n    zip         INTEGER,\n    phone       TEXT,\n    title       TEXT,\n    salary      INTEGER,\n    supervisor  INTEGER,\n    foreign key (supervisor) references employee(employee_id)\n)"
  textKind: verbatim-ddl
  sourceVersion: f07515ff7c40c1944b35858fee8a5b6c19a6df2a46699fff853b1ce29299df65
  passageSha256: 0a02ebbbc17a62d33dd4f544e0c0cc8e5d5570466c71bc52020b817af7d65244
  label: 'Original SQLite schema: employee'
- '@id': references/original-schema#establishment
  '@type': Passage
  locator: sqlite_master#establishment
  text: "CREATE TABLE establishment\n(\n    license_no    INTEGER\n            primary key,\n    dba_name      TEXT,\n    aka_name      TEXT,\n    facility_type TEXT,\n    risk_level    INTEGER,\n    address       TEXT,\n    city          TEXT,\n    state         TEXT,\n    zip           INTEGER,\n    latitude      REAL,\n    longitude     REAL,\n    ward          INTEGER\n)"
  textKind: verbatim-ddl
  sourceVersion: f07515ff7c40c1944b35858fee8a5b6c19a6df2a46699fff853b1ce29299df65
  passageSha256: f9cbb55725bb5e12e2130470e1ed9ac54857862e9b8b97d76d38cb94345f0d88
  label: 'Original SQLite schema: establishment'
- '@id': references/original-schema#inspection
  '@type': Passage
  locator: sqlite_master#inspection
  text: "CREATE TABLE inspection\n(\n    inspection_id   INTEGER\n            primary key,\n    inspection_date DATE,\n    inspection_type TEXT,\n    results         TEXT,\n    employee_id     INTEGER,\n    license_no      INTEGER,\n    followup_to     INTEGER,\n    foreign key (employee_id) references employee(employee_id),\n    foreign key (license_no) references establishment(license_no),\n    foreign key (followup_to) references inspection(inspection_id)\n)"
  textKind: verbatim-ddl
  sourceVersion: f07515ff7c40c1944b35858fee8a5b6c19a6df2a46699fff853b1ce29299df65
  passageSha256: 052ae192fddfbc5edc03b22b803d72cd902208c50d313a51aabb138bc7c1f3d4
  label: 'Original SQLite schema: inspection'
- '@id': references/original-schema#inspection-point
  '@type': Passage
  locator: sqlite_master#inspection_point
  text: "CREATE TABLE inspection_point\n(\n    point_id    INTEGER\n            primary key,\n    Description TEXT,\n    category    TEXT,\n    code        TEXT,\n    fine        INTEGER,\n    point_level TEXT\n)"
  textKind: verbatim-ddl
  sourceVersion: f07515ff7c40c1944b35858fee8a5b6c19a6df2a46699fff853b1ce29299df65
  passageSha256: 662079c8fc389136ca5c55338c866849b7a37bce6a348bc5b1e88838419542a9
  label: 'Original SQLite schema: inspection-point'
- '@id': references/original-schema#violation
  '@type': Passage
  locator: sqlite_master#violation
  text: "CREATE TABLE violation\n(\n    inspection_id     INTEGER,\n    point_id          INTEGER,\n    fine              INTEGER,\n    inspector_comment TEXT,\n    primary key (inspection_id, point_id),\n    foreign key (inspection_id) references inspection(inspection_id),\n    foreign key (point_id) references inspection_point(point_id)\n)"
  textKind: verbatim-ddl
  sourceVersion: f07515ff7c40c1944b35858fee8a5b6c19a6df2a46699fff853b1ce29299df65
  passageSha256: ce8d832f0c95aabb0f2708abb18307d0bb25566c4485d1ca70d358cec984a194
  label: 'Original SQLite schema: violation'
---

# Original SQLite schema

## employee

Locator: `sqlite_master#employee`

```text
CREATE TABLE employee
(
    employee_id INTEGER
            primary key,
    first_name  TEXT,
    last_name   TEXT,
    address     TEXT,
    city        TEXT,
    state       TEXT,
    zip         INTEGER,
    phone       TEXT,
    title       TEXT,
    salary      INTEGER,
    supervisor  INTEGER,
    foreign key (supervisor) references employee(employee_id)
)
```

## establishment

Locator: `sqlite_master#establishment`

```text
CREATE TABLE establishment
(
    license_no    INTEGER
            primary key,
    dba_name      TEXT,
    aka_name      TEXT,
    facility_type TEXT,
    risk_level    INTEGER,
    address       TEXT,
    city          TEXT,
    state         TEXT,
    zip           INTEGER,
    latitude      REAL,
    longitude     REAL,
    ward          INTEGER
)
```

## inspection

Locator: `sqlite_master#inspection`

```text
CREATE TABLE inspection
(
    inspection_id   INTEGER
            primary key,
    inspection_date DATE,
    inspection_type TEXT,
    results         TEXT,
    employee_id     INTEGER,
    license_no      INTEGER,
    followup_to     INTEGER,
    foreign key (employee_id) references employee(employee_id),
    foreign key (license_no) references establishment(license_no),
    foreign key (followup_to) references inspection(inspection_id)
)
```

## inspection-point

Locator: `sqlite_master#inspection_point`

```text
CREATE TABLE inspection_point
(
    point_id    INTEGER
            primary key,
    Description TEXT,
    category    TEXT,
    code        TEXT,
    fine        INTEGER,
    point_level TEXT
)
```

## violation

Locator: `sqlite_master#violation`

```text
CREATE TABLE violation
(
    inspection_id     INTEGER,
    point_id          INTEGER,
    fine              INTEGER,
    inspector_comment TEXT,
    primary key (inspection_id, point_id),
    foreign key (inspection_id) references inspection(inspection_id),
    foreign key (point_id) references inspection_point(point_id)
)
```
