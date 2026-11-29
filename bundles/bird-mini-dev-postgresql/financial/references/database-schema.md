---
type: reference
title: Declared PostgreSQL schema
description: The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#account
  '@type': Passage
  locator: information_schema.columns#account
  text: "CREATE TABLE \"account\" (\n    \"account_id\" bigint NOT NULL DEFAULT '0'::bigint,\n    \"district_id\" bigint DEFAULT '0'::bigint,\n    \"frequency\" text,\n    \"date\" date,\n    PRIMARY KEY (\"account_id\"),\n    FOREIGN KEY (\"district_id\") REFERENCES \"district\" (\"district_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: c09b4f3bfafc55043670a149261b0871b032fd3c21012db060ee86ece8b30b5c
  passageSha256: 3700e6bc9a870a4788572b97c441908227abf4106296248c74d1247bfc63beb9
  label: 'Declared PostgreSQL schema: account'
- '@id': references/database-schema#card
  '@type': Passage
  locator: information_schema.columns#card
  text: "CREATE TABLE \"card\" (\n    \"card_id\" bigint NOT NULL DEFAULT '0'::bigint,\n    \"disp_id\" bigint,\n    \"type\" text,\n    \"issued\" date,\n    PRIMARY KEY (\"card_id\"),\n    FOREIGN KEY (\"disp_id\") REFERENCES \"disp\" (\"disp_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: c09b4f3bfafc55043670a149261b0871b032fd3c21012db060ee86ece8b30b5c
  passageSha256: 1c2a4d05dd84e25fc94fef9a13ae77b2cac18905f2e83ed1790aaeb69b009f4d
  label: 'Declared PostgreSQL schema: card'
- '@id': references/database-schema#client
  '@type': Passage
  locator: information_schema.columns#client
  text: "CREATE TABLE \"client\" (\n    \"client_id\" bigint NOT NULL,\n    \"gender\" text,\n    \"birth_date\" date,\n    \"district_id\" bigint,\n    PRIMARY KEY (\"client_id\"),\n    FOREIGN KEY (\"district_id\") REFERENCES \"district\" (\"district_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: c09b4f3bfafc55043670a149261b0871b032fd3c21012db060ee86ece8b30b5c
  passageSha256: 8b5102b7012574c5cc3b71cbb5ace719e2893cec24a8927f6f9b492a504eaef4
  label: 'Declared PostgreSQL schema: client'
- '@id': references/database-schema#disp
  '@type': Passage
  locator: information_schema.columns#disp
  text: "CREATE TABLE \"disp\" (\n    \"disp_id\" bigint NOT NULL,\n    \"client_id\" bigint,\n    \"account_id\" bigint,\n    \"type\" text,\n    PRIMARY KEY (\"disp_id\"),\n    FOREIGN KEY (\"account_id\") REFERENCES \"account\" (\"account_id\"),\n    FOREIGN KEY (\"client_id\") REFERENCES \"client\" (\"client_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: c09b4f3bfafc55043670a149261b0871b032fd3c21012db060ee86ece8b30b5c
  passageSha256: 3f0b31b4cec355a0319dd79cc87f361c592a9551ec250dae27d947caaba244a0
  label: 'Declared PostgreSQL schema: disp'
- '@id': references/database-schema#district
  '@type': Passage
  locator: information_schema.columns#district
  text: "CREATE TABLE \"district\" (\n    \"district_id\" bigint NOT NULL DEFAULT '0'::bigint,\n    \"a2\" text,\n    \"a3\" text,\n    \"a4\" text,\n    \"a5\" text,\n    \"a6\" text,\n    \"a7\" text,\n    \"a8\" bigint,\n    \"a9\" bigint,\n    \"a10\" real,\n    \"a11\" bigint,\n    \"a12\" real,\n    \"a13\" real,\n    \"a14\" bigint,\n    \"a15\" bigint,\n    \"a16\" bigint,\n    PRIMARY KEY (\"district_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: c09b4f3bfafc55043670a149261b0871b032fd3c21012db060ee86ece8b30b5c
  passageSha256: a3c106fe056b0cd28e77af0592eba3edee207bee648e6ff51ee3f20c28f6cafc
  label: 'Declared PostgreSQL schema: district'
- '@id': references/database-schema#loan
  '@type': Passage
  locator: information_schema.columns#loan
  text: "CREATE TABLE \"loan\" (\n    \"loan_id\" bigint NOT NULL DEFAULT '0'::bigint,\n    \"account_id\" bigint,\n    \"date\" date,\n    \"amount\" bigint,\n    \"duration\" bigint,\n    \"payments\" real,\n    \"status\" text,\n    PRIMARY KEY (\"loan_id\"),\n    FOREIGN KEY (\"account_id\") REFERENCES \"account\" (\"account_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: c09b4f3bfafc55043670a149261b0871b032fd3c21012db060ee86ece8b30b5c
  passageSha256: c7c94eaed6abe73024a5f5e51e88b3c4f8091937574f93f750a92617f0cd567f
  label: 'Declared PostgreSQL schema: loan'
