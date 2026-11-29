---
type: reference
title: Declared PostgreSQL schema
description: The CREATE TABLE statements of the database, read from its PostgreSQL catalog, one passage per table.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/superstore/
'@id': references/database-schema
'@type': Reference
isPartOf: ./
page: references/database-schema.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: declared-schema
lifecycle: accepted
passage:
- '@id': references/database-schema#central-superstore
  '@type': Passage
  locator: information_schema.columns#central_superstore
  text: "CREATE TABLE \"central_superstore\" (\n    \"Row ID\" bigint NOT NULL,\n    \"Order ID\" text,\n    \"Order Date\" date,\n    \"Ship Date\" date,\n    \"Ship Mode\" text,\n    \"Customer ID\" text,\n    \"region\" text,\n    \"Product ID\" text,\n    \"sales\" real,\n    \"quantity\" bigint,\n    \"discount\" real,\n    \"profit\" real,\n    PRIMARY KEY (\"Row ID\"),\n    FOREIGN KEY (\"Product ID\", \"region\") REFERENCES \"product\" (\"Product ID\", \"region\"),\n    FOREIGN KEY (\"Customer ID\", \"region\") REFERENCES \"people\" (\"Customer ID\", \"region\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 654f9054fb0ae9ef393de2d6543baae6fe3e02026920546d0c711eecc3522042
  passageSha256: 75b0a90e1a0766e1c5448ef9ed3b26768c467fb685de324f629b019a343eaaea
  label: 'Declared PostgreSQL schema: central-superstore'
- '@id': references/database-schema#east-superstore
  '@type': Passage
  locator: information_schema.columns#east_superstore
  text: "CREATE TABLE \"east_superstore\" (\n    \"Row ID\" bigint NOT NULL,\n    \"Order ID\" text,\n    \"Order Date\" date,\n    \"Ship Date\" date,\n    \"Ship Mode\" text,\n    \"Customer ID\" text,\n    \"region\" text,\n    \"Product ID\" text,\n    \"sales\" real,\n    \"quantity\" bigint,\n    \"discount\" real,\n    \"profit\" real,\n    PRIMARY KEY (\"Row ID\"),\n    FOREIGN KEY (\"Product ID\", \"region\") REFERENCES \"product\" (\"Product ID\", \"region\"),\n    FOREIGN KEY (\"Customer ID\", \"region\") REFERENCES \"people\" (\"Customer ID\", \"region\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 654f9054fb0ae9ef393de2d6543baae6fe3e02026920546d0c711eecc3522042
  passageSha256: 787c3f85e499a2cf86bb9c9a821c5ed8b3e7706ef08c856f378fbea0f0b490ff
  label: 'Declared PostgreSQL schema: east-superstore'
- '@id': references/database-schema#people
  '@type': Passage
  locator: information_schema.columns#people
  text: "CREATE TABLE \"people\" (\n    \"Customer ID\" text NOT NULL,\n    \"Customer Name\" text,\n    \"segment\" text,\n    \"country\" text,\n    \"city\" text,\n    \"state\" text,\n    \"Postal Code\" bigint,\n    \"region\" text NOT NULL,\n    PRIMARY KEY (\"Customer ID\", \"region\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 654f9054fb0ae9ef393de2d6543baae6fe3e02026920546d0c711eecc3522042
  passageSha256: 20ca2fc96bf504ec093d3ffe4e64d0c6ac2aae9c57721e57596b5fc40e0d96e8
  label: 'Declared PostgreSQL schema: people'
- '@id': references/database-schema#product
  '@type': Passage
  locator: information_schema.columns#product
  text: "CREATE TABLE \"product\" (\n    \"Product ID\" text NOT NULL,\n    \"Product Name\" text,\n    \"category\" text,\n    \"Sub-Category\" text,\n    \"region\" text NOT NULL,\n    PRIMARY KEY (\"Product ID\", \"region\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 654f9054fb0ae9ef393de2d6543baae6fe3e02026920546d0c711eecc3522042
  passageSha256: dcf28949d9f48c6f599992707e5995b956f6575b52e24811e872b0a6da1535dd
  label: 'Declared PostgreSQL schema: product'
- '@id': references/database-schema#south-superstore
  '@type': Passage
  locator: information_schema.columns#south_superstore
  text: "CREATE TABLE \"south_superstore\" (\n    \"Row ID\" bigint NOT NULL,\n    \"Order ID\" text,\n    \"Order Date\" date,\n    \"Ship Date\" date,\n    \"Ship Mode\" text,\n    \"Customer ID\" text,\n    \"region\" text,\n    \"Product ID\" text,\n    \"sales\" real,\n    \"quantity\" bigint,\n    \"discount\" real,\n    \"profit\" real,\n    PRIMARY KEY (\"Row ID\"),\n    FOREIGN KEY (\"Product ID\", \"region\") REFERENCES \"product\" (\"Product ID\", \"region\"),\n    FOREIGN KEY (\"Customer ID\", \"region\") REFERENCES \"people\" (\"Customer ID\", \"region\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 654f9054fb0ae9ef393de2d6543baae6fe3e02026920546d0c711eecc3522042
  passageSha256: ff62cd49195c79a1519b0de7f221ae0545ab20c0add045134cbe4560f189cba2
  label: 'Declared PostgreSQL schema: south-superstore'
