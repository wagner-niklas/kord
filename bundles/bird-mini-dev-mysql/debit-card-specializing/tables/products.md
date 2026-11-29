---
type: table
title: products
description: MySQL table products with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/debit-card-specializing/
'@id': tables/products
'@type': Table
isPartOf: ./
page: tables/products.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: mysql://debit-card-specializing/products
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/products#col-productid
    '@type': Column
    name: ProductID
    belongsToTable: tables/products
    sqlType: int
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: products.ProductID
    evidence: [references/database-schema#products]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 591
      nullCount: 0
      distinctCount: 591
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 1
      maxValue: 630
    claim:
    - '@id': tables/products#col-productid-description
      '@type': Claim
      statement: A unique integer identifier for each product, serving as the primary key.
      about: tables/products#col-productid
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#products, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/products#col-description
    '@type': Column
    name: Description
    belongsToTable: tables/products
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: products.Description
    evidence: [references/database-schema#products]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 591
      nullCount: 0
      distinctCount: 529
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '**Acquirer Event Fee**'
      maxValue: Úctovné sl.
      foldedDistinctCount: 525
      collationDistinctCount: 524
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/products#col-description-description
      '@type': Claim
      statement: A text field providing a description or name of the product.
      about: tables/products#col-description
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#products, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [ProductID]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 591
claim:
- '@id': tables/products#row-meaning
  '@type': Claim
  statement: A row represents a single product identified by a unique ProductID and described by a text Description.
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
  statement: The products table appears to be a catalog of product identifiers and their textual descriptions. It contains one row per product, with a primary key ProductID and a non-null Description field. The descriptions are in various languages and appear to name product categories or items.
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

- **row meaning** (candidate, hypothesized, model-proposal): A row represents a single product identified by a unique ProductID and described by a text Description.
- **table description** (candidate, hypothesized, model-proposal): The products table appears to be a catalog of product identifiers and their textual descriptions. It contains one row per product, with a primary key ProductID and a non-null Description field. The descriptions are in various languages and appear to name product categories or items.

Each row is one [product](../concepts/product.md) (candidate): A product is identified by a unique ProductID and has a text description.

Rows: 591.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `ProductID` | int | PK | 0 | 591 | 1 | 630 |  | A unique integer identifier for each product, serving as the primary key. (candidate, hypothesized, model-proposal) |
| `Description` | text |  | 0 | 529 | **Acquirer Event Fee** | Úctovné sl. |  | A text field providing a description or name of the product. (candidate, hypothesized, model-proposal) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

Values that differ only in case or surrounding spaces: `Description` has 529 distinct values, 525 when case and surrounding spaces are ignored; MySQL compares `Description` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 529 stored values as 524 (case and accents ignored). Where the collation merges spellings, a filter or GROUP BY treats them as one value; everywhere else SQL compares the stored strings. That they mean the same is not documented.

## Relationships

- [transactions_1k.ProductID → products.ProductID](../mappings/transactions-1k-productid-to-products.md) (candidate, data-proposal): *product* (inverse *transactions*), the `products` row is the product purchased in the transaction ([product](../concepts/product.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`transactions_1k`](../tables/transactions-1k.md) to [`customers`](../tables/customers.md), [`gasstations`](../tables/gasstations.md); `transactions_1k` rows per `products` row that has any (`transactions_1k.ProductID`: 35.7 on average).
