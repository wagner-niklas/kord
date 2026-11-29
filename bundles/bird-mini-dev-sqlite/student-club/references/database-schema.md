---
type: reference
title: Declared SQLite schema
description: The CREATE statements of the database as stored in its SQLite catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-sqlite/student-club/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-mini-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#attendance
  '@type': Passage
  locator: sqlite_master#attendance
  text: "CREATE TABLE \"attendance\"\n(\n    link_to_event  TEXT,\n    link_to_member TEXT,\n    primary key (link_to_event, link_to_member),\n    foreign key (link_to_event) references event(event_id),\n    foreign key (link_to_member) references member(member_id)\n)"
  textKind: verbatim-ddl
  sourceVersion: eb89bcfe97eefa386a27904ec5aa15159811a7eac894ec659a36e48fa9f76b77
  passageSha256: b980f804e94831837bbb3c28c484f6a75559db33e11bc971994ef64b38eab2ca
  label: 'Declared SQLite schema: attendance'
- '@id': references/database-schema#budget
  '@type': Passage
  locator: sqlite_master#budget
  text: "CREATE TABLE \"budget\"\n(\n    budget_id     TEXT\n            primary key,\n    category      TEXT,\n    spent         REAL,\n    remaining     REAL,\n    amount        INTEGER,\n    event_status  TEXT,\n    link_to_event TEXT,\n    foreign key (link_to_event) references event(event_id)\n)"
  textKind: verbatim-ddl
  sourceVersion: eb89bcfe97eefa386a27904ec5aa15159811a7eac894ec659a36e48fa9f76b77
  passageSha256: f5a123b3b41c91b169428b17b8ec9b7b6b5aa9c29eeda403b4ddbdbb6b9d9e1f
  label: 'Declared SQLite schema: budget'
- '@id': references/database-schema#event
  '@type': Passage
  locator: sqlite_master#event
  text: "CREATE TABLE event\n(\n    event_id   TEXT\n        constraint event_pk\n            primary key,\n    event_name TEXT,\n    event_date TEXT,\n    type       TEXT,\n    notes      TEXT,\n    location   TEXT,\n    status     TEXT\n)"
  textKind: verbatim-ddl
  sourceVersion: eb89bcfe97eefa386a27904ec5aa15159811a7eac894ec659a36e48fa9f76b77
  passageSha256: 341b8883242dccc0cd358898eb9f9164ef51669824edc32ae558393e09a0f2bd
  label: 'Declared SQLite schema: event'
- '@id': references/database-schema#expense
  '@type': Passage
  locator: sqlite_master#expense
  text: "CREATE TABLE \"expense\"\n(\n    expense_id          TEXT\n            primary key,\n    expense_description TEXT,\n    expense_date        TEXT,\n    cost                REAL,\n    approved            TEXT,\n    link_to_member      TEXT,\n    link_to_budget      TEXT,\n    foreign key (link_to_budget) references budget(budget_id),\n    foreign key (link_to_member) references member(member_id)\n)"
  textKind: verbatim-ddl
  sourceVersion: eb89bcfe97eefa386a27904ec5aa15159811a7eac894ec659a36e48fa9f76b77
  passageSha256: 02a7b0d01ba7eb827b6ae6deebe7c5d43795d88683684100ab677a67d1cf9c71
  label: 'Declared SQLite schema: expense'
- '@id': references/database-schema#income
  '@type': Passage
  locator: sqlite_master#income
  text: "CREATE TABLE \"income\"\n(\n    income_id      TEXT\n        constraint income_pk\n            primary key,\n    date_received  TEXT,\n    amount         INTEGER,\n    source         TEXT,\n    notes          TEXT,\n    link_to_member TEXT,\n    foreign key (link_to_member) references member(member_id)\n)"
  textKind: verbatim-ddl
  sourceVersion: eb89bcfe97eefa386a27904ec5aa15159811a7eac894ec659a36e48fa9f76b77
  passageSha256: 6eef328b2fead4a0dc88691eb00db420e8bbe33added871bc2ab757c98c33a4f
  label: 'Declared SQLite schema: income'
- '@id': references/database-schema#major
  '@type': Passage
  locator: sqlite_master#major
  text: "CREATE TABLE major\n(\n    major_id   TEXT\n        constraint major_pk\n            primary key,\n    major_name TEXT,\n    department TEXT,\n    college    TEXT\n)"
  textKind: verbatim-ddl
  sourceVersion: eb89bcfe97eefa386a27904ec5aa15159811a7eac894ec659a36e48fa9f76b77
  passageSha256: e424d9a86b54881e53e2b44c6e2809d4a595e1403fc04b5b79df29fefda6299c
  label: 'Declared SQLite schema: major'
