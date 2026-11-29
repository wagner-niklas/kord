---
type: reference
title: Original SQLite schema
description: The CREATE TABLE statements of the database's original SQLite file debit_card_specializing.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/debit-card-specializing/
'@id': references/original-schema
'@type': Reference
isPartOf: ./
page: references/original-schema.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: original-schema
lifecycle: accepted
passage:
- '@id': references/original-schema#customers
  '@type': Passage
  locator: sqlite_master#customers
  text: "CREATE TABLE customers\n(\n    CustomerID INTEGER UNIQUE     not null\n        primary key,\n    Segment    TEXT null,\n    Currency   TEXT null\n)"
  textKind: verbatim-ddl
  sourceVersion: b3d149ad05746dbbe5116e229e17e18f09c39db43cf117d9ef3441753608b691
  passageSha256: 034e9af32e2be9db201819316c90ed3ab09692b33b2121969be4a3490661a7f2
  label: 'Original SQLite schema: customers'
- '@id': references/original-schema#gasstations
  '@type': Passage
  locator: sqlite_master#gasstations
  text: "CREATE TABLE gasstations\n(\n    GasStationID INTEGER    UNIQUE   not null\n        primary key,\n    ChainID      INTEGER          null,\n    Country      TEXT null,\n    Segment      TEXT null\n)"
  textKind: verbatim-ddl
  sourceVersion: b3d149ad05746dbbe5116e229e17e18f09c39db43cf117d9ef3441753608b691
  passageSha256: 93204bb1e48ef31eff0d203cefe31274fe756f1c5b958b557ddaccbb0370c72d
  label: 'Original SQLite schema: gasstations'
- '@id': references/original-schema#products
  '@type': Passage
  locator: sqlite_master#products
  text: "CREATE TABLE products\n(\n    ProductID   INTEGER   UNIQUE      not null\n        primary key,\n    Description TEXT null\n)"
  textKind: verbatim-ddl
  sourceVersion: b3d149ad05746dbbe5116e229e17e18f09c39db43cf117d9ef3441753608b691
  passageSha256: e9637d7da1a0b8ba7ef465cb8d752236c88aacf3b30ba1b36ebfeb2a9eb15234
  label: 'Original SQLite schema: products'
- '@id': references/original-schema#transactions-1k
  '@type': Passage
  locator: sqlite_master#transactions_1k
  text: "CREATE TABLE \"transactions_1k\"\n(\n    TransactionID INTEGER\n        primary key autoincrement,\n    Date          DATE,\n    Time          TEXT,\n    CustomerID    INTEGER,\n    CardID        INTEGER,\n    GasStationID  INTEGER,\n    ProductID     INTEGER,\n    Amount        INTEGER,\n    Price         REAL\n)"
  textKind: verbatim-ddl
  sourceVersion: b3d149ad05746dbbe5116e229e17e18f09c39db43cf117d9ef3441753608b691
  passageSha256: ffa7f03ef0ef7a6f5ce8d3868628241acc35cc7d9a0d870a1e0eb073a1a2c6be
  label: 'Original SQLite schema: transactions-1k'
- '@id': references/original-schema#yearmonth
  '@type': Passage
  locator: sqlite_master#yearmonth
  text: "CREATE TABLE \"yearmonth\"\n(\n    CustomerID  INTEGER not null\n        references customers\n            on update cascade on delete cascade\n        references customers,\n    Date        TEXT    not null,\n    Consumption REAL,\n    primary key (Date, CustomerID)\n)"
  textKind: verbatim-ddl
  sourceVersion: b3d149ad05746dbbe5116e229e17e18f09c39db43cf117d9ef3441753608b691
  passageSha256: 05730f2f4a6ecf8c0e12cbdb62151568812392b0e0b6f0b8194e73c1989ee392
  label: 'Original SQLite schema: yearmonth'
---

# Original SQLite schema

## customers

Locator: `sqlite_master#customers`

```text
CREATE TABLE customers
(
    CustomerID INTEGER UNIQUE     not null
        primary key,
    Segment    TEXT null,
    Currency   TEXT null
)
```

## gasstations

Locator: `sqlite_master#gasstations`

```text
CREATE TABLE gasstations
(
    GasStationID INTEGER    UNIQUE   not null
        primary key,
    ChainID      INTEGER          null,
    Country      TEXT null,
    Segment      TEXT null
)
```

## products

Locator: `sqlite_master#products`

```text
CREATE TABLE products
(
    ProductID   INTEGER   UNIQUE      not null
        primary key,
    Description TEXT null
)
```

## transactions-1k

Locator: `sqlite_master#transactions_1k`

```text
CREATE TABLE "transactions_1k"
(
    TransactionID INTEGER
        primary key autoincrement,
    Date          DATE,
    Time          TEXT,
    CustomerID    INTEGER,
    CardID        INTEGER,
    GasStationID  INTEGER,
    ProductID     INTEGER,
    Amount        INTEGER,
    Price         REAL
)
```

## yearmonth

Locator: `sqlite_master#yearmonth`

```text
CREATE TABLE "yearmonth"
(
    CustomerID  INTEGER not null
        references customers
            on update cascade on delete cascade
        references customers,
    Date        TEXT    not null,
    Consumption REAL,
    primary key (Date, CustomerID)
)
```
