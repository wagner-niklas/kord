---
type: table
title: products
description: PostgreSQL table products with 9 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
'@id': tables/products
'@type': Table
isPartOf: ./
page: tables/products.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://car-retails/products
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/products#col-productcode
    '@type': Column
    name: productcode
    belongsToTable: tables/products
    sqlType: text
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: products.productcode
    evidence: [references/database-schema#products]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 110
      nullCount: 0
      distinctCount: 110
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: S10_1678
      maxValue: S72_3212
    claim:
    - '@id': tables/products#col-productcode-description
      '@type': Claim
      statement: unique product code
      about: tables/products#col-productcode
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#products-productcode]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/products#col-productname
    '@type': Column
    name: productname
    belongsToTable: tables/products
    sqlType: text
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: products.productname
    evidence: [references/database-schema#products]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 110
      nullCount: 0
      distinctCount: 110
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 18th century schooner
      maxValue: The USS Constitution Ship
    claim:
    - '@id': tables/products#col-productname-description
      '@type': Claim
      statement: The name of the product as displayed in the catalog.
      about: tables/products#col-productname
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#products, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/products#col-productline
    '@type': Column
    name: productline
    belongsToTable: tables/products
    sqlType: text
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: products.productline
    evidence: [references/database-schema#products]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 110
      nullCount: 0
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Classic Cars
      maxValue: Vintage Cars
      frequentValue:
      - {'@type': ValueCount, storedValue: Classic Cars, valueRowCount: 38}
      - {'@type': ValueCount, storedValue: Vintage Cars, valueRowCount: 24}
      - {'@type': ValueCount, storedValue: Motorcycles, valueRowCount: 13}
      - {'@type': ValueCount, storedValue: Planes, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: Trucks and Buses, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: Ships, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: Trains, valueRowCount: 3}
      frequentValuesComplete: true
    claim:
    - '@id': tables/products#col-productline-description
      '@type': Claim
      statement: product line name
      about: tables/products#col-productline
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#products-productline]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/products#col-productscale
    '@type': Column
    name: productscale
    belongsToTable: tables/products
    sqlType: text
    position: 4
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: products.productscale
    evidence: [references/database-schema#products]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 110
      nullCount: 0
      distinctCount: 8
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '1:10'
      maxValue: 1:72
      description: 'Stored as text in 1 form (of 110 non-NULL rows): like `1:18` (110 rows). Min and Max compare these values as text, not by size.'
      frequentValue:
      - {'@type': ValueCount, storedValue: '1:18', valueRowCount: 42}
      - {'@type': ValueCount, storedValue: '1:24', valueRowCount: 27}
      - {'@type': ValueCount, storedValue: '1:700', valueRowCount: 10}
      - {'@type': ValueCount, storedValue: '1:12', valueRowCount: 9}
      - {'@type': ValueCount, storedValue: '1:32', valueRowCount: 8}
      - {'@type': ValueCount, storedValue: '1:10', valueRowCount: 6}
      - {'@type': ValueCount, storedValue: '1:50', valueRowCount: 4}
      - {'@type': ValueCount, storedValue: '1:72', valueRowCount: 4}
      frequentValuesComplete: true
    claim:
    - '@id': tables/products#col-productscale-description
      '@type': Claim
      statement: The scale of the model product, expressed as a ratio such as 1:18.
      about: tables/products#col-productscale
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#products, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/products#col-productvendor
    '@type': Column
    name: productvendor
    belongsToTable: tables/products
    sqlType: text
    position: 5
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: products.productvendor
    evidence: [references/database-schema#products]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 110
      nullCount: 0
      distinctCount: 13
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Autoart Studio Design
      maxValue: Welly Diecast Productions
      frequentValue:
      - {'@type': ValueCount, storedValue: Classic Metal Creations, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: Carousel DieCast Legends, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: Exoto Designs, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: Gearbox Collectibles, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: Highway 66 Mini Classics, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: Motor City Art Classics, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: Autoart Studio Design, valueRowCount: 8}
      - {'@type': ValueCount, storedValue: Min Lin Diecast, valueRowCount: 8}
      - {'@type': ValueCount, storedValue: Second Gear Diecast, valueRowCount: 8}
      - {'@type': ValueCount, storedValue: Studio M Art Models, valueRowCount: 8}
      frequentValuesComplete: false
    claim:
    - '@id': tables/products#col-productvendor-description
      '@type': Claim
      statement: The name of the vendor that supplies the product.
      about: tables/products#col-productvendor
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#products, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/products#col-productdescription
    '@type': Column
    name: productdescription
    belongsToTable: tables/products
    sqlType: text
    position: 6
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: products.productdescription
    evidence: [references/database-schema#products]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 110
      nullCount: 0
      distinctCount: 95
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 10" Wingspan with retractable landing gears.Comes with pilot
      maxValue: Very detailed 1970 Plymouth Cuda model in 1:12 scale. The Cuda is generally accepted as one of the fastest original muscle cars from the 1970s. This model is a reproduction of one of the orginal 652 cars built in 1970. Red color.
    claim:
    - '@id': tables/products#col-productdescription-description
      '@type': Claim
      statement: A textual description of the product's features and details.
      about: tables/products#col-productdescription
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#products, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/products#col-quantityinstock
    '@type': Column
    name: quantityinstock
    belongsToTable: tables/products
    sqlType: bigint
    position: 7
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: products.quantityinstock
    evidence: [references/database-schema#products]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 110
      nullCount: 0
      distinctCount: 110
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 15
      maxValue: 9997
    claim:
    - '@id': tables/products#col-quantityinstock-description
      '@type': Claim
      statement: The number of units of the product currently available in stock.
      about: tables/products#col-quantityinstock
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#products, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/products#col-quantityinstock-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The number of units in stock is a count of items, so summing over products gives the total number of units across those products.'
      about: tables/products#col-quantityinstock
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#products, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/products#col-buyprice
    '@type': Column
    name: buyprice
    belongsToTable: tables/products
    sqlType: real
    position: 8
    required: true
    declaredNotNull: true
    datatype: xsd:double
    label: products.buyprice
    evidence: [references/database-schema#products]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 110
      nullCount: 0
      distinctCount: 108
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '15.91', '@type': 'xsd:decimal'}
      maxValue: {'@value': '103.42', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/products#col-buyprice-description
      '@type': Claim
      statement: buy price from vendors
      about: tables/products#col-buyprice
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#products-buyprice]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/products#col-buyprice-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Buy price is a unit price per product, so summing it over products would not represent a meaningful total.'
      about: tables/products#col-buyprice
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#products, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/products#col-msrp
    '@type': Column
    name: msrp
    belongsToTable: tables/products
    sqlType: real
    position: 9
    required: true
    declaredNotNull: true
    datatype: xsd:double
    label: products.msrp
    evidence: [references/database-schema#products]
    altLabel: Manufacturer Suggested Retail Price
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 110
      nullCount: 0
      distinctCount: 108
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '33.19', '@type': 'xsd:decimal'}
      maxValue: {'@value': '214.3', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/products#col-msrp-description
      '@type': Claim
      statement: The Manufacturer Suggested Retail Price of the product.
      about: tables/products#col-msrp
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#products-msrp]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: Manufacturer Suggested Retail Price
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/products#col-msrp-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. MSRP is a unit price per product, so summing it over products would not represent a meaningful total.'
      about: tables/products#col-msrp
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#products, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [productcode]
foreignKey: [mappings/products-productline-to-productlines]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 110
claim:
- '@id': tables/products#row-meaning
  '@type': Claim
  statement: A single row represents one product offered for sale, identified by a unique product code.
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
  statement: The products table contains a catalog of model products, each with a name, product line, scale, vendor, description, stock quantity, buy price, and manufacturer suggested retail price. Each product belongs to a product line referenced from the productlines table.
  about: tables/products
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#products, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/products#gap-6
  '@type': KnowledgeGap
  label: Meaning of productScale
  description: What does `products.productscale` represent? Are the values like '1:18' ratios, size categories, or something else?
  scope: scopes/snapshot-v1
  about: [tables/products#col-productscale]
---

# Table `products`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one product offered for sale, identified by a unique product code.
- **table description** (candidate, hypothesized, model-proposal): The products table contains a catalog of model products, each with a name, product line, scale, vendor, description, stock quantity, buy price, and manufacturer suggested retail price. Each product belongs to a product line referenced from the productlines table.

Each row is one [product](../concepts/product.md) (candidate): A product offered for sale, identified by a unique product code. Named by `productname`.

Rows: 110.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `productcode` | text | PK | 0 | 110 | S10_1678 | S72_3212 |  | unique product code (accepted, documented, verbatim) |
| `productname` | text |  | 0 | 110 | 18th century schooner | The USS Constitution Ship |  | The name of the product as displayed in the catalog. (candidate, hypothesized, model-proposal) <br> names concept [product](../concepts/product.md): name of the product as displayed in the catalog (candidate) |
| `productline` | text | FK | 0 | 7 | Classic Cars | Vintage Cars | all 7 values: `Classic Cars` (38), `Vintage Cars` (24), `Motorcycles` (13), `Planes` (12), `Trucks and Buses` (11), `Ships` (9), `Trains` (3) | product line name (accepted, documented, verbatim) <br> refers to concept [product line](../concepts/product-line.md): product line to which the product belongs (candidate) |
| `productscale` | text |  | 0 | 8 | 1:10 (as text) | 1:72 (as text) | all 8 values: `1:18` (42), `1:24` (27), `1:700` (10), `1:12` (9), `1:32` (8), `1:10` (6), `1:50` (4), `1:72` (4) | The scale of the model product, expressed as a ratio such as 1:18. (candidate, hypothesized, model-proposal) |
| `productvendor` | text |  | 0 | 13 | Autoart Studio Design | Welly Diecast Productions | 10 most frequent of 13 values, 79% of the non-NULL rows: `Classic Metal Creations` (10), `Carousel DieCast Legends` (9), `Exoto Designs` (9), `Gearbox Collectibles` (9), `Highway 66 Mini Classics` (9), `Motor City Art Classics` (9), `Autoart Studio Design` (8), `Min Lin Diecast` (8), `Second Gear Diecast` (8), `Studio M Art Models` (8) | The name of the vendor that supplies the product. (candidate, hypothesized, model-proposal) |
| `productdescription` | text |  | 0 | 95 | 10" Wingspan with retractable landing ge… | Very detailed 1970 Plymouth Cuda model i… |  | A textual description of the product's features and details. (candidate, hypothesized, model-proposal) |
| `quantityinstock` | bigint |  | 0 | 110 | 15 | 9997 |  | The number of units of the product currently available in stock. (candidate, hypothesized, model-proposal) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The number of units in stock is a count of items, so summing over products gives the total number of units across those products. (candidate, hypothesized, model-proposal, data check not-possible) |
| `buyprice` | real |  | 0 | 108 | 15.91 | 103.42 |  | buy price from vendors (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Buy price is a unit price per product, so summing it over products would not represent a meaningful total. (candidate, hypothesized, model-proposal, data check not-possible) |
| `msrp` | real |  | 0 | 108 | 33.19 | 214.3 |  | The Manufacturer Suggested Retail Price of the product. (candidate, documented, model-extraction, data check not-possible) Quote: “Manufacturer Suggested Retail Price” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. MSRP is a unit price per product, so summing it over products would not represent a meaningful total. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `productscale`: Stored as text in 1 form (of 110 non-NULL rows): like `1:18` (110 rows). Min and Max compare these values as text, not by size.

Documented alternative names: `msrp`: Manufacturer Suggested Retail Price

## Relationships

- [orderdetails.productcode → products.productcode](../mappings/orderdetails-productcode-to-products.md) (accepted, declared): *product* (inverse *order line items*), the `products` row is the product being ordered in the line item ([product](../concepts/product.md))
- [products.productline → productlines.productline](../mappings/products-productline-to-productlines.md) (accepted, declared): *product line* (inverse *products*), the `productlines` row is the product line to which the product belongs ([product line](../concepts/product-line.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`orderdetails`](../tables/orderdetails.md) to [`orders`](../tables/orders.md); `orderdetails` rows per `products` row that has any (`orderdetails.productcode`: 27.5 on average).

## Open questions

Raised by the builder model; the documentation does not answer them.

- What does `products.productscale` represent? Are the values like '1:18' ratios, size categories, or something else? Affects: products.productscale.

## Values and rules

- Rule: [expected profits](../rules/expected-profits.md)
