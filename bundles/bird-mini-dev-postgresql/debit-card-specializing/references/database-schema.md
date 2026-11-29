---
type: reference
title: Declared PostgreSQL schema
description: The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/debit-card-specializing/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#customers
  '@type': Passage
  locator: information_schema.columns#customers
  text: "CREATE TABLE \"customers\" (\n    \"customerid\" bigint NOT NULL,\n    \"segment\" text,\n    \"currency\" text,\n    PRIMARY KEY (\"customerid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 4c40eea2dd35f975e012cf84fd01dfe293bfe0d2ad14d535cb94a1d60a51ee2e
  passageSha256: de78414f746401389918c9c3e7387fa70b34e2a0552f72e77638be76b47c5775
  label: 'Declared PostgreSQL schema: customers'
- '@id': references/database-schema#gasstations
  '@type': Passage
  locator: information_schema.columns#gasstations
  text: "CREATE TABLE \"gasstations\" (\n    \"gasstationid\" bigint NOT NULL,\n    \"chainid\" bigint,\n    \"country\" text,\n    \"segment\" text,\n    PRIMARY KEY (\"gasstationid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 4c40eea2dd35f975e012cf84fd01dfe293bfe0d2ad14d535cb94a1d60a51ee2e
  passageSha256: 41671406ef4fb1de4377e25c499d4e260445fc28f9512e08411d4d572c9c0e5b
  label: 'Declared PostgreSQL schema: gasstations'
- '@id': references/database-schema#products
  '@type': Passage
  locator: information_schema.columns#products
  text: "CREATE TABLE \"products\" (\n    \"productid\" bigint NOT NULL,\n    \"description\" text,\n    PRIMARY KEY (\"productid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 4c40eea2dd35f975e012cf84fd01dfe293bfe0d2ad14d535cb94a1d60a51ee2e
  passageSha256: b245f13b6e114af51c71da620dc64dd64f215ec61c89cf381d24da6c0f763bf4
  label: 'Declared PostgreSQL schema: products'
- '@id': references/database-schema#transactions-1k
  '@type': Passage
  locator: information_schema.columns#transactions_1k
  text: "CREATE TABLE \"transactions_1k\" (\n    \"transactionid\" bigint NOT NULL DEFAULT nextval('transactions_1k_transactionid_seq'::regclass),\n    \"date\" date,\n    \"time\" text,\n    \"customerid\" bigint,\n    \"cardid\" bigint,\n    \"gasstationid\" bigint,\n    \"productid\" bigint,\n    \"amount\" bigint,\n    \"price\" real,\n    PRIMARY KEY (\"transactionid\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 4c40eea2dd35f975e012cf84fd01dfe293bfe0d2ad14d535cb94a1d60a51ee2e
  passageSha256: c395713319e5a20341d4ac6df4b86bc08adc0e0d792ace6dca3687f64d811521
  label: 'Declared PostgreSQL schema: transactions-1k'
- '@id': references/database-schema#yearmonth
  '@type': Passage
  locator: information_schema.columns#yearmonth
  text: "CREATE TABLE \"yearmonth\" (\n    \"customerid\" bigint,\n    \"date\" text,\n    \"consumption\" real\n)"
  textKind: verbatim-ddl
  sourceVersion: 4c40eea2dd35f975e012cf84fd01dfe293bfe0d2ad14d535cb94a1d60a51ee2e
  passageSha256: ee69cd1551617038d7247a44c7a08d94e5c6a3e3c06f7673f5d491480aa48cd6
  label: 'Declared PostgreSQL schema: yearmonth'
---

# Declared PostgreSQL schema

## customers

Locator: `information_schema.columns#customers`

```text
CREATE TABLE "customers" (
    "customerid" bigint NOT NULL,
    "segment" text,
    "currency" text,
    PRIMARY KEY ("customerid")
)
```

## gasstations

Locator: `information_schema.columns#gasstations`

```text
CREATE TABLE "gasstations" (
    "gasstationid" bigint NOT NULL,
    "chainid" bigint,
    "country" text,
    "segment" text,
    PRIMARY KEY ("gasstationid")
)
```

## products

Locator: `information_schema.columns#products`

```text
CREATE TABLE "products" (
    "productid" bigint NOT NULL,
    "description" text,
    PRIMARY KEY ("productid")
)
```

## transactions-1k

Locator: `information_schema.columns#transactions_1k`

```text
CREATE TABLE "transactions_1k" (
    "transactionid" bigint NOT NULL DEFAULT nextval('transactions_1k_transactionid_seq'::regclass),
    "date" date,
    "time" text,
    "customerid" bigint,
    "cardid" bigint,
    "gasstationid" bigint,
    "productid" bigint,
    "amount" bigint,
    "price" real,
    PRIMARY KEY ("transactionid")
)
```

## yearmonth

Locator: `information_schema.columns#yearmonth`

```text
CREATE TABLE "yearmonth" (
    "customerid" bigint,
    "date" text,
    "consumption" real
)
```
