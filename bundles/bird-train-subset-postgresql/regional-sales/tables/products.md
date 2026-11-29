---
type: table
title: products
description: PostgreSQL table products with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/regional-sales/
'@id': tables/products
'@type': Table
isPartOf: ./
page: tables/products.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://regional-sales/products
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/products#col-productid
    '@type': Column
    name: productid
    belongsToTable: tables/products
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: products.productid
    evidence: [references/database-schema#products]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 47
      nullCount: 0
      distinctCount: 47
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 47
    claim:
    - '@id': tables/products#col-productid-description
      '@type': Claim
      statement: unique id number representing each product
      about: tables/products#col-productid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#products-productid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/products#col-product-name
    '@type': Column
    name: Product Name
    belongsToTable: tables/products
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: products.Product Name
    evidence: [references/database-schema#products]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 47
      nullCount: 0
      distinctCount: 47
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Accessories
      maxValue: Wreaths
    claim:
    - '@id': tables/products#col-product-name-description
      '@type': Claim
      statement: name of the product
      about: tables/products#col-product-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#products-product-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [productid]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 47
claim:
- '@id': tables/products#row-meaning
  '@type': Claim
  statement: A single row represents one product with a unique identifier and a name.
  about: tables/products
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#products, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/products#table-description
  '@type': Claim
  statement: The Products table contains a list of products, each identified by a unique product ID and described by a product name. It appears to be a reference table for product categories or items used elsewhere in the database.
  about: tables/products
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#products, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `products`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one product with a unique identifier and a name.
- **table description** (candidate, hypothesized, model-proposal): The Products table contains a list of products, each identified by a unique product ID and described by a product name. It appears to be a reference table for product categories or items used elsewhere in the database.

Each row is one [product](../concepts/product.md) (candidate): A product is identified by a unique product ID and has a name. Named by `Product Name`.

Rows: 47.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `productid` | bigint | PK | 0 | 47 | 1 | 47 |  | unique id number representing each product (accepted, documented, verbatim) |
| `Product Name` | text |  | 0 | 47 | Accessories | Wreaths |  | name of the product (accepted, documented, verbatim) <br> names concept [product](../concepts/product.md): name of the product (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [sales orders._productid → products.productid](../mappings/sales-orders-productid-to-products.md) (accepted, declared): *product* (inverse *orders*), the `products` row is the product ordered in the sales order ([product](../concepts/product.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`sales orders`](../tables/sales-orders.md) to [`customers`](../tables/customers.md), [`sales team`](../tables/sales-team.md), [`store locations`](../tables/store-locations.md); `sales orders` rows per `products` row that has any (`sales orders._productid`: 170.0 on average).
