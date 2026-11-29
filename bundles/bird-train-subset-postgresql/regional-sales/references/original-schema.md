---
type: reference
title: Original SQLite schema
description: The CREATE TABLE statements of the database's original SQLite file regional_sales.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/regional-sales/
'@id': references/original-schema
'@type': Reference
isPartOf: ./
page: references/original-schema.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: original-schema
lifecycle: accepted
passage:
- '@id': references/original-schema#customers
  '@type': Passage
  locator: sqlite_master#Customers
  text: "CREATE TABLE Customers\n(\n    CustomerID       INTEGER\n        constraint Customers_pk\n            primary key,\n    \"Customer Names\" TEXT\n)"
  textKind: verbatim-ddl
  sourceVersion: 9820888505c30dfd913738265ddb9150bf1c33a93e1b236313964ada98423a0c
  passageSha256: a0764882d35c56ae1dd073e22eb17ef8cdf81ac5bda0deede155fa0f64cbf6f6
  label: 'Original SQLite schema: customers'
- '@id': references/original-schema#products
  '@type': Passage
  locator: sqlite_master#Products
  text: "CREATE TABLE Products\n(\n    ProductID      INTEGER\n        constraint Products_pk\n            primary key,\n    \"Product Name\" TEXT\n)"
  textKind: verbatim-ddl
  sourceVersion: 9820888505c30dfd913738265ddb9150bf1c33a93e1b236313964ada98423a0c
  passageSha256: ad146d603e0d7420663bd627357ee19756d24fc386024f88335c5b48add10241
  label: 'Original SQLite schema: products'
- '@id': references/original-schema#regions
  '@type': Passage
  locator: sqlite_master#Regions
  text: "CREATE TABLE Regions\n(\n    StateCode TEXT\n        constraint Regions_pk\n            primary key,\n    State     TEXT,\n    Region    TEXT\n)"
  textKind: verbatim-ddl
  sourceVersion: 9820888505c30dfd913738265ddb9150bf1c33a93e1b236313964ada98423a0c
  passageSha256: db9c8eaf2def5d92771203f1d58e27a31fafc42d91465d50c53250eff9665d37
  label: 'Original SQLite schema: regions'
- '@id': references/original-schema#sales-orders
  '@type': Passage
  locator: sqlite_master#Sales Orders
  text: "CREATE TABLE \"Sales Orders\"\n(\n    OrderNumber        TEXT\n        constraint \"Sales Orders_pk\"\n            primary key,\n    \"Sales Channel\"    TEXT,\n    WarehouseCode      TEXT,\n    ProcuredDate       TEXT,\n    OrderDate          TEXT,\n    ShipDate           TEXT,\n    DeliveryDate       TEXT,\n    CurrencyCode       TEXT,\n    _SalesTeamID       INTEGER\n        constraint \"Sales Orders_Sales Team_SalesTeamID_fk\"\n            references \"Sales Team\"(SalesTeamID),\n    _CustomerID        INTEGER\n        constraint \"Sales Orders_Customers_CustomerID_fk\"\n            references Customers(CustomerID),\n    _StoreID           INTEGER\n        constraint \"Sales Orders_Store Locations_StoreID_fk\"\n            references \"Store Locations\"(StoreID),\n    _ProductID         INTEGER\n        constraint \"Sales Orders_Products_ProductID_fk\"\n            references Products(ProductID),\n    \"Order Quantity\"   INTEGER,\n    \"Discount Applied\" REAL,\n    \"Unit Price\"       TEXT,\n    \"Unit Cost\"        TEXT\n)"
  textKind: verbatim-ddl
  sourceVersion: 9820888505c30dfd913738265ddb9150bf1c33a93e1b236313964ada98423a0c
  passageSha256: 63132158f88f0791eefa15fa802b64c86563ed42d3bfac61b14d9af5056db92e
  label: 'Original SQLite schema: sales-orders'
- '@id': references/original-schema#sales-team
  '@type': Passage
  locator: sqlite_master#Sales Team
  text: "CREATE TABLE \"Sales Team\"\n(\n    SalesTeamID  INTEGER\n        constraint \"Sales Team_pk\"\n            primary key,\n    \"Sales Team\" TEXT,\n    Region       TEXT\n)"
  textKind: verbatim-ddl
  sourceVersion: 9820888505c30dfd913738265ddb9150bf1c33a93e1b236313964ada98423a0c
  passageSha256: 92dd148f53d1913f54b5722d1ff779a11d6022746b5a93cd9ff91976c74612c6
  label: 'Original SQLite schema: sales-team'
