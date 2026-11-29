---
type: reference
title: Declared PostgreSQL schema
description: The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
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
  text: "CREATE TABLE \"customers\" (\n    \"customernumber\" bigint NOT NULL,\n    \"customername\" text NOT NULL,\n    \"contactlastname\" text NOT NULL,\n    \"contactfirstname\" text NOT NULL,\n    \"phone\" text NOT NULL,\n    \"addressline1\" text NOT NULL,\n    \"addressline2\" text,\n    \"city\" text NOT NULL,\n    \"state\" text,\n    \"postalcode\" text,\n    \"country\" text NOT NULL,\n    \"salesrepemployeenumber\" bigint,\n    \"creditlimit\" real,\n    PRIMARY KEY (\"customernumber\"),\n    FOREIGN KEY (\"salesrepemployeenumber\") REFERENCES \"employees\" (\"employeenumber\")\n)"
  textKind: verbatim-ddl
  sourceVersion: a3597157035b6adf94d04c35b9bb5ed942c0c2e6d99d54db8e1c0f847bbe6300
  passageSha256: 10aa6e2940ebe544edf6145026c770f8b83a3754b5200672432704cf59022b73
  label: 'Declared PostgreSQL schema: customers'
- '@id': references/database-schema#employees
  '@type': Passage
  locator: information_schema.columns#employees
  text: "CREATE TABLE \"employees\" (\n    \"employeenumber\" bigint NOT NULL,\n    \"lastname\" text NOT NULL,\n    \"firstname\" text NOT NULL,\n    \"extension\" text NOT NULL,\n    \"email\" text NOT NULL,\n    \"officecode\" text NOT NULL,\n    \"reportsto\" bigint,\n    \"jobtitle\" text NOT NULL,\n    PRIMARY KEY (\"employeenumber\"),\n    FOREIGN KEY (\"reportsto\") REFERENCES \"employees\" (\"employeenumber\"),\n    FOREIGN KEY (\"officecode\") REFERENCES \"offices\" (\"officecode\")\n)"
  textKind: verbatim-ddl
  sourceVersion: a3597157035b6adf94d04c35b9bb5ed942c0c2e6d99d54db8e1c0f847bbe6300
  passageSha256: ad7602aebfdbf4dfcb39625786e919eea5f2479af56cea670c400da028bfc4ee
  label: 'Declared PostgreSQL schema: employees'
- '@id': references/database-schema#offices
  '@type': Passage
  locator: information_schema.columns#offices
  text: "CREATE TABLE \"offices\" (\n    \"officecode\" text NOT NULL,\n    \"city\" text NOT NULL,\n    \"phone\" text NOT NULL,\n    \"addressline1\" text NOT NULL,\n    \"addressline2\" text,\n    \"state\" text,\n    \"country\" text NOT NULL,\n    \"postalcode\" text NOT NULL,\n    \"territory\" text NOT NULL,\n    PRIMARY KEY (\"officecode\")\n)"
  textKind: verbatim-ddl
  sourceVersion: a3597157035b6adf94d04c35b9bb5ed942c0c2e6d99d54db8e1c0f847bbe6300
  passageSha256: b8be4298aac8b1032fb1b54a5b7adf76e68204aeae966f232cd618b35f819ccb
  label: 'Declared PostgreSQL schema: offices'
- '@id': references/database-schema#orderdetails
  '@type': Passage
  locator: information_schema.columns#orderdetails
  text: "CREATE TABLE \"orderdetails\" (\n    \"ordernumber\" bigint NOT NULL,\n    \"productcode\" text NOT NULL,\n    \"quantityordered\" bigint NOT NULL,\n    \"priceeach\" real NOT NULL,\n    \"orderlinenumber\" bigint NOT NULL,\n    PRIMARY KEY (\"ordernumber\", \"productcode\"),\n    FOREIGN KEY (\"productcode\") REFERENCES \"products\" (\"productcode\"),\n    FOREIGN KEY (\"ordernumber\") REFERENCES \"orders\" (\"ordernumber\")\n)"
  textKind: verbatim-ddl
  sourceVersion: a3597157035b6adf94d04c35b9bb5ed942c0c2e6d99d54db8e1c0f847bbe6300
  passageSha256: 8fdac37a841a4d03fe75dbe5c52c247757401e7ddf1e5f3623580d9f98103e68
  label: 'Declared PostgreSQL schema: orderdetails'
