---
type: reference
title: Original SQLite schema
description: The CREATE TABLE statements of the database's original SQLite file financial.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': references/original-schema
'@type': Reference
isPartOf: ./
page: references/original-schema.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: original-schema
lifecycle: accepted
passage:
- '@id': references/original-schema#account
  '@type': Passage
  locator: sqlite_master#account
  text: "CREATE TABLE account\n(\n    account_id  INTEGER default 0 not null\n        primary key,\n    district_id INTEGER default 0 not null,\n    frequency   TEXT   not null,\n    date        DATE          not null,\n    foreign key (district_id) references district (district_id)\n)"
  textKind: verbatim-ddl
  sourceVersion: d15d89cdb068a202b6f2b99342af44dffc1d52545b39ceaf62efdc0ba570101e
  passageSha256: 65cdf2cd667b952928f7f8fbe61a2d9e9b542b554a93873eef9f59f926f8459c
  label: 'Original SQLite schema: account'
- '@id': references/original-schema#card
  '@type': Passage
  locator: sqlite_master#card
  text: "CREATE TABLE card\n(\n    card_id INTEGER default 0 not null\n        primary key,\n    disp_id INTEGER           not null,\n    type    TEXT    not null,\n    issued  DATE          not null,\n    foreign key (disp_id) references disp (disp_id)\n)"
  textKind: verbatim-ddl
  sourceVersion: d15d89cdb068a202b6f2b99342af44dffc1d52545b39ceaf62efdc0ba570101e
  passageSha256: 1f1562f6da1c13d46e5dc49416470864323b1dd2a7956608fb6eceb8e7b58d34
  label: 'Original SQLite schema: card'
- '@id': references/original-schema#client
  '@type': Passage
  locator: sqlite_master#client
  text: "CREATE TABLE client\n(\n    client_id   INTEGER        not null\n        primary key,\n    gender      TEXT not null,\n    birth_date  DATE       not null,\n    district_id INTEGER        not null,\n    foreign key (district_id) references district (district_id)\n)"
  textKind: verbatim-ddl
  sourceVersion: d15d89cdb068a202b6f2b99342af44dffc1d52545b39ceaf62efdc0ba570101e
  passageSha256: 0673ce1227decd5f2683fd052d4296708e2e21c74535e2af39eb61e1ade3f11c
  label: 'Original SQLite schema: client'
- '@id': references/original-schema#disp
  '@type': Passage
  locator: sqlite_master#disp
  text: "CREATE TABLE disp\n(\n    disp_id    INTEGER        not null\n        primary key,\n    client_id  INTEGER        not null,\n    account_id INTEGER        not null,\n    type      TEXT not null,\n    foreign key (account_id) references account (account_id),\n    foreign key (client_id) references client (client_id)\n)"
  textKind: verbatim-ddl
  sourceVersion: d15d89cdb068a202b6f2b99342af44dffc1d52545b39ceaf62efdc0ba570101e
  passageSha256: bdd0cbea62cf63f842a4aa7f912ea5be5cb18fef0bdf8f01f49dc5422da9b655
  label: 'Original SQLite schema: disp'
- '@id': references/original-schema#district
  '@type': Passage
  locator: sqlite_master#district
  text: "CREATE TABLE district\n(\n    district_id INTEGER default 0 not null\n        primary key,\n    A2          TEXT   not null,\n    A3          TEXT   not null,\n    A4          TEXT       not null,\n    A5          TEXT           not null,\n    A6          TEXT           not null,\n    A7          TEXT           not null,\n    A8          INTEGER        not null,\n    A9          INTEGER           not null,\n    A10         REAL not null,\n    A11         INTEGER           not null,\n    A12         REAL null,\n    A13         REAL not null,\n    A14         INTEGER           not null,\n    A15         INTEGER        null,\n    A16         INTEGER          not null\n)"
  textKind: verbatim-ddl
  sourceVersion: d15d89cdb068a202b6f2b99342af44dffc1d52545b39ceaf62efdc0ba570101e
  passageSha256: 7bd0d5b1b22da2f52a8bc7cabecc080e0f85297458fa4ad3ce9ad6f9a4b5657c
  label: 'Original SQLite schema: district'
- '@id': references/original-schema#loan
  '@type': Passage
  locator: sqlite_master#loan
  text: "CREATE TABLE loan\n(\n    loan_id    INTEGER default 0 not null\n        primary key,\n    account_id INTEGER           not null,\n    date       DATE          not null,\n    amount     INTEGER           not null,\n    duration   INTEGER           not null,\n    payments   REAL not null,\n    status     TEXT    not null,\n    foreign key (account_id) references account (account_id)\n)"
  textKind: verbatim-ddl
  sourceVersion: d15d89cdb068a202b6f2b99342af44dffc1d52545b39ceaf62efdc0ba570101e
  passageSha256: e3b00e50e2ee6f25270afd15f50295ffdd04e7c6a3458489cc19979d8495fcae
  label: 'Original SQLite schema: loan'