- '@id': references/original-schema#store-locations
  '@type': Passage
  locator: sqlite_master#Store Locations
  text: "CREATE TABLE \"Store Locations\"\n(\n    StoreID            INTEGER\n        constraint \"Store Locations_pk\"\n            primary key,\n    \"City Name\"        TEXT,\n    County             TEXT,\n    StateCode          TEXT\n        constraint \"Store Locations_Regions_StateCode_fk\"\n            references Regions(StateCode),\n    State              TEXT,\n    Type               TEXT,\n    Latitude           REAL,\n    Longitude          REAL,\n    AreaCode           INTEGER,\n    Population         INTEGER,\n    \"Household Income\" INTEGER,\n    \"Median Income\"    INTEGER,\n    \"Land Area\"        INTEGER,\n    \"Water Area\"       INTEGER,\n    \"Time Zone\"        TEXT\n)"
  textKind: verbatim-ddl
  sourceVersion: 9820888505c30dfd913738265ddb9150bf1c33a93e1b236313964ada98423a0c
  passageSha256: 9d1aa7475f6ca74f82136d1bcaa092fc868cde5de54b7d89aeb0317dfa35a29a
  label: 'Original SQLite schema: store-locations'
---

# Original SQLite schema

## customers

Locator: `sqlite_master#Customers`

```text
CREATE TABLE Customers
(
    CustomerID       INTEGER
        constraint Customers_pk
            primary key,
    "Customer Names" TEXT
)
```

## products

Locator: `sqlite_master#Products`

```text
CREATE TABLE Products
(
    ProductID      INTEGER
        constraint Products_pk
            primary key,
    "Product Name" TEXT
)
```

## regions

Locator: `sqlite_master#Regions`

```text
CREATE TABLE Regions
(
    StateCode TEXT
        constraint Regions_pk
            primary key,
    State     TEXT,
    Region    TEXT
)
```

## sales-orders

Locator: `sqlite_master#Sales Orders`

```text
CREATE TABLE "Sales Orders"
(
    OrderNumber        TEXT
        constraint "Sales Orders_pk"
            primary key,
    "Sales Channel"    TEXT,
    WarehouseCode      TEXT,
    ProcuredDate       TEXT,
    OrderDate          TEXT,
    ShipDate           TEXT,
    DeliveryDate       TEXT,
    CurrencyCode       TEXT,
    _SalesTeamID       INTEGER
        constraint "Sales Orders_Sales Team_SalesTeamID_fk"
            references "Sales Team"(SalesTeamID),
    _CustomerID        INTEGER
        constraint "Sales Orders_Customers_CustomerID_fk"
            references Customers(CustomerID),
    _StoreID           INTEGER
        constraint "Sales Orders_Store Locations_StoreID_fk"
            references "Store Locations"(StoreID),
    _ProductID         INTEGER
        constraint "Sales Orders_Products_ProductID_fk"
            references Products(ProductID),
    "Order Quantity"   INTEGER,
    "Discount Applied" REAL,
    "Unit Price"       TEXT,
    "Unit Cost"        TEXT
)
```

## sales-team

Locator: `sqlite_master#Sales Team`

```text
CREATE TABLE "Sales Team"
(
    SalesTeamID  INTEGER
        constraint "Sales Team_pk"
            primary key,
    "Sales Team" TEXT,
    Region       TEXT
)
```

## store-locations

Locator: `sqlite_master#Store Locations`

```text
CREATE TABLE "Store Locations"
(
    StoreID            INTEGER
        constraint "Store Locations_pk"
            primary key,
    "City Name"        TEXT,
    County             TEXT,
    StateCode          TEXT
        constraint "Store Locations_Regions_StateCode_fk"
            references Regions(StateCode),
    State              TEXT,
    Type               TEXT,
    Latitude           REAL,
    Longitude          REAL,
    AreaCode           INTEGER,
    Population         INTEGER,
    "Household Income" INTEGER,
    "Median Income"    INTEGER,
    "Land Area"        INTEGER,
    "Water Area"       INTEGER,
    "Time Zone"        TEXT
)
```