- '@id': references/database-schema#orders
  '@type': Passage
  locator: information_schema.columns#orders
  text: "CREATE TABLE \"orders\" (\n    \"ordernumber\" bigint NOT NULL,\n    \"orderdate\" date NOT NULL,\n    \"requireddate\" date NOT NULL,\n    \"shippeddate\" date,\n    \"status\" text NOT NULL,\n    \"comments\" text,\n    \"customernumber\" bigint NOT NULL,\n    PRIMARY KEY (\"ordernumber\"),\n    FOREIGN KEY (\"customernumber\") REFERENCES \"customers\" (\"customernumber\")\n)"
  textKind: verbatim-ddl
  sourceVersion: a3597157035b6adf94d04c35b9bb5ed942c0c2e6d99d54db8e1c0f847bbe6300
  passageSha256: 470e84e0a513f3c4806097453dc012349933638d6bf7c5deeec4264b118cf28d
  label: 'Declared PostgreSQL schema: orders'
- '@id': references/database-schema#payments
  '@type': Passage
  locator: information_schema.columns#payments
  text: "CREATE TABLE \"payments\" (\n    \"customernumber\" bigint NOT NULL,\n    \"checknumber\" text NOT NULL,\n    \"paymentdate\" date NOT NULL,\n    \"amount\" real NOT NULL,\n    PRIMARY KEY (\"customernumber\", \"checknumber\"),\n    FOREIGN KEY (\"customernumber\") REFERENCES \"customers\" (\"customernumber\")\n)"
  textKind: verbatim-ddl
  sourceVersion: a3597157035b6adf94d04c35b9bb5ed942c0c2e6d99d54db8e1c0f847bbe6300
  passageSha256: ef16ec8c9689d329407e14e23dc8cc6e30d1d3813ba349ad82ed8f6c6bdf0367
  label: 'Declared PostgreSQL schema: payments'
- '@id': references/database-schema#productlines
  '@type': Passage
  locator: information_schema.columns#productlines
  text: "CREATE TABLE \"productlines\" (\n    \"productline\" text NOT NULL,\n    \"textdescription\" text,\n    \"htmldescription\" text,\n    \"image\" bytea,\n    PRIMARY KEY (\"productline\")\n)"
  textKind: verbatim-ddl
  sourceVersion: a3597157035b6adf94d04c35b9bb5ed942c0c2e6d99d54db8e1c0f847bbe6300
  passageSha256: 31e9303f58bc5de437ffb254b21bb7d749361da46e62dd680e08e0e58738f722
  label: 'Declared PostgreSQL schema: productlines'
- '@id': references/database-schema#products
  '@type': Passage
  locator: information_schema.columns#products
  text: "CREATE TABLE \"products\" (\n    \"productcode\" text NOT NULL,\n    \"productname\" text NOT NULL,\n    \"productline\" text NOT NULL,\n    \"productscale\" text NOT NULL,\n    \"productvendor\" text NOT NULL,\n    \"productdescription\" text NOT NULL,\n    \"quantityinstock\" bigint NOT NULL,\n    \"buyprice\" real NOT NULL,\n    \"msrp\" real NOT NULL,\n    PRIMARY KEY (\"productcode\"),\n    FOREIGN KEY (\"productline\") REFERENCES \"productlines\" (\"productline\")\n)"
  textKind: verbatim-ddl
  sourceVersion: a3597157035b6adf94d04c35b9bb5ed942c0c2e6d99d54db8e1c0f847bbe6300
  passageSha256: 255173eddac9881fecdab8301bfcc2d7219fdb4fe649b5e0498a54ff8b4c69c7
  label: 'Declared PostgreSQL schema: products'
---

# Declared PostgreSQL schema

## customers

Locator: `information_schema.columns#customers`

