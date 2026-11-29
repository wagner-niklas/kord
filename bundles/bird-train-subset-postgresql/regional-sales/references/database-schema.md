---
type: reference
title: Declared PostgreSQL schema
description: The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/regional-sales/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#customers
  '@type': Passage
  locator: information_schema.columns#customers
  text: "CREATE TABLE \"customers\" (\n    \"customerid\" bigint NOT NULL,\n    \"Customer Names\" text,\n    PRIMARY KEY (\"customerid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: a4ee62f7902c23fe91a5aff8aa52d0ce4e4211806922ad0304b9d32c795e1609
  passageSha256: 78d3cccbbae00a208253134ae14b62bae4f8906404445e35bb3bb9b95ad3939d
  label: 'Declared PostgreSQL schema: customers'
- '@id': references/database-schema#products
  '@type': Passage
  locator: information_schema.columns#products
  text: "CREATE TABLE \"products\" (\n    \"productid\" bigint NOT NULL,\n    \"Product Name\" text,\n    PRIMARY KEY (\"productid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: a4ee62f7902c23fe91a5aff8aa52d0ce4e4211806922ad0304b9d32c795e1609
  passageSha256: b556ebb0e7f3ea82ffbb927be74d4d052bcc3842c3d68ec2159791e014d9e196
  label: 'Declared PostgreSQL schema: products'
- '@id': references/database-schema#regions
  '@type': Passage
  locator: information_schema.columns#regions
  text: "CREATE TABLE \"regions\" (\n    \"statecode\" text NOT NULL,\n    \"state\" text,\n    \"region\" text,\n    PRIMARY KEY (\"statecode\")\n)"
  textKind: verbatim-ddl
  sourceVersion: a4ee62f7902c23fe91a5aff8aa52d0ce4e4211806922ad0304b9d32c795e1609
  passageSha256: 9bff51876403da6cf66756532edbd26c72fa926ab265c6d3eee1c44af9311ebb
  label: 'Declared PostgreSQL schema: regions'
- '@id': references/database-schema#sales-orders
  '@type': Passage
  locator: information_schema.columns#sales orders
  text: "CREATE TABLE \"sales orders\" (\n    \"ordernumber\" text NOT NULL,\n    \"Sales Channel\" text,\n    \"warehousecode\" text,\n    \"procureddate\" text,\n    \"orderdate\" text,\n    \"shipdate\" text,\n    \"deliverydate\" text,\n    \"currencycode\" text,\n    \"_salesteamid\" bigint,\n    \"_customerid\" bigint,\n    \"_storeid\" bigint,\n    \"_productid\" bigint,\n    \"Order Quantity\" bigint,\n    \"Discount Applied\" real,\n    \"Unit Price\" text,\n    \"Unit Cost\" text,\n    PRIMARY KEY (\"ordernumber\"),\n    FOREIGN KEY (\"_productid\") REFERENCES \"products\" (\"productid\"),\n    FOREIGN KEY (\"_storeid\") REFERENCES \"store locations\" (\"storeid\"),\n    FOREIGN KEY (\"_customerid\") REFERENCES \"customers\" (\"customerid\"),\n    FOREIGN KEY (\"_salesteamid\") REFERENCES \"sales team\" (\"salesteamid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: a4ee62f7902c23fe91a5aff8aa52d0ce4e4211806922ad0304b9d32c795e1609
  passageSha256: a9d39218c5b135c5b91b68db67b7eb35a5d2eb97c5a9abfec718d22d322a1df8
  label: 'Declared PostgreSQL schema: sales-orders'
- '@id': references/database-schema#sales-team
  '@type': Passage
  locator: information_schema.columns#sales team
  text: "CREATE TABLE \"sales team\" (\n    \"salesteamid\" bigint NOT NULL,\n    \"Sales Team\" text,\n    \"region\" text,\n    PRIMARY KEY (\"salesteamid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: a4ee62f7902c23fe91a5aff8aa52d0ce4e4211806922ad0304b9d32c795e1609
  passageSha256: 71208254507caaac267398fac0be1752e95a80a0846040b97c6d44d78572ea07
  label: 'Declared PostgreSQL schema: sales-team'
