---
type: reference
title: Original SQLite schema
description: The CREATE TABLE statements of the database's original SQLite file superstore.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/superstore/
'@id': references/original-schema
'@type': Reference
isPartOf: ./
page: references/original-schema.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: original-schema
lifecycle: accepted
passage:
- '@id': references/original-schema#central-superstore
  '@type': Passage
  locator: sqlite_master#central_superstore
  text: "CREATE TABLE central_superstore\n(\n    \"Row ID\"      INTEGER\n            primary key,\n    \"Order ID\"    TEXT,\n    \"Order Date\"  DATE,\n    \"Ship Date\"   DATE,\n    \"Ship Mode\"   TEXT,\n    \"Customer ID\" TEXT,\n    Region        TEXT,\n    \"Product ID\"  TEXT,\n    Sales         REAL,\n    Quantity      INTEGER,\n    Discount      REAL,\n    Profit        REAL,\n    foreign key (\"Customer ID\", Region) references people(\"Customer ID\",Region),\n    foreign key (\"Product ID\", Region) references product(\"Product ID\",Region)\n)"
  textKind: verbatim-ddl
  sourceVersion: 6090a5d5214c49b4eb41ab793e87c370bf54973febe6a017d569c6d0c245ab77
  passageSha256: 6deb26ff18253c462db2e2c65b9f867426621d6a39b2ea3a23d1c5f9c696d5b0
  label: 'Original SQLite schema: central-superstore'
- '@id': references/original-schema#east-superstore
  '@type': Passage
  locator: sqlite_master#east_superstore
  text: "CREATE TABLE east_superstore\n(\n    \"Row ID\"      INTEGER\n            primary key,\n    \"Order ID\"    TEXT,\n    \"Order Date\"  DATE,\n    \"Ship Date\"   DATE,\n    \"Ship Mode\"   TEXT,\n    \"Customer ID\" TEXT,\n    Region        TEXT,\n    \"Product ID\"  TEXT,\n    Sales         REAL,\n    Quantity      INTEGER,\n    Discount      REAL,\n    Profit        REAL,\n    foreign key (\"Customer ID\", Region) references people(\"Customer ID\",Region),\n    foreign key (\"Product ID\", Region) references product(\"Product ID\",Region)\n)"
  textKind: verbatim-ddl
  sourceVersion: 6090a5d5214c49b4eb41ab793e87c370bf54973febe6a017d569c6d0c245ab77
  passageSha256: 56ca3194d1ad9d71d67f731cc825df17755590dcb59aa72146c4fbdba51d369e
  label: 'Original SQLite schema: east-superstore'
- '@id': references/original-schema#people
  '@type': Passage
  locator: sqlite_master#people
  text: "CREATE TABLE people\n(\n    \"Customer ID\"   TEXT,\n    \"Customer Name\" TEXT,\n    Segment         TEXT,\n    Country         TEXT,\n    City            TEXT,\n    State           TEXT,\n    \"Postal Code\"   INTEGER,\n    Region          TEXT,\n    primary key (\"Customer ID\", Region)\n)"
  textKind: verbatim-ddl
  sourceVersion: 6090a5d5214c49b4eb41ab793e87c370bf54973febe6a017d569c6d0c245ab77
  passageSha256: 2834c532cffa53f4504a935a8e4fb20aa315f543b6fd88cb6b9cce3884341e52
  label: 'Original SQLite schema: people'
- '@id': references/original-schema#product
  '@type': Passage
  locator: sqlite_master#product
  text: "CREATE TABLE product\n(\n    \"Product ID\"   TEXT,\n    \"Product Name\" TEXT,\n    Category       TEXT,\n    \"Sub-Category\" TEXT,\n    Region         TEXT,\n    primary key (\"Product ID\", Region)\n)"
  textKind: verbatim-ddl
  sourceVersion: 6090a5d5214c49b4eb41ab793e87c370bf54973febe6a017d569c6d0c245ab77
  passageSha256: 074e9ddf40ef5e77d79fd759867eb71e81ab249f2c3af5df42f37d1381e0e760
  label: 'Original SQLite schema: product'
- '@id': references/original-schema#south-superstore
  '@type': Passage
  locator: sqlite_master#south_superstore
  text: "CREATE TABLE south_superstore\n(\n    \"Row ID\"      INTEGER\n            primary key,\n    \"Order ID\"    TEXT,\n    \"Order Date\"  DATE,\n    \"Ship Date\"   DATE,\n    \"Ship Mode\"   TEXT,\n    \"Customer ID\" TEXT,\n    Region        TEXT,\n    \"Product ID\"  TEXT,\n    Sales         REAL,\n    Quantity      INTEGER,\n    Discount      REAL,\n    Profit        REAL,\n    foreign key (\"Customer ID\", Region) references people(\"Customer ID\",Region),\n    foreign key (\"Product ID\", Region) references product(\"Product ID\",Region)\n)"
  textKind: verbatim-ddl
  sourceVersion: 6090a5d5214c49b4eb41ab793e87c370bf54973febe6a017d569c6d0c245ab77
  passageSha256: ad1508e6cc2ba246f62a381f4c09be7f3ec97990574503d994e691954297ce23
  label: 'Original SQLite schema: south-superstore'