```text
CREATE TABLE "customers" (
    "customernumber" bigint NOT NULL,
    "customername" text NOT NULL,
    "contactlastname" text NOT NULL,
    "contactfirstname" text NOT NULL,
    "phone" text NOT NULL,
    "addressline1" text NOT NULL,
    "addressline2" text,
    "city" text NOT NULL,
    "state" text,
    "postalcode" text,
    "country" text NOT NULL,
    "salesrepemployeenumber" bigint,
    "creditlimit" real,
    PRIMARY KEY ("customernumber"),
    FOREIGN KEY ("salesrepemployeenumber") REFERENCES "employees" ("employeenumber")
)
```

## employees

Locator: `information_schema.columns#employees`

```text
CREATE TABLE "employees" (
    "employeenumber" bigint NOT NULL,
    "lastname" text NOT NULL,
    "firstname" text NOT NULL,
    "extension" text NOT NULL,
    "email" text NOT NULL,
    "officecode" text NOT NULL,
    "reportsto" bigint,
    "jobtitle" text NOT NULL,
    PRIMARY KEY ("employeenumber"),
    FOREIGN KEY ("reportsto") REFERENCES "employees" ("employeenumber"),
    FOREIGN KEY ("officecode") REFERENCES "offices" ("officecode")
)
```

## offices

Locator: `information_schema.columns#offices`

```text
CREATE TABLE "offices" (
    "officecode" text NOT NULL,
    "city" text NOT NULL,
    "phone" text NOT NULL,
    "addressline1" text NOT NULL,
    "addressline2" text,
    "state" text,
    "country" text NOT NULL,
    "postalcode" text NOT NULL,
    "territory" text NOT NULL,
    PRIMARY KEY ("officecode")
)
```

## orderdetails

Locator: `information_schema.columns#orderdetails`

```text
CREATE TABLE "orderdetails" (
    "ordernumber" bigint NOT NULL,
    "productcode" text NOT NULL,
    "quantityordered" bigint NOT NULL,
    "priceeach" real NOT NULL,
    "orderlinenumber" bigint NOT NULL,
    PRIMARY KEY ("ordernumber", "productcode"),
    FOREIGN KEY ("productcode") REFERENCES "products" ("productcode"),
    FOREIGN KEY ("ordernumber") REFERENCES "orders" ("ordernumber")
)
```

## orders

Locator: `information_schema.columns#orders`

```text
CREATE TABLE "orders" (
    "ordernumber" bigint NOT NULL,
    "orderdate" date NOT NULL,
    "requireddate" date NOT NULL,
    "shippeddate" date,
    "status" text NOT NULL,
    "comments" text,
    "customernumber" bigint NOT NULL,
    PRIMARY KEY ("ordernumber"),
    FOREIGN KEY ("customernumber") REFERENCES "customers" ("customernumber")
)
```

## payments

Locator: `information_schema.columns#payments`

```text
CREATE TABLE "payments" (
    "customernumber" bigint NOT NULL,
    "checknumber" text NOT NULL,
    "paymentdate" date NOT NULL,
    "amount" real NOT NULL,
    PRIMARY KEY ("customernumber", "checknumber"),
    FOREIGN KEY ("customernumber") REFERENCES "customers" ("customernumber")
)
```

## productlines

Locator: `information_schema.columns#productlines`

```text
CREATE TABLE "productlines" (
    "productline" text NOT NULL,
    "textdescription" text,
    "htmldescription" text,
    "image" bytea,
    PRIMARY KEY ("productline")
)
```

## products

Locator: `information_schema.columns#products`

```text
CREATE TABLE "products" (
    "productcode" text NOT NULL,
    "productname" text NOT NULL,
    "productline" text NOT NULL,
    "productscale" text NOT NULL,
    "productvendor" text NOT NULL,
    "productdescription" text NOT NULL,
    "quantityinstock" bigint NOT NULL,
    "buyprice" real NOT NULL,
    "msrp" real NOT NULL,
    PRIMARY KEY ("productcode"),
    FOREIGN KEY ("productline") REFERENCES "productlines" ("productline")
)
```