- '@id': references/original-schema#order
  '@type': Passage
  locator: sqlite_master#order
  text: "CREATE TABLE `order`\n(\n    order_id   INTEGER default 0 not null\n        primary key,\n    account_id INTEGER           not null,\n    bank_to    TEXT    not null,\n    account_to INTEGER           not null,\n    amount     REAL not null,\n    k_symbol   TEXT    not null,\n    foreign key (account_id) references account (account_id)\n)"
  textKind: verbatim-ddl
  sourceVersion: d15d89cdb068a202b6f2b99342af44dffc1d52545b39ceaf62efdc0ba570101e
  passageSha256: f59da689d0a272b311d51a718aca58b1a3b36217fbcbbdaeafe87dc6c3dcb1ff
  label: 'Original SQLite schema: order'
- '@id': references/original-schema#trans
  '@type': Passage
  locator: sqlite_master#trans
  text: "CREATE TABLE trans\n(\n    trans_id   INTEGER default 0    not null\n        primary key,\n    account_id INTEGER default 0    not null,\n    date       DATE             not null,\n    type       TEXT       not null,\n    operation  TEXT      null,\n    amount     INTEGER              not null,\n    balance    INTEGER             not null,\n    k_symbol   TEXT      null,\n    bank       TEXT       null,\n    account    INTEGER          null,\n    foreign key (account_id) references account (account_id)\n)"
  textKind: verbatim-ddl
  sourceVersion: d15d89cdb068a202b6f2b99342af44dffc1d52545b39ceaf62efdc0ba570101e
  passageSha256: 25c464692a8d0f5571f6fd19ef36d66e54237fe764bd8c0128e81e150a9e6149
  label: 'Original SQLite schema: trans'
---

# Original SQLite schema

## account

Locator: `sqlite_master#account`

```text
CREATE TABLE account
(
    account_id  INTEGER default 0 not null
        primary key,
    district_id INTEGER default 0 not null,
    frequency   TEXT   not null,
    date        DATE          not null,
    foreign key (district_id) references district (district_id)
)
```

## card

Locator: `sqlite_master#card`

```text
CREATE TABLE card
(
    card_id INTEGER default 0 not null
        primary key,
    disp_id INTEGER           not null,
    type    TEXT    not null,
    issued  DATE          not null,
    foreign key (disp_id) references disp (disp_id)
)
```

## client

Locator: `sqlite_master#client`

```text
CREATE TABLE client
(
    client_id   INTEGER        not null
        primary key,
    gender      TEXT not null,
    birth_date  DATE       not null,
    district_id INTEGER        not null,
    foreign key (district_id) references district (district_id)
)
```

## disp

Locator: `sqlite_master#disp`

```text
CREATE TABLE disp
(
    disp_id    INTEGER        not null
        primary key,
    client_id  INTEGER        not null,
    account_id INTEGER        not null,
    type      TEXT not null,
    foreign key (account_id) references account (account_id),
    foreign key (client_id) references client (client_id)
)
```

## district

Locator: `sqlite_master#district`

```text
CREATE TABLE district
(
    district_id INTEGER default 0 not null
        primary key,
    A2          TEXT   not null,
    A3          TEXT   not null,
    A4          TEXT       not null,
    A5          TEXT           not null,
    A6          TEXT           not null,
    A7          TEXT           not null,
    A8          INTEGER        not null,
    A9          INTEGER           not null,
    A10         REAL not null,
    A11         INTEGER           not null,
    A12         REAL null,
    A13         REAL not null,
    A14         INTEGER           not null,
    A15         INTEGER        null,
    A16         INTEGER          not null
)
```

## loan

Locator: `sqlite_master#loan`

```text
CREATE TABLE loan
(
    loan_id    INTEGER default 0 not null
        primary key,
    account_id INTEGER           not null,
    date       DATE          not null,
    amount     INTEGER           not null,
    duration   INTEGER           not null,
    payments   REAL not null,
    status     TEXT    not null,
    foreign key (account_id) references account (account_id)
)
```

## order

Locator: `sqlite_master#order`

```text
CREATE TABLE `order`
(
    order_id   INTEGER default 0 not null
        primary key,
    account_id INTEGER           not null,
    bank_to    TEXT    not null,
    account_to INTEGER           not null,
    amount     REAL not null,
    k_symbol   TEXT    not null,
    foreign key (account_id) references account (account_id)
)
```

## trans

Locator: `sqlite_master#trans`

```text
CREATE TABLE trans
(
    trans_id   INTEGER default 0    not null
        primary key,
    account_id INTEGER default 0    not null,
    date       DATE             not null,
    type       TEXT       not null,
    operation  TEXT      null,
    amount     INTEGER              not null,
    balance    INTEGER             not null,
    k_symbol   TEXT      null,
    bank       TEXT       null,
    account    INTEGER          null,
    foreign key (account_id) references account (account_id)
)
```