- '@id': references/database-schema#member
  '@type': Passage
  locator: sqlite_master#member
  text: "CREATE TABLE \"member\"\n(\n    member_id     TEXT\n        constraint member_pk\n            primary key,\n    first_name    TEXT,\n    last_name     TEXT,\n    email         TEXT,\n    position      TEXT,\n    t_shirt_size  TEXT,\n    phone         TEXT,\n    zip           INTEGER,\n    link_to_major TEXT,\n    foreign key (link_to_major) references major(major_id),\n    foreign key (zip) references zip_code(zip_code)\n)"
  textKind: verbatim-ddl
  sourceVersion: eb89bcfe97eefa386a27904ec5aa15159811a7eac894ec659a36e48fa9f76b77
  passageSha256: b4caad492b02fcd1f66ffdfc1009b34131e074a5cc8ae4c6c0dbdb4bd7014546
  label: 'Declared SQLite schema: member'
- '@id': references/database-schema#zip-code
  '@type': Passage
  locator: sqlite_master#zip_code
  text: "CREATE TABLE zip_code\n(\n    zip_code    INTEGER\n        constraint zip_code_pk\n            primary key,\n    type        TEXT,\n    city        TEXT,\n    county      TEXT,\n    state       TEXT,\n    short_state TEXT\n)"
  textKind: verbatim-ddl
  sourceVersion: eb89bcfe97eefa386a27904ec5aa15159811a7eac894ec659a36e48fa9f76b77
  passageSha256: 1e0dcb85c6fd7040dfbc7d343c2c51825e1e626ccb9735ee6719f8cd6d238bd6
  label: 'Declared SQLite schema: zip-code'
---

# Declared SQLite schema

## attendance

Locator: `sqlite_master#attendance`

```text
CREATE TABLE "attendance"
(
    link_to_event  TEXT,
    link_to_member TEXT,
    primary key (link_to_event, link_to_member),
    foreign key (link_to_event) references event(event_id),
    foreign key (link_to_member) references member(member_id)
)
```

## budget

Locator: `sqlite_master#budget`

```text
CREATE TABLE "budget"
(
    budget_id     TEXT
            primary key,
    category      TEXT,
    spent         REAL,
    remaining     REAL,
    amount        INTEGER,
    event_status  TEXT,
    link_to_event TEXT,
    foreign key (link_to_event) references event(event_id)
)
```

## event

Locator: `sqlite_master#event`

```text
CREATE TABLE event
(
    event_id   TEXT
        constraint event_pk
            primary key,
    event_name TEXT,
    event_date TEXT,
    type       TEXT,
    notes      TEXT,
    location   TEXT,
    status     TEXT
)
```

## expense

Locator: `sqlite_master#expense`

```text
CREATE TABLE "expense"
(
    expense_id          TEXT
            primary key,
    expense_description TEXT,
    expense_date        TEXT,
    cost                REAL,
    approved            TEXT,
    link_to_member      TEXT,
    link_to_budget      TEXT,
    foreign key (link_to_budget) references budget(budget_id),
    foreign key (link_to_member) references member(member_id)
)
```

## income

Locator: `sqlite_master#income`

```text
CREATE TABLE "income"
(
    income_id      TEXT
        constraint income_pk
            primary key,
    date_received  TEXT,
    amount         INTEGER,
    source         TEXT,
    notes          TEXT,
    link_to_member TEXT,
    foreign key (link_to_member) references member(member_id)
)
```

## major

Locator: `sqlite_master#major`

```text
CREATE TABLE major
(
    major_id   TEXT
        constraint major_pk
            primary key,
    major_name TEXT,
    department TEXT,
    college    TEXT
)
```

## member

Locator: `sqlite_master#member`

```text
CREATE TABLE "member"
(
    member_id     TEXT
        constraint member_pk
            primary key,
    first_name    TEXT,
    last_name     TEXT,
    email         TEXT,
    position      TEXT,
    t_shirt_size  TEXT,
    phone         TEXT,
    zip           INTEGER,
    link_to_major TEXT,
    foreign key (link_to_major) references major(major_id),
    foreign key (zip) references zip_code(zip_code)
)
```

## zip-code

Locator: `sqlite_master#zip_code`

```text
CREATE TABLE zip_code
(
    zip_code    INTEGER
        constraint zip_code_pk
            primary key,
    type        TEXT,
    city        TEXT,
    county      TEXT,
    state       TEXT,
    short_state TEXT
)
```