- '@id': references/database-schema#store-locations
  '@type': Passage
  locator: information_schema.columns#store locations
  text: "CREATE TABLE \"store locations\" (\n    \"storeid\" bigint NOT NULL,\n    \"City Name\" text,\n    \"county\" text,\n    \"statecode\" text,\n    \"state\" text,\n    \"type\" text,\n    \"latitude\" real,\n    \"longitude\" real,\n    \"areacode\" bigint,\n    \"population\" bigint,\n    \"Household Income\" bigint,\n    \"Median Income\" bigint,\n    \"Land Area\" bigint,\n    \"Water Area\" bigint,\n    \"Time Zone\" text,\n    PRIMARY KEY (\"storeid\"),\n    FOREIGN KEY (\"statecode\") REFERENCES \"regions\" (\"statecode\")\n)"
  textKind: verbatim-ddl
  sourceVersion: a4ee62f7902c23fe91a5aff8aa52d0ce4e4211806922ad0304b9d32c795e1609
  passageSha256: 9b5f4427d0eb09578bf5f4a6402627771adaa1388557db9b3541e5aab5363f64
  label: 'Declared PostgreSQL schema: store-locations'
---

# Declared PostgreSQL schema

## customers

Locator: `information_schema.columns#customers`

```text
CREATE TABLE "customers" (
    "customerid" bigint NOT NULL,
    "Customer Names" text,
    PRIMARY KEY ("customerid")
)
```

## products

Locator: `information_schema.columns#products`

```text
CREATE TABLE "products" (
    "productid" bigint NOT NULL,
    "Product Name" text,
    PRIMARY KEY ("productid")
)
```

## regions

Locator: `information_schema.columns#regions`

```text
CREATE TABLE "regions" (
    "statecode" text NOT NULL,
    "state" text,
    "region" text,
    PRIMARY KEY ("statecode")
)
```

## sales-orders

Locator: `information_schema.columns#sales orders`

```text
CREATE TABLE "sales orders" (
    "ordernumber" text NOT NULL,
    "Sales Channel" text,
    "warehousecode" text,
    "procureddate" text,
    "orderdate" text,
    "shipdate" text,
    "deliverydate" text,
    "currencycode" text,
    "_salesteamid" bigint,
    "_customerid" bigint,
    "_storeid" bigint,
    "_productid" bigint,
    "Order Quantity" bigint,
    "Discount Applied" real,
    "Unit Price" text,
    "Unit Cost" text,
    PRIMARY KEY ("ordernumber"),
    FOREIGN KEY ("_productid") REFERENCES "products" ("productid"),
    FOREIGN KEY ("_storeid") REFERENCES "store locations" ("storeid"),
    FOREIGN KEY ("_customerid") REFERENCES "customers" ("customerid"),
    FOREIGN KEY ("_salesteamid") REFERENCES "sales team" ("salesteamid")
)
```

## sales-team

Locator: `information_schema.columns#sales team`

```text
CREATE TABLE "sales team" (
    "salesteamid" bigint NOT NULL,
    "Sales Team" text,
    "region" text,
    PRIMARY KEY ("salesteamid")
)
```

## store-locations

Locator: `information_schema.columns#store locations`

```text
CREATE TABLE "store locations" (
    "storeid" bigint NOT NULL,
    "City Name" text,
    "county" text,
    "statecode" text,
    "state" text,
    "type" text,
    "latitude" real,
    "longitude" real,
    "areacode" bigint,
    "population" bigint,
    "Household Income" bigint,
    "Median Income" bigint,
    "Land Area" bigint,
    "Water Area" bigint,
    "Time Zone" text,
    PRIMARY KEY ("storeid"),
    FOREIGN KEY ("statecode") REFERENCES "regions" ("statecode")
)
```