- '@id': references/database-schema#west-superstore
  '@type': Passage
  locator: information_schema.columns#west_superstore
  text: "CREATE TABLE \"west_superstore\" (\n    \"Row ID\" bigint NOT NULL,\n    \"Order ID\" text,\n    \"Order Date\" date,\n    \"Ship Date\" date,\n    \"Ship Mode\" text,\n    \"Customer ID\" text,\n    \"region\" text,\n    \"Product ID\" text,\n    \"sales\" real,\n    \"quantity\" bigint,\n    \"discount\" real,\n    \"profit\" real,\n    PRIMARY KEY (\"Row ID\"),\n    FOREIGN KEY (\"Product ID\", \"region\") REFERENCES \"product\" (\"Product ID\", \"region\"),\n    FOREIGN KEY (\"Customer ID\", \"region\") REFERENCES \"people\" (\"Customer ID\", \"region\")\n)"
  textKind: verbatim-ddl
  sourceVersion: 654f9054fb0ae9ef393de2d6543baae6fe3e02026920546d0c711eecc3522042
  passageSha256: b45a2fbf252833d86d31ac54d2706faf5a8f7cf6e8b0e06dd1bc61caba3c5487
  label: 'Declared PostgreSQL schema: west-superstore'
---

# Declared PostgreSQL schema

## central-superstore

Locator: `information_schema.columns#central_superstore`

```text
CREATE TABLE "central_superstore" (
    "Row ID" bigint NOT NULL,
    "Order ID" text,
    "Order Date" date,
    "Ship Date" date,
    "Ship Mode" text,
    "Customer ID" text,
    "region" text,
    "Product ID" text,
    "sales" real,
    "quantity" bigint,
    "discount" real,
    "profit" real,
    PRIMARY KEY ("Row ID"),
    FOREIGN KEY ("Product ID", "region") REFERENCES "product" ("Product ID", "region"),
    FOREIGN KEY ("Customer ID", "region") REFERENCES "people" ("Customer ID", "region")
)
```

## east-superstore

Locator: `information_schema.columns#east_superstore`

```text
CREATE TABLE "east_superstore" (
    "Row ID" bigint NOT NULL,
    "Order ID" text,
    "Order Date" date,
    "Ship Date" date,
    "Ship Mode" text,
    "Customer ID" text,
    "region" text,
    "Product ID" text,
    "sales" real,
    "quantity" bigint,
    "discount" real,
    "profit" real,
    PRIMARY KEY ("Row ID"),
    FOREIGN KEY ("Product ID", "region") REFERENCES "product" ("Product ID", "region"),
    FOREIGN KEY ("Customer ID", "region") REFERENCES "people" ("Customer ID", "region")
)
```

## people

Locator: `information_schema.columns#people`

```text
CREATE TABLE "people" (
    "Customer ID" text NOT NULL,
    "Customer Name" text,
    "segment" text,
    "country" text,
    "city" text,
    "state" text,
    "Postal Code" bigint,
    "region" text NOT NULL,
    PRIMARY KEY ("Customer ID", "region")
)
```

## product

Locator: `information_schema.columns#product`

```text
CREATE TABLE "product" (
    "Product ID" text NOT NULL,
    "Product Name" text,
    "category" text,
    "Sub-Category" text,
    "region" text NOT NULL,
    PRIMARY KEY ("Product ID", "region")
)
```

## south-superstore

Locator: `information_schema.columns#south_superstore`

```text
CREATE TABLE "south_superstore" (
    "Row ID" bigint NOT NULL,
    "Order ID" text,
    "Order Date" date,
    "Ship Date" date,
    "Ship Mode" text,
    "Customer ID" text,
    "region" text,
    "Product ID" text,
    "sales" real,
    "quantity" bigint,
    "discount" real,
    "profit" real,
    PRIMARY KEY ("Row ID"),
    FOREIGN KEY ("Product ID", "region") REFERENCES "product" ("Product ID", "region"),
    FOREIGN KEY ("Customer ID", "region") REFERENCES "people" ("Customer ID", "region")
)
```

## west-superstore

Locator: `information_schema.columns#west_superstore`

```text
CREATE TABLE "west_superstore" (
    "Row ID" bigint NOT NULL,
    "Order ID" text,
    "Order Date" date,
    "Ship Date" date,
    "Ship Mode" text,
    "Customer ID" text,
    "region" text,
    "Product ID" text,
    "sales" real,
    "quantity" bigint,
    "discount" real,
    "profit" real,
    PRIMARY KEY ("Row ID"),
    FOREIGN KEY ("Product ID", "region") REFERENCES "product" ("Product ID", "region"),
    FOREIGN KEY ("Customer ID", "region") REFERENCES "people" ("Customer ID", "region")
)
```
