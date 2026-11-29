---
type: table
title: orderdetails
description: PostgreSQL table orderdetails with 5 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/car-retails/
'@id': tables/orderdetails
'@type': Table
isPartOf: ./
page: tables/orderdetails.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://car-retails/orderdetails
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/orderdetails#col-ordernumber
    '@type': Column
    name: ordernumber
    belongsToTable: tables/orderdetails
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: orderdetails.ordernumber
    evidence: [references/database-schema#orderdetails]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2996
      nullCount: 0
      distinctCount: 326
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 10100
      maxValue: 10425
    claim:
    - '@id': tables/orderdetails#col-ordernumber-description
      '@type': Claim
      statement: The identifier of the order to which this line item belongs, referencing the orders table.
      about: tables/orderdetails#col-ordernumber
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#orderdetails, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/orderdetails#col-productcode
    '@type': Column
    name: productcode
    belongsToTable: tables/orderdetails
    sqlType: text
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: orderdetails.productcode
    evidence: [references/database-schema#orderdetails]
    primaryKeyPosition: 2
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2996
      nullCount: 0
      distinctCount: 109
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: S10_1678
      maxValue: S72_3212
    claim:
    - '@id': tables/orderdetails#col-productcode-description
      '@type': Claim
      statement: The identifier of the product being ordered, referencing the products table.
      about: tables/orderdetails#col-productcode
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#orderdetails, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/orderdetails#col-quantityordered
    '@type': Column
    name: quantityordered
    belongsToTable: tables/orderdetails
    sqlType: bigint
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: orderdetails.quantityordered
    evidence: [references/database-schema#orderdetails]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2996
      nullCount: 0
      distinctCount: 61
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 6
      maxValue: 97
    claim:
    - '@id': tables/orderdetails#col-quantityordered-description
      '@type': Claim
      statement: The number of units of the product ordered for this line item.
      about: tables/orderdetails#col-quantityordered
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#orderdetails, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/orderdetails#col-quantityordered-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The number of units ordered for a line item, so summing over line items gives the total units ordered.'
      about: tables/orderdetails#col-quantityordered
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#orderdetails, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/orderdetails#col-priceeach
    '@type': Column
    name: priceeach
    belongsToTable: tables/orderdetails
    sqlType: real
    position: 4
    required: true
    declaredNotNull: true
    datatype: xsd:double
    label: orderdetails.priceeach
    evidence: [references/database-schema#orderdetails]
    altLabel: price for each
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2996
      nullCount: 0
      distinctCount: 1573
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '26.55', '@type': 'xsd:decimal'}
      maxValue: {'@value': '214.3', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/orderdetails#col-priceeach-description
      '@type': Claim
      statement: The price charged for each unit of the product in this line item.
      about: tables/orderdetails#col-priceeach
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#orderdetails-priceeach]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: price for each
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/orderdetails#col-priceeach-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The unit price per item, so summing it over line items would not give a meaningful total price.'
      about: tables/orderdetails#col-priceeach
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#orderdetails, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/orderdetails#col-orderlinenumber
    '@type': Column
    name: orderlinenumber
    belongsToTable: tables/orderdetails
    sqlType: bigint
    position: 5
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: orderdetails.orderlinenumber
    evidence: [references/database-schema#orderdetails]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 2996
      nullCount: 0
      distinctCount: 18
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 18
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 326}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 309}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 287}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 273}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 256}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 238}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 212}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 201}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 177}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 149}
      frequentValuesComplete: false
    claim:
    - '@id': tables/orderdetails#col-orderlinenumber-description
      '@type': Claim
      statement: The sequential line number of this item within the order, starting at 1.
      about: tables/orderdetails#col-orderlinenumber
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#orderdetails, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [ordernumber, productcode]
foreignKey: [mappings/orderdetails-ordernumber-to-orders, mappings/orderdetails-productcode-to-products]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 2996
claim:
- '@id': tables/orderdetails#row-meaning
  '@type': Claim
  statement: A single row represents one product line item within a customer order, specifying the product, quantity ordered, unit price, and line number.
  about: tables/orderdetails
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#orderdetails, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/orderdetails#table-description
  '@type': Claim
  statement: This table stores the detailed line items for each order, linking orders to products. Each row records the quantity and price for a specific product in a specific order, and the primary key is the combination of order number and product code.
  about: tables/orderdetails
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#orderdetails, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/orderdetails#conceptual-role
  '@type': Claim
  statement: An entity in its own right that links `orders`, `products`. A row specifies the quantity and unit price of a product within an order, so it is a line item of its own, not merely a statement that an order and a product are related.
  about: tables/orderdetails
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#orderdetails, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/orderdetails#gap-5
  '@type': KnowledgeGap
  label: Meaning of orderLineNumber
  description: What does `orderdetails.orderlinenumber` represent? Is it a sequence number within an order, a line item identifier, or something else?
  scope: scopes/snapshot-v1
  about: [tables/orderdetails#col-orderlinenumber]
---

# Table `orderdetails`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one product line item within a customer order, specifying the product, quantity ordered, unit price, and line number.
- **table description** (candidate, hypothesized, model-proposal): This table stores the detailed line items for each order, linking orders to products. Each row records the quantity and price for a specific product in a specific order, and the primary key is the combination of order number and product code.
- **conceptual role** (candidate, hypothesized, model-proposal): An entity in its own right that links `orders`, `products`. A row specifies the quantity and unit price of a product within an order, so it is a line item of its own, not merely a statement that an order and a product are related.

Each row is one [order line item](../concepts/order-line-item.md) (candidate): An order line item is a product with a quantity and unit price that is part of a customer order.

Rows: 2996.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `ordernumber` | bigint | PK, FK | 0 | 326 | 10100 | 10425 |  | The identifier of the order to which this line item belongs, referencing the orders table. (candidate, hypothesized, model-proposal) <br> refers to concept [order](../concepts/order.md): order to which the line item belongs (candidate) |
| `productcode` | text | PK, FK | 0 | 109 | S10_1678 | S72_3212 |  | The identifier of the product being ordered, referencing the products table. (candidate, hypothesized, model-proposal) <br> refers to concept [product](../concepts/product.md): product being ordered in the line item (candidate); a product is named by `products.productname` |
| `quantityordered` | bigint |  | 0 | 61 | 6 | 97 |  | The number of units of the product ordered for this line item. (candidate, hypothesized, model-proposal) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The number of units ordered for a line item, so summing over line items gives the total units ordered. (candidate, hypothesized, model-proposal, data check not-possible) |
| `priceeach` | real |  | 0 | 1573 | 26.55 | 214.3 |  | The price charged for each unit of the product in this line item. (candidate, documented, model-extraction, data check not-possible) Quote: “price for each” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The unit price per item, so summing it over line items would not give a meaningful total price. (candidate, hypothesized, model-proposal, data check not-possible) |
| `orderlinenumber` | bigint |  | 0 | 18 | 1 | 18 | 10 most frequent of 18 values, 81% of the non-NULL rows: `1` (326), `2` (309), `3` (287), `4` (273), `5` (256), `6` (238), `7` (212), `8` (201), `9` (177), `10` (149) | The sequential line number of this item within the order, starting at 1. (candidate, hypothesized, model-proposal) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `priceeach`: price for each

## Relationships

- [orderdetails.ordernumber → orders.ordernumber](../mappings/orderdetails-ordernumber-to-orders.md) (accepted, declared): *order* (inverse *order line items*), the `orders` row is the order to which the line item belongs ([order](../concepts/order.md))
- [orderdetails.productcode → products.productcode](../mappings/orderdetails-productcode-to-products.md) (accepted, declared): *product* (inverse *order line items*), the `products` row is the product being ordered in the line item ([product](../concepts/product.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- What does `orderdetails.orderlinenumber` represent? Is it a sequence number within an order, a line item identifier, or something else? Affects: orderdetails.orderlinenumber.

## Values and rules

- Rule: [total price](../rules/total-price.md)
