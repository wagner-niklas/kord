---
type: reference
title: Declared PostgreSQL schema
description: The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#attendance
  '@type': Passage
  locator: information_schema.columns#attendance
  text: "CREATE TABLE \"attendance\" (\n    \"link_to_event\" text NOT NULL,\n    \"link_to_member\" text NOT NULL,\n    PRIMARY KEY (\"link_to_event\", \"link_to_member\"),\n    FOREIGN KEY (\"link_to_event\") REFERENCES \"event\" (\"event_id\"),\n    FOREIGN KEY (\"link_to_member\") REFERENCES \"member\" (\"member_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: ce118f4f7b9b0ad4833cb50c5f9091d1cb84e8d8dd4e7490ddea18691bc4a9f0
  passageSha256: c909d39d91e05a0c0bed8c3fd54c539435a923f332c4e4353dd5adae1f852d17
  label: 'Declared PostgreSQL schema: attendance'
- '@id': references/database-schema#budget
  '@type': Passage
  locator: information_schema.columns#budget
  text: "CREATE TABLE \"budget\" (\n    \"budget_id\" text NOT NULL,\n    \"category\" text,\n    \"spent\" real,\n    \"remaining\" real,\n    \"amount\" bigint,\n    \"event_status\" text,\n    \"link_to_event\" text,\n    PRIMARY KEY (\"budget_id\"),\n    FOREIGN KEY (\"link_to_event\") REFERENCES \"event\" (\"event_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: ce118f4f7b9b0ad4833cb50c5f9091d1cb84e8d8dd4e7490ddea18691bc4a9f0
  passageSha256: c6a40e3130a9e09e947c4b98231471251cbd1b146cd7d5f087bc78df5002e561
  label: 'Declared PostgreSQL schema: budget'
- '@id': references/database-schema#event
  '@type': Passage
  locator: information_schema.columns#event
  text: "CREATE TABLE \"event\" (\n    \"event_id\" text NOT NULL,\n    \"event_name\" text,\n    \"event_date\" text,\n    \"type\" text,\n    \"notes\" text,\n    \"location\" text,\n    \"status\" text,\n    PRIMARY KEY (\"event_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: ce118f4f7b9b0ad4833cb50c5f9091d1cb84e8d8dd4e7490ddea18691bc4a9f0
  passageSha256: 65a76690cb953803facc446664f70c3e51922d4f5553f7e19aa65f1abbb03e8c
  label: 'Declared PostgreSQL schema: event'
- '@id': references/database-schema#expense
  '@type': Passage
  locator: information_schema.columns#expense
  text: "CREATE TABLE \"expense\" (\n    \"expense_id\" text NOT NULL,\n    \"expense_description\" text,\n    \"expense_date\" text,\n    \"cost\" real,\n    \"approved\" text,\n    \"link_to_member\" text,\n    \"link_to_budget\" text,\n    PRIMARY KEY (\"expense_id\"),\n    FOREIGN KEY (\"link_to_budget\") REFERENCES \"budget\" (\"budget_id\"),\n    FOREIGN KEY (\"link_to_member\") REFERENCES \"member\" (\"member_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: ce118f4f7b9b0ad4833cb50c5f9091d1cb84e8d8dd4e7490ddea18691bc4a9f0
  passageSha256: d43a5a9c5bb5a6dfa8b02b49745f8e3de6de5f53d8ff67705218052b2616df06
  label: 'Declared PostgreSQL schema: expense'
- '@id': references/database-schema#income
  '@type': Passage
  locator: information_schema.columns#income
  text: "CREATE TABLE \"income\" (\n    \"income_id\" text NOT NULL,\n    \"date_received\" text,\n    \"amount\" bigint,\n    \"source\" text,\n    \"notes\" text,\n    \"link_to_member\" text,\n    PRIMARY KEY (\"income_id\"),\n    FOREIGN KEY (\"link_to_member\") REFERENCES \"member\" (\"member_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: ce118f4f7b9b0ad4833cb50c5f9091d1cb84e8d8dd4e7490ddea18691bc4a9f0
  passageSha256: 0167a544698901b488e7ab2f1f05813ef8be16bf061f1dff4fb71914b6942df5
  label: 'Declared PostgreSQL schema: income'
- '@id': references/database-schema#major
  '@type': Passage
  locator: information_schema.columns#major
  text: "CREATE TABLE \"major\" (\n    \"major_id\" text NOT NULL,\n    \"major_name\" text,\n    \"department\" text,\n    \"college\" text,\n    PRIMARY KEY (\"major_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: ce118f4f7b9b0ad4833cb50c5f9091d1cb84e8d8dd4e7490ddea18691bc4a9f0
  passageSha256: 1f3ea98e08246a27ff4acc61c5eefdeedceca8383a5c19494d7f1ff45a8bc159
  label: 'Declared PostgreSQL schema: major'
