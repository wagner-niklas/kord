---
type: reference
title: Original SQLite schema
description: The CREATE TABLE statements of the database's original SQLite file car_retails.sqlite, from which the PostgreSQL database was made, one passage per table; it declares foreign keys that the PostgreSQL catalog leaves out.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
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
  locator: sqlite_master#customers
  text: "CREATE TABLE customers\n(\n    customerNumber         INTEGER     not null\n        primary key,\n    customerName           TEXT not null,\n    contactLastName        TEXT not null,\n    contactFirstName       TEXT not null,\n    phone                  TEXT not null,\n    addressLine1           TEXT not null,\n    addressLine2           TEXT,\n    city                   TEXT not null,\n    state                  TEXT,\n    postalCode             TEXT,\n    country                TEXT not null,\n    salesRepEmployeeNumber INTEGER,\n    creditLimit            REAL,\n    foreign key (salesRepEmployeeNumber) references employees(employeeNumber)\n)"
  textKind: verbatim-ddl
  sourceVersion: a5c434b67cd62c8e35721dfb462405b8750fee684e9d005f79bcc23bacdb1bf5
  passageSha256: def8b8c7c2364e9d6f841f373e71889085d90eabc0064c7bcfb85a562638f052
  label: 'Original SQLite schema: customers'
- '@id': references/original-schema#employees
  '@type': Passage
  locator: sqlite_master#employees
  text: "CREATE TABLE employees\n(\n    employeeNumber INTEGER      not null\n        primary key,\n    lastName       TEXT  not null,\n    firstName      TEXT  not null,\n    extension      TEXT  not null,\n    email          TEXT not null,\n    officeCode     TEXT  not null,\n    reportsTo      INTEGER,\n    jobTitle       TEXT  not null,\n    foreign key (officeCode) references offices(officeCode),\n    foreign key (reportsTo) references employees(employeeNumber)\n)"
  textKind: verbatim-ddl
  sourceVersion: a5c434b67cd62c8e35721dfb462405b8750fee684e9d005f79bcc23bacdb1bf5
  passageSha256: a445fca8592b517b4faeb4629d06fc34866e1ca27f8838057aae6169148a2695
  label: 'Original SQLite schema: employees'
- '@id': references/original-schema#offices
  '@type': Passage
  locator: sqlite_master#offices
  text: "CREATE TABLE offices\n(\n    officeCode   TEXT not null\n        primary key,\n    city         TEXT not null,\n    phone        TEXT not null,\n    addressLine1 TEXT not null,\n    addressLine2 TEXT,\n    state        TEXT,\n    country      TEXT not null,\n    postalCode  TEXT not null,\n    territory    TEXT not null\n)"
  textKind: verbatim-ddl
  sourceVersion: a5c434b67cd62c8e35721dfb462405b8750fee684e9d005f79bcc23bacdb1bf5
  passageSha256: a1984d6e42b66232f04d0a6c010b52599045abf5c23dd81fa8b95664a3c03587
  label: 'Original SQLite schema: offices'
- '@id': references/original-schema#orderdetails
  '@type': Passage
  locator: sqlite_master#orderdetails
  text: "CREATE TABLE \"orderdetails\"\n(\n    orderNumber     INTEGER not null\n        references orders,\n    productCode     TEXT    not null\n        references products,\n    quantityOrdered INTEGER not null,\n    priceEach       REAL    not null,\n    orderLineNumber INTEGER not null,\n    primary key (orderNumber, productCode)\n)"
  textKind: verbatim-ddl
  sourceVersion: a5c434b67cd62c8e35721dfb462405b8750fee684e9d005f79bcc23bacdb1bf5
  passageSha256: 23023fecf1a23e735b859f7b8104101c13e7111a1898635272b0925f4a7827ba
  label: 'Original SQLite schema: orderdetails'
- '@id': references/original-schema#orders
  '@type': Passage
  locator: sqlite_master#orders
  text: "CREATE TABLE orders\n(\n    orderNumber    INTEGER     not null\n        primary key,\n    orderDate      DATE        not null,\n    requiredDate   DATE        not null,\n    shippedDate    DATE,\n    status         TEXT not null,\n    comments       TEXT,\n    customerNumber INTEGER     not null,\n    foreign key (customerNumber) references customers(customerNumber)\n)"
  textKind: verbatim-ddl
  sourceVersion: a5c434b67cd62c8e35721dfb462405b8750fee684e9d005f79bcc23bacdb1bf5
  passageSha256: 1c6a1a8be88a5248e40430644fc6f082e6cf4ff28831d88a5d54b2f252ab499c
  label: 'Original SQLite schema: orders'
- '@id': references/original-schema#payments
  '@type': Passage
  locator: sqlite_master#payments
  text: "CREATE TABLE payments\n(\n    customerNumber INTEGER     not null,\n    checkNumber    TEXT not null,\n    paymentDate    DATE        not null,\n    amount         REAL        not null,\n    primary key (customerNumber, checkNumber),\n    foreign key (customerNumber) references customers(customerNumber)\n)"
  textKind: verbatim-ddl
  sourceVersion: a5c434b67cd62c8e35721dfb462405b8750fee684e9d005f79bcc23bacdb1bf5
  passageSha256: 07906ed8916c0fe4891211b479c4e07637f8e8dab80194cb21646fb965bc6def
  label: 'Original SQLite schema: payments'