- '@id': references/original-schema#west-superstore
  '@type': Passage
  locator: sqlite_master#west_superstore
  text: "CREATE TABLE west_superstore\n(\n    \"Row ID\"      INTEGER\n            primary key,\n    \"Order ID\"    TEXT,\n    \"Order Date\"  DATE,\n    \"Ship Date\"   DATE,\n    \"Ship Mode\"   TEXT,\n    \"Customer ID\" TEXT,\n    Region        TEXT,\n    \"Product ID\"  TEXT,\n    Sales         REAL,\n    Quantity      INTEGER,\n    Discount      REAL,\n    Profit        REAL,\n    foreign key (\"Customer ID\", Region) references people(\"Customer ID\",Region),\n    foreign key (\"Product ID\", Region) references product(\"Product ID\",Region)\n)"
  textKind: verbatim-ddl
  sourceVersion: 6090a5d5214c49b4eb41ab793e87c370bf54973febe6a017d569c6d0c245ab77
  passageSha256: 569f3a61bf0ad4d82c77d138971c8f564be3944a615a6233a9f05b480331ec24
  label: 'Original SQLite schema: west-superstore'
---

# Original SQLite schema

## central-superstore

Locator: `sqlite_master#central_superstore`

```text
CREATE TABLE central_superstore
(
    "Row ID"      INTEGER
            primary key,
    "Order ID"    TEXT,
    "Order Date"  DATE,
    "Ship Date"   DATE,
    "Ship Mode"   TEXT,
    "Customer ID" TEXT,
    Region        TEXT,
    "Product ID"  TEXT,
    Sales         REAL,
    Quantity      INTEGER,
    Discount      REAL,
    Profit        REAL,
    foreign key ("Customer ID", Region) references people("Customer ID",Region),
    foreign key ("Product ID", Region) references product("Product ID",Region)
)
```

## east-superstore

Locator: `sqlite_master#east_superstore`

```text
CREATE TABLE east_superstore
(
    "Row ID"      INTEGER
            primary key,
    "Order ID"    TEXT,
    "Order Date"  DATE,
    "Ship Date"   DATE,
    "Ship Mode"   TEXT,
    "Customer ID" TEXT,
    Region        TEXT,
    "Product ID"  TEXT,
    Sales         REAL,
    Quantity      INTEGER,
    Discount      REAL,
    Profit        REAL,
    foreign key ("Customer ID", Region) references people("Customer ID",Region),
    foreign key ("Product ID", Region) references product("Product ID",Region)
)
```

## people

Locator: `sqlite_master#people`

```text
CREATE TABLE people
(
    "Customer ID"   TEXT,
    "Customer Name" TEXT,
    Segment         TEXT,
    Country         TEXT,
    City            TEXT,
    State           TEXT,
    "Postal Code"   INTEGER,
    Region          TEXT,
    primary key ("Customer ID", Region)
)
```

## product

Locator: `sqlite_master#product`

```text
CREATE TABLE product
(
    "Product ID"   TEXT,
    "Product Name" TEXT,
    Category       TEXT,
    "Sub-Category" TEXT,
    Region         TEXT,
    primary key ("Product ID", Region)
)
```

## south-superstore

Locator: `sqlite_master#south_superstore`

```text
CREATE TABLE south_superstore
(
    "Row ID"      INTEGER
            primary key,
    "Order ID"    TEXT,
    "Order Date"  DATE,
    "Ship Date"   DATE,
    "Ship Mode"   TEXT,
    "Customer ID" TEXT,
    Region        TEXT,
    "Product ID"  TEXT,
    Sales         REAL,
    Quantity      INTEGER,
    Discount      REAL,
    Profit        REAL,
    foreign key ("Customer ID", Region) references people("Customer ID",Region),
    foreign key ("Product ID", Region) references product("Product ID",Region)
)
```

## west-superstore

Locator: `sqlite_master#west_superstore`

```text
CREATE TABLE west_superstore
(
    "Row ID"      INTEGER
            primary key,
    "Order ID"    TEXT,
    "Order Date"  DATE,
    "Ship Date"   DATE,
    "Ship Mode"   TEXT,
    "Customer ID" TEXT,
    Region        TEXT,
    "Product ID"  TEXT,
    Sales         REAL,
    Quantity      INTEGER,
    Discount      REAL,
    Profit        REAL,
    foreign key ("Customer ID", Region) references people("Customer ID",Region),
    foreign key ("Product ID", Region) references product("Product ID",Region)
)
```
