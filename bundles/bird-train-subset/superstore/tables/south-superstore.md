---
type: table
title: south_superstore
description: SQLite table south_superstore with 12 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset/superstore/
'@id': tables/south-superstore
'@type': Table
isPartOf: ./
page: tables/south-superstore.md
generated: {'@id': activities/build-bird-train-subset-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://superstore/south_superstore
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/south-superstore#col-row-id
    '@type': Column
    name: Row ID
    belongsToTable: tables/south-superstore
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: false
    datatype: xsd:integer
    label: south_superstore.Row ID
    evidence: [references/database-schema#south-superstore]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3240
      nullCount: 0
      distinctCount: 3240
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 10343
      maxValue: 13582
    claim:
    - '@id': tables/south-superstore#col-row-id-description
      '@type': Claim
      statement: the unique id for rows
      about: tables/south-superstore#col-row-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#south-superstore-row-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/south-superstore#col-order-id
    '@type': Column
    name: Order ID
    belongsToTable: tables/south-superstore
    sqlType: TEXT
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: south_superstore.Order ID
    evidence: [references/database-schema#south-superstore]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3240
      nullCount: 0
      distinctCount: 1644
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: CA-2011-100293
      maxValue: US-2018-168690
      frequentValue:
      - {'@type': ValueCount, storedValue: US-2013-108504, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: US-2017-108504, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: CA-2012-158421, valueRowCount: 9}
      frequentValuesComplete: false
    claim:
    - '@id': tables/south-superstore#col-order-id-description
      '@type': Claim
      statement: the unique identifier for the order
      about: tables/south-superstore#col-order-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#south-superstore-order-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/south-superstore#col-order-date
    '@type': Column
    name: Order Date
    belongsToTable: tables/south-superstore
    sqlType: DATE
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:date
    label: south_superstore.Order Date
    evidence: [references/database-schema#south-superstore]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3240
      nullCount: 0
      distinctCount: 1078
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '2013-01-06'
      maxValue: '2018-12-29'
      description: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/south-superstore#col-order-date-description
      '@type': Claim
      statement: the date of the order
      about: tables/south-superstore#col-order-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#south-superstore-order-date]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/south-superstore#col-order-date-format
      '@type': Claim
      statement: 'Format: yyyy-mm-dd'
      about: tables/south-superstore#col-order-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#south-superstore-order-date]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: 'value description: yyyy-mm-dd'
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 3240
        validValueCount: 3240
        invalidValueCount: 0
        sqlQuery: SELECT COUNT("Order Date"), COALESCE(SUM(CASE WHEN CAST("Order Date" AS TEXT) GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]' THEN 1 ELSE 0 END), 0) FROM "south_superstore"
        description: Character-pattern check on every non-NULL value; not a calendar validity check.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/south-superstore#col-ship-date
    '@type': Column
    name: Ship Date
    belongsToTable: tables/south-superstore
    sqlType: DATE
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:date
    label: south_superstore.Ship Date
    evidence: [references/database-schema#south-superstore]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3240
      nullCount: 0
      distinctCount: 1058
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '2013-01-07'
      maxValue: '2019-01-03'
      description: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/south-superstore#col-ship-date-description
      '@type': Claim
      statement: the date of the shipment
      about: tables/south-superstore#col-ship-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#south-superstore-ship-date]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/south-superstore#col-ship-date-format
      '@type': Claim
      statement: 'Format: yyyy-mm-dd'
      about: tables/south-superstore#col-ship-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#south-superstore-ship-date]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: 'value description: yyyy-mm-dd'
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 3240
        validValueCount: 3240
        invalidValueCount: 0
        sqlQuery: SELECT COUNT("Ship Date"), COALESCE(SUM(CASE WHEN CAST("Ship Date" AS TEXT) GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]' THEN 1 ELSE 0 END), 0) FROM "south_superstore"
        description: Character-pattern check on every non-NULL value; not a calendar validity check.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/south-superstore#col-ship-mode
    '@type': Column
    name: Ship Mode
    belongsToTable: tables/south-superstore
    sqlType: TEXT
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: south_superstore.Ship Mode
    evidence: [references/database-schema#south-superstore]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3240
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: First Class
      maxValue: Standard Class
      frequentValue:
      - {'@type': ValueCount, storedValue: Standard Class, valueRowCount: 1948}
      - {'@type': ValueCount, storedValue: Second Class, valueRowCount: 658}
      - {'@type': ValueCount, storedValue: First Class, valueRowCount: 468}
      - {'@type': ValueCount, storedValue: Same Day, valueRowCount: 166}
      frequentValuesComplete: true
    claim:
    - '@id': tables/south-superstore#col-ship-mode-description
      '@type': Claim
      statement: the ship mode of the order
      about: tables/south-superstore#col-ship-mode
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#south-superstore-ship-mode]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/south-superstore#col-ship-mode-scale
      '@type': Claim
      statement: 'Scale: Among three ship modes, First Class has the fastest delivery speed, followed by Second Class and the speed of the Standard Class is the slowest.'
      about: tables/south-superstore#col-ship-mode
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#south-superstore-ship-mode]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: 'commonsense evidence: Among three ship modes, First Class has the fastest delivery speed, followed by Second Class and the speed of the Standard Class is the slowest.'
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/south-superstore#col-customer-id
    '@type': Column
    name: Customer ID
    belongsToTable: tables/south-superstore
    sqlType: TEXT
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: south_superstore.Customer ID
    evidence: [references/database-schema#south-superstore]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3240
      nullCount: 0
      distinctCount: 512
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: AA-10375
      maxValue: ZD-21925
    claim:
    - '@id': tables/south-superstore#col-customer-id-description
      '@type': Claim
      statement: the id of the customer
      about: tables/south-superstore#col-customer-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#south-superstore-customer-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/south-superstore#col-region
    '@type': Column
    name: Region
    belongsToTable: tables/south-superstore
    sqlType: TEXT
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: south_superstore.Region
    evidence: [references/database-schema#south-superstore]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3240
      nullCount: 0
      distinctCount: 1
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: South
      maxValue: South
      frequentValue:
      - {'@type': ValueCount, storedValue: South, valueRowCount: 3240}
      frequentValuesComplete: true
    claim:
    - '@id': tables/south-superstore#col-region-description
      '@type': Claim
      statement: region of the customer's address
      about: tables/south-superstore#col-region
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#south-superstore-region]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/south-superstore#col-product-id
    '@type': Column
    name: Product ID
    belongsToTable: tables/south-superstore
    sqlType: TEXT
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: south_superstore.Product ID
    evidence: [references/database-schema#south-superstore]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3240
      nullCount: 0
      distinctCount: 1057
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: FUR-BO-10000330
      maxValue: TEC-PH-10004977
    claim:
    - '@id': tables/south-superstore#col-product-id-description
      '@type': Claim
      statement: the id of the product
      about: tables/south-superstore#col-product-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#south-superstore-product-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/south-superstore#col-sales
    '@type': Column
    name: Sales
    belongsToTable: tables/south-superstore
    sqlType: REAL
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: south_superstore.Sales
    evidence: [references/database-schema#south-superstore]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3240
      nullCount: 0
      distinctCount: 1375
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '1.167', '@type': 'xsd:decimal'}
      maxValue: {'@value': '22638.48', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/south-superstore#col-sales-description
      '@type': Claim
      statement: the sales of the product
      about: tables/south-superstore#col-sales
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#south-superstore-sales]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/south-superstore#col-sales-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Sales is the monetary amount of the product for the line item, so summing over line items is meaningful.'
      about: tables/south-superstore#col-sales
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#south-superstore, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/south-superstore#col-quantity
    '@type': Column
    name: Quantity
    belongsToTable: tables/south-superstore
    sqlType: INTEGER
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: south_superstore.Quantity
    evidence: [references/database-schema#south-superstore]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3240
      nullCount: 0
      distinctCount: 14
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 14
      frequentValue:
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 808}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 726}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 408}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 402}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 290}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 204}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 168}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 98}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 82}
      - {'@type': ValueCount, storedValue: 13, valueRowCount: 14}
      frequentValuesComplete: false
    claim:
    - '@id': tables/south-superstore#col-quantity-description
      '@type': Claim
      statement: the quantity of the product
      about: tables/south-superstore#col-quantity
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#south-superstore-quantity]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/south-superstore#col-quantity-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Quantity is a count of product units for the line item, so summing over line items is meaningful.'
      about: tables/south-superstore#col-quantity
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#south-superstore, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/south-superstore#col-discount
    '@type': Column
    name: Discount
    belongsToTable: tables/south-superstore
    sqlType: REAL
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: south_superstore.Discount
    evidence: [references/database-schema#south-superstore]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3240
      nullCount: 0
      distinctCount: 6
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '0.7', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '0.0', '@type': 'xsd:decimal'}, valueRowCount: 1610}
      - {'@type': ValueCount, storedValue: {'@value': '0.2', '@type': 'xsd:decimal'}, valueRowCount: 1288}
      - {'@type': ValueCount, storedValue: {'@value': '0.7', '@type': 'xsd:decimal'}, valueRowCount: 264}
      - {'@type': ValueCount, storedValue: {'@value': '0.4', '@type': 'xsd:decimal'}, valueRowCount: 32}
      - {'@type': ValueCount, storedValue: {'@value': '0.5', '@type': 'xsd:decimal'}, valueRowCount: 24}
      - {'@type': ValueCount, storedValue: {'@value': '0.45', '@type': 'xsd:decimal'}, valueRowCount: 22}
      frequentValuesComplete: true
    claim:
    - '@id': tables/south-superstore#col-discount-description
      '@type': Claim
      statement: the discount of the product
      about: tables/south-superstore#col-discount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#south-superstore-discount]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/south-superstore#col-discount-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Discount is a rate applied to the product, so summing it over rows is not meaningful.'
      about: tables/south-superstore#col-discount
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#south-superstore, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/south-superstore#col-profit
    '@type': Column
    name: Profit
    belongsToTable: tables/south-superstore
    sqlType: REAL
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: south_superstore.Profit
    evidence: [references/database-schema#south-superstore]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3240
      nullCount: 0
      distinctCount: 1469
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '-3839.9904', '@type': 'xsd:decimal'}
      maxValue: {'@value': '3177.475', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/south-superstore#col-profit-description
      '@type': Claim
      statement: the profit that the company got by selling the product
      about: tables/south-superstore#col-profit
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#south-superstore-profit]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/south-superstore#col-profit-scale
      '@type': Claim
      statement: 'Scale: if the value is negative'
      about: tables/south-superstore#col-profit
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#south-superstore-profit]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: 'deficiency: if the value is negative'
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/south-superstore#col-profit-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Profit is the monetary amount gained from the product for the line item, so summing over line items is meaningful.'
      about: tables/south-superstore#col-profit
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#south-superstore, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [Row ID]
foreignKey: [mappings/south-superstore-customer-id-region-to-people, mappings/south-superstore-product-id-region-to-product]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 3240
claim:
- '@id': tables/south-superstore#row-meaning
  '@type': Claim
  statement: Each row represents a line item of an order placed by a customer in the South region, specifying the product, quantity, sales, discount, and profit for that item.
  about: tables/south-superstore
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#south-superstore, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/south-superstore#table-description
  '@type': Claim
  statement: The table contains order line items for the South region, with each row detailing a product sold in an order. It includes order and shipment dates, shipping mode, customer and product identifiers, and financial figures such as sales, discount, and profit. The table is linked to the people and product tables via composite foreign keys involving Region.
  about: tables/south-superstore
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#south-superstore, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/south-superstore#conceptual-role
  '@type': Claim
  statement: 'One of the tables `central_superstore`, `east_superstore`, `south_superstore`, `west_superstore`, which have the same columns: their rows are of one class, *order line*. The four tables have identical columns and each row represents a line item of an order, differing only by region, so they are the same class split by region.'
  about: tables/south-superstore
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#south-superstore, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `south_superstore`

- **row meaning** (candidate, hypothesized, model-proposal): Each row represents a line item of an order placed by a customer in the South region, specifying the product, quantity, sales, discount, and profit for that item.
- **table description** (candidate, hypothesized, model-proposal): The table contains order line items for the South region, with each row detailing a product sold in an order. It includes order and shipment dates, shipping mode, customer and product identifiers, and financial figures such as sales, discount, and profit. The table is linked to the people and product tables via composite foreign keys involving Region.
- **conceptual role** (candidate, hypothesized, model-proposal): One of the tables `central_superstore`, `east_superstore`, `south_superstore`, `west_superstore`, which have the same columns: their rows are of one class, *order line*. The four tables have identical columns and each row represents a line item of an order, differing only by region, so they are the same class split by region.

Each row is one [order line](../concepts/order-line.md) (candidate): An order line is a line item of an order placed by a customer in a specific region, specifying the product, quantities, sales, discount, and profit for that item.

Rows: 3240.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `Row ID` | INTEGER | PK | 0 | 3240 | 10343 | 13582 |  | the unique id for rows (accepted, documented, verbatim) |
| `Order ID` | TEXT |  | 0 | 1644 | CA-2011-100293 | US-2018-168690 | 3 most frequent of 1644 values, under 1% of the non-NULL rows: `US-2013-108504` (11), `US-2017-108504` (11), `CA-2012-158421` (9) | the unique identifier for the order (accepted, documented, verbatim) |
| `Order Date` | DATE |  | 0 | 1078 | 2013-01-06 | 2018-12-29 |  | the date of the order (accepted, documented, verbatim) <br> Format: yyyy-mm-dd (accepted, documented, model-extraction, data check passed on all 3240 non-NULL values, 0 not matching) Quote: “value description: yyyy-mm-dd” |
| `Ship Date` | DATE |  | 0 | 1058 | 2013-01-07 | 2019-01-03 |  | the date of the shipment (accepted, documented, verbatim) <br> Format: yyyy-mm-dd (accepted, documented, model-extraction, data check passed on all 3240 non-NULL values, 0 not matching) Quote: “value description: yyyy-mm-dd” |
| `Ship Mode` | TEXT |  | 0 | 4 | First Class | Standard Class | all 4 values: `Standard Class` (1948), `Second Class` (658), `First Class` (468), `Same Day` (166) | the ship mode of the order (accepted, documented, verbatim) <br> Scale: Among three ship modes, First Class has the fastest delivery speed, followed by Second Class and the speed of the Standard Class is the slowest. (candidate, documented, model-extraction, data check not-possible) Quote: “commonsense evidence: Among three ship modes, First Class has the fastest delivery speed, followed by Second Class and the speed of the Standard Class is the slowest.” <br> documented codes: `First Class`; `Second Class`; `Standard Class` ([codes with quotes](../values/south-superstore-col-ship-mode.md)) |
| `Customer ID` | TEXT | FK | 0 | 512 | AA-10375 | ZD-21925 |  | the id of the customer (accepted, documented, verbatim) <br> refers to concept [customer](../concepts/customer.md): customer who placed the order line item (candidate); a customer is named by `people.Customer Name` |
| `Region` | TEXT | FK | 0 | 1 | South | South | the only value: `South` (3240) | region of the customer's address (accepted, documented, verbatim) |
| `Product ID` | TEXT | FK | 0 | 1057 | FUR-BO-10000330 | TEC-PH-10004977 |  | the id of the product (accepted, documented, verbatim) <br> refers to concept [product](../concepts/product.md): product sold in the order line item (candidate); a product is named by `product.Product Name` |
| `Sales` | REAL |  | 0 | 1375 | 1.167 | 22638.48 |  | the sales of the product (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Sales is the monetary amount of the product for the line item, so summing over line items is meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Quantity` | INTEGER |  | 0 | 14 | 1 | 14 | 10 most frequent of 14 values, 98% of the non-NULL rows: `3` (808), `2` (726), `4` (408), `5` (402), `1` (290), `7` (204), `6` (168), `8` (98), `9` (82), `13` (14) | the quantity of the product (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Quantity is a count of product units for the line item, so summing over line items is meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Discount` | REAL |  | 0 | 6 | 0.0 | 0.7 | all 6 values: `0.0` (1610), `0.2` (1288), `0.7` (264), `0.4` (32), `0.5` (24), `0.45` (22) | the discount of the product (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Discount is a rate applied to the product, so summing it over rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Profit` | REAL |  | 0 | 1469 | -3839.9904 | 3177.475 |  | the profit that the company got by selling the product (accepted, documented, verbatim) <br> Scale: if the value is negative (candidate, documented, model-extraction, data check not-possible) Quote: “deficiency: if the value is negative” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Profit is the monetary amount gained from the product for the line item, so summing over line items is meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `Order Date`: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values. `Ship Date`: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.

## Relationships

- [south_superstore (Customer ID, Region) → people (Customer ID, Region)](../mappings/south-superstore-customer-id-region-to-people.md) (accepted, declared)
- [south_superstore (Product ID, Region) → product (Product ID, Region)](../mappings/south-superstore-product-id-region-to-product.md) (accepted, declared)

## Values and rules

- Values: [Codes of south_superstore.Ship Mode](../values/south-superstore-col-ship-mode.md)
- Rule: [negative profit deficiency](../rules/negative-profit-deficiency.md)
- Rule: [original price from sales and discount](../rules/original-price-from-sales-and-discount.md)
- Rule: [total cost of products](../rules/total-cost-of-products.md)