- '@id': references/original-schema#productlines
  '@type': Passage
  locator: sqlite_master#productlines
  text: "CREATE TABLE productlines\n(\n    productLine     TEXT not null\n        primary key,\n    textDescription TEXT,\n    htmlDescription TEXT,\n    image           BLOB\n)"
  textKind: verbatim-ddl
  sourceVersion: a5c434b67cd62c8e35721dfb462405b8750fee684e9d005f79bcc23bacdb1bf5
  passageSha256: 761519457f3c65ba10755aae6b158cc25b4538ffaaef8523f8eb6092c1e30716
  label: 'Original SQLite schema: productlines'
- '@id': references/original-schema#products
  '@type': Passage
  locator: sqlite_master#products
  text: "CREATE TABLE products\n(\n    productCode        TEXT not null\n        primary key,\n    productName        TEXT not null,\n    productLine        TEXT not null,\n    productScale      TEXT not null,\n    productVendor      TEXT not null,\n    productDescription TEXT        not null,\n    quantityInStock    INTEGER     not null,\n    buyPrice           REAL        not null,\n    MSRP               REAL        not null,\n    foreign key (productLine) references productlines(productLine)\n)"
  textKind: verbatim-ddl
  sourceVersion: a5c434b67cd62c8e35721dfb462405b8750fee684e9d005f79bcc23bacdb1bf5
  passageSha256: b1d907493496751ff42d5ac598e2ff0318788e51c1c6496503c9bb1624636db0
  label: 'Original SQLite schema: products'
---

# Original SQLite schema

## customers

Locator: `sqlite_master#customers`

```text
CREATE TABLE customers
(
    customerNumber         INTEGER     not null
        primary key,
    customerName           TEXT not null,
    contactLastName        TEXT not null,
    contactFirstName       TEXT not null,
    phone                  TEXT not null,
    addressLine1           TEXT not null,
    addressLine2           TEXT,
    city                   TEXT not null,
    state                  TEXT,
    postalCode             TEXT,
    country                TEXT not null,
    salesRepEmployeeNumber INTEGER,
    creditLimit            REAL,
    foreign key (salesRepEmployeeNumber) references employees(employeeNumber)
)
```

## employees

Locator: `sqlite_master#employees`

```text
CREATE TABLE employees
(
    employeeNumber INTEGER      not null
        primary key,
    lastName       TEXT  not null,
    firstName      TEXT  not null,
    extension      TEXT  not null,
    email          TEXT not null,
    officeCode     TEXT  not null,
    reportsTo      INTEGER,
    jobTitle       TEXT  not null,
    foreign key (officeCode) references offices(officeCode),
    foreign key (reportsTo) references employees(employeeNumber)
)
```

## offices

Locator: `sqlite_master#offices`

```text
CREATE TABLE offices
(
    officeCode   TEXT not null
        primary key,
    city         TEXT not null,
    phone        TEXT not null,
    addressLine1 TEXT not null,
    addressLine2 TEXT,
    state        TEXT,
    country      TEXT not null,
    postalCode  TEXT not null,
    territory    TEXT not null
)
```

## orderdetails

Locator: `sqlite_master#orderdetails`

```text
CREATE TABLE "orderdetails"
(
    orderNumber     INTEGER not null
        references orders,
    productCode     TEXT    not null
        references products,
    quantityOrdered INTEGER not null,
    priceEach       REAL    not null,
    orderLineNumber INTEGER not null,
    primary key (orderNumber, productCode)
)
```

## orders

Locator: `sqlite_master#orders`

```text
CREATE TABLE orders
(
    orderNumber    INTEGER     not null
        primary key,
    orderDate      DATE        not null,
    requiredDate   DATE        not null,
    shippedDate    DATE,
    status         TEXT not null,
    comments       TEXT,
    customerNumber INTEGER     not null,
    foreign key (customerNumber) references customers(customerNumber)
)
```

## payments

Locator: `sqlite_master#payments`

```text
CREATE TABLE payments
(
    customerNumber INTEGER     not null,
    checkNumber    TEXT not null,
    paymentDate    DATE        not null,
    amount         REAL        not null,
    primary key (customerNumber, checkNumber),
    foreign key (customerNumber) references customers(customerNumber)
)
```

## productlines

Locator: `sqlite_master#productlines`

```text
CREATE TABLE productlines
(
    productLine     TEXT not null
        primary key,
    textDescription TEXT,
    htmlDescription TEXT,
    image           BLOB
)
```

## products

Locator: `sqlite_master#products`

```text
CREATE TABLE products
(
    productCode        TEXT not null
        primary key,
    productName        TEXT not null,
    productLine        TEXT not null,
    productScale      TEXT not null,
    productVendor      TEXT not null,
    productDescription TEXT        not null,
    quantityInStock    INTEGER     not null,
    buyPrice           REAL        not null,
    MSRP               REAL        not null,
    foreign key (productLine) references productlines(productLine)
)
```