- '@id': references/database-schema#order
  '@type': Passage
  locator: information_schema.columns#order
  text: "CREATE TABLE \"order\" (\n    \"order_id\" bigint NOT NULL DEFAULT '0'::bigint,\n    \"account_id\" bigint,\n    \"bank_to\" text,\n    \"account_to\" bigint,\n    \"amount\" real,\n    \"k_symbol\" text,\n    PRIMARY KEY (\"order_id\"),\n    FOREIGN KEY (\"account_id\") REFERENCES \"account\" (\"account_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: c09b4f3bfafc55043670a149261b0871b032fd3c21012db060ee86ece8b30b5c
  passageSha256: 19e7f08a9579d8ae7858c17875241dd0121da767db9bc07e18f0cf73d0a7ad03
  label: 'Declared PostgreSQL schema: order'
- '@id': references/database-schema#trans
  '@type': Passage
  locator: information_schema.columns#trans
  text: "CREATE TABLE \"trans\" (\n    \"trans_id\" bigint NOT NULL DEFAULT '0'::bigint,\n    \"account_id\" bigint DEFAULT '0'::bigint,\n    \"date\" date,\n    \"type\" text,\n    \"operation\" text,\n    \"amount\" bigint,\n    \"balance\" bigint,\n    \"k_symbol\" text,\n    \"bank\" text,\n    \"account\" bigint,\n    PRIMARY KEY (\"trans_id\"),\n    FOREIGN KEY (\"account_id\") REFERENCES \"account\" (\"account_id\")\n)"
  textKind: verbatim-ddl
  sourceVersion: c09b4f3bfafc55043670a149261b0871b032fd3c21012db060ee86ece8b30b5c
  passageSha256: 7c1b1894e7f5dbd97f59a003523f735085cb61b419d18ed83e619a8c461216b2
  label: 'Declared PostgreSQL schema: trans'
---

# Declared PostgreSQL schema

## account

Locator: `information_schema.columns#account`

```text
CREATE TABLE "account" (
    "account_id" bigint NOT NULL DEFAULT '0'::bigint,
    "district_id" bigint DEFAULT '0'::bigint,
    "frequency" text,
    "date" date,
    PRIMARY KEY ("account_id"),
    FOREIGN KEY ("district_id") REFERENCES "district" ("district_id")
)
```

## card

Locator: `information_schema.columns#card`

```text
CREATE TABLE "card" (
    "card_id" bigint NOT NULL DEFAULT '0'::bigint,
    "disp_id" bigint,
    "type" text,
    "issued" date,
    PRIMARY KEY ("card_id"),
    FOREIGN KEY ("disp_id") REFERENCES "disp" ("disp_id")
)
```

## client

Locator: `information_schema.columns#client`

```text
CREATE TABLE "client" (
    "client_id" bigint NOT NULL,
    "gender" text,
    "birth_date" date,
    "district_id" bigint,
    PRIMARY KEY ("client_id"),
    FOREIGN KEY ("district_id") REFERENCES "district" ("district_id")
)
```

## disp

Locator: `information_schema.columns#disp`

```text
CREATE TABLE "disp" (
    "disp_id" bigint NOT NULL,
    "client_id" bigint,
    "account_id" bigint,
    "type" text,
    PRIMARY KEY ("disp_id"),
    FOREIGN KEY ("account_id") REFERENCES "account" ("account_id"),
    FOREIGN KEY ("client_id") REFERENCES "client" ("client_id")
)
```

## district

Locator: `information_schema.columns#district`

```text
CREATE TABLE "district" (
    "district_id" bigint NOT NULL DEFAULT '0'::bigint,
    "a2" text,
    "a3" text,
    "a4" text,
    "a5" text,
    "a6" text,
    "a7" text,
    "a8" bigint,
    "a9" bigint,
    "a10" real,
    "a11" bigint,
    "a12" real,
    "a13" real,
    "a14" bigint,
    "a15" bigint,
    "a16" bigint,
    PRIMARY KEY ("district_id")
)
```

## loan

Locator: `information_schema.columns#loan`

```text
CREATE TABLE "loan" (
    "loan_id" bigint NOT NULL DEFAULT '0'::bigint,
    "account_id" bigint,
    "date" date,
    "amount" bigint,
    "duration" bigint,
    "payments" real,
    "status" text,
    PRIMARY KEY ("loan_id"),
    FOREIGN KEY ("account_id") REFERENCES "account" ("account_id")
)
```

## order

Locator: `information_schema.columns#order`

```text
CREATE TABLE "order" (
    "order_id" bigint NOT NULL DEFAULT '0'::bigint,
    "account_id" bigint,
    "bank_to" text,
    "account_to" bigint,
    "amount" real,
    "k_symbol" text,
    PRIMARY KEY ("order_id"),
    FOREIGN KEY ("account_id") REFERENCES "account" ("account_id")
)
```

## trans

Locator: `information_schema.columns#trans`

```text
CREATE TABLE "trans" (
    "trans_id" bigint NOT NULL DEFAULT '0'::bigint,
    "account_id" bigint DEFAULT '0'::bigint,
    "date" date,
    "type" text,
    "operation" text,
    "amount" bigint,
    "balance" bigint,
    "k_symbol" text,
    "bank" text,
    "account" bigint,
    PRIMARY KEY ("trans_id"),
    FOREIGN KEY ("account_id") REFERENCES "account" ("account_id")
)
```