- '@id': references/database-schema#member
  '@type': Passage
  locator: information_schema.columns#member
  text: "CREATE TABLE \"member\" (\n    \"member_id\" text NOT NULL,\n    \"first_name\" text,\n    \"last_name\" text,\n    \"email\" text,\n    \"position\" text,\n    \"t_shirt_size\" text,\n    \"phone\" text,\n    \"zip\" bigint,\n    \"link_to_major\" text,\n    PRIMARY KEY (\"member_id\"),\n    FOREIGN KEY (\"link_to_major\") REFERENCES \"major\" (\"major_id\"),\n    FOREIGN KEY (\"zip\") REFERENCES \"zip_code\" (\"zip_code\")\n)"
  textKind: verbatim-ddl
  sourceVersion: ce118f4f7b9b0ad4833cb50c5f9091d1cb84e8d8dd4e7490ddea18691bc4a9f0
  passageSha256: a06be461bcfd8ccd42255e5f71588c402c21324db2b636223c36dbaab64b4e5e
  label: 'Declared PostgreSQL schema: member'
- '@id': references/database-schema#zip-code
  '@type': Passage
  locator: information_schema.columns#zip_code
  text: "CREATE TABLE \"zip_code\" (\n    \"zip_code\" bigint NOT NULL,\n    \"type\" text,\n    \"city\" text,\n    \"county\" text,\n    \"state\" text,\n    \"short_state\" text,\n    PRIMARY KEY (\"zip_code\")\n)"
  textKind: verbatim-ddl
  sourceVersion: ce118f4f7b9b0ad4833cb50c5f9091d1cb84e8d8dd4e7490ddea18691bc4a9f0
  passageSha256: a3f78802fcf9c83dbd2b9dc81a900de4b11c7030f4e767e18ccc7427820b3906
  label: 'Declared PostgreSQL schema: zip-code'
---

# Declared PostgreSQL schema

## attendance

Locator: `information_schema.columns#attendance`

```text
CREATE TABLE "attendance" (
    "link_to_event" text NOT NULL,
    "link_to_member" text NOT NULL,
    PRIMARY KEY ("link_to_event", "link_to_member"),
    FOREIGN KEY ("link_to_event") REFERENCES "event" ("event_id"),
    FOREIGN KEY ("link_to_member") REFERENCES "member" ("member_id")
)
```

## budget

Locator: `information_schema.columns#budget`

```text
CREATE TABLE "budget" (
    "budget_id" text NOT NULL,
    "category" text,
    "spent" real,
    "remaining" real,
    "amount" bigint,
    "event_status" text,
    "link_to_event" text,
    PRIMARY KEY ("budget_id"),
    FOREIGN KEY ("link_to_event") REFERENCES "event" ("event_id")
)
```

## event

Locator: `information_schema.columns#event`

```text
CREATE TABLE "event" (
    "event_id" text NOT NULL,
    "event_name" text,
    "event_date" text,
    "type" text,
    "notes" text,
    "location" text,
    "status" text,
    PRIMARY KEY ("event_id")
)
```

## expense

Locator: `information_schema.columns#expense`

```text
CREATE TABLE "expense" (
    "expense_id" text NOT NULL,
    "expense_description" text,
    "expense_date" text,
    "cost" real,
    "approved" text,
    "link_to_member" text,
    "link_to_budget" text,
    PRIMARY KEY ("expense_id"),
    FOREIGN KEY ("link_to_budget") REFERENCES "budget" ("budget_id"),
    FOREIGN KEY ("link_to_member") REFERENCES "member" ("member_id")
)
```

## income

Locator: `information_schema.columns#income`

```text
CREATE TABLE "income" (
    "income_id" text NOT NULL,
    "date_received" text,
    "amount" bigint,
    "source" text,
    "notes" text,
    "link_to_member" text,
    PRIMARY KEY ("income_id"),
    FOREIGN KEY ("link_to_member") REFERENCES "member" ("member_id")
)
```

## major

Locator: `information_schema.columns#major`

```text
CREATE TABLE "major" (
    "major_id" text NOT NULL,
    "major_name" text,
    "department" text,
    "college" text,
    PRIMARY KEY ("major_id")
)
```

## member

Locator: `information_schema.columns#member`

```text
CREATE TABLE "member" (
    "member_id" text NOT NULL,
    "first_name" text,
    "last_name" text,
    "email" text,
    "position" text,
    "t_shirt_size" text,
    "phone" text,
    "zip" bigint,
    "link_to_major" text,
    PRIMARY KEY ("member_id"),
    FOREIGN KEY ("link_to_major") REFERENCES "major" ("major_id"),
    FOREIGN KEY ("zip") REFERENCES "zip_code" ("zip_code")
)
```

## zip-code

Locator: `information_schema.columns#zip_code`

```text
CREATE TABLE "zip_code" (
    "zip_code" bigint NOT NULL,
    "type" text,
    "city" text,
    "county" text,
    "state" text,
    "short_state" text,
    PRIMARY KEY ("zip_code")
)
```
