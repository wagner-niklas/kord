---
type: table
title: east_superstore
description: SQLite table east_superstore with 12 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset/superstore/
'@id': tables/east-superstore
'@type': Table
isPartOf: ./
page: tables/east-superstore.md
generated: {'@id': activities/build-bird-train-subset-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://superstore/east_superstore
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/east-superstore#col-row-id
    '@type': Column
    name: Row ID
    belongsToTable: tables/east-superstore
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: false
    datatype: xsd:integer
    label: east_superstore.Row ID
    evidence: [references/database-schema#east-superstore]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5696
      nullCount: 0
      distinctCount: 5696
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 4647
      maxValue: 10342
    claim:
    - '@id': tables/east-superstore#col-row-id-description
      '@type': Claim
      statement: the unique id for rows
      about: tables/east-superstore#col-row-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#east-superstore-row-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/east-superstore#col-order-id
    '@type': Column
    name: Order ID
    belongsToTable: tables/east-superstore
    sqlType: TEXT
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: east_superstore.Order ID
    evidence: [references/database-schema#east-superstore]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5696
      nullCount: 0
      distinctCount: 2802
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: CA-2011-100006
      maxValue: US-2018-169551
      frequentValue:
      - {'@type': ValueCount, storedValue: CA-2014-100111, valueRowCount: 14}
      - {'@type': ValueCount, storedValue: CA-2018-100111, valueRowCount: 14}
      - {'@type': ValueCount, storedValue: CA-2014-157987, valueRowCount: 12}
      frequentValuesComplete: false
    claim:
    - '@id': tables/east-superstore#col-order-id-description
      '@type': Claim
      statement: the unique identifier for the order
      about: tables/east-superstore#col-order-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#east-superstore-order-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/east-superstore#col-order-date
    '@type': Column
    name: Order Date
    belongsToTable: tables/east-superstore
    sqlType: DATE
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:date
    label: east_superstore.Order Date
    evidence: [references/database-schema#east-superstore]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5696
      nullCount: 0
      distinctCount: 1354
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '2013-01-05'
      maxValue: '2018-12-30'
      description: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/east-superstore#col-order-date-description
      '@type': Claim
      statement: the date of the order
      about: tables/east-superstore#col-order-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#east-superstore-order-date]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/east-superstore#col-order-date-format
      '@type': Claim
      statement: 'Format: yyyy-mm-dd'
      about: tables/east-superstore#col-order-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#east-superstore-order-date]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: 'value description: yyyy-mm-dd'
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 5696
        validValueCount: 5696
        invalidValueCount: 0
        sqlQuery: SELECT COUNT("Order Date"), COALESCE(SUM(CASE WHEN CAST("Order Date" AS TEXT) GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]' THEN 1 ELSE 0 END), 0) FROM "east_superstore"
        description: Character-pattern check on every non-NULL value; not a calendar validity check.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/east-superstore#col-ship-date
    '@type': Column
    name: Ship Date
    belongsToTable: tables/east-superstore
    sqlType: DATE
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:date
    label: east_superstore.Ship Date
    evidence: [references/database-schema#east-superstore]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5696
      nullCount: 0
      distinctCount: 1412
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '2013-01-12'
      maxValue: '2019-01-04'
      description: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/east-superstore#col-ship-date-description
      '@type': Claim
      statement: the date of the shipment
      about: tables/east-superstore#col-ship-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#east-superstore-ship-date]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/east-superstore#col-ship-date-format
      '@type': Claim
      statement: 'Format: yyyy-mm-dd'
      about: tables/east-superstore#col-ship-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#east-superstore-ship-date]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: 'value description: yyyy-mm-dd'
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 5696
        validValueCount: 5696
        invalidValueCount: 0
        sqlQuery: SELECT COUNT("Ship Date"), COALESCE(SUM(CASE WHEN CAST("Ship Date" AS TEXT) GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]' THEN 1 ELSE 0 END), 0) FROM "east_superstore"
        description: Character-pattern check on every non-NULL value; not a calendar validity check.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/east-superstore#col-ship-mode
    '@type': Column
    name: Ship Mode
    belongsToTable: tables/east-superstore
    sqlType: TEXT
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: east_superstore.Ship Mode
    evidence: [references/database-schema#east-superstore]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5696
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: First Class
      maxValue: Standard Class
      frequentValue:
      - {'@type': ValueCount, storedValue: Standard Class, valueRowCount: 3346}
      - {'@type': ValueCount, storedValue: Second Class, valueRowCount: 1060}
      - {'@type': ValueCount, storedValue: First Class, valueRowCount: 980}
      - {'@type': ValueCount, storedValue: Same Day, valueRowCount: 310}
      frequentValuesComplete: true
    claim:
    - '@id': tables/east-superstore#col-ship-mode-description
      '@type': Claim
      statement: the ship mode of the order
      about: tables/east-superstore#col-ship-mode
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#east-superstore-ship-mode]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/east-superstore#col-ship-mode-scale
      '@type': Claim
      statement: 'Scale: Among three ship modes, First Class has the fastest delivery speed, followed by Second Class and the speed of the Standard Class is the slowest.'
      about: tables/east-superstore#col-ship-mode
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#east-superstore-ship-mode]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: 'commonsense evidence: Among three ship modes, First Class has the fastest delivery speed, followed by Second Class and the speed of the Standard Class is the slowest.'
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/east-superstore#col-customer-id
    '@type': Column
    name: Customer ID
    belongsToTable: tables/east-superstore
    sqlType: TEXT
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: east_superstore.Customer ID
    evidence: [references/database-schema#east-superstore]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5696
      nullCount: 0
      distinctCount: 674
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: AA-10315
      maxValue: ZC-21910
    claim:
    - '@id': tables/east-superstore#col-customer-id-description
      '@type': Claim
      statement: the id of the customer
      about: tables/east-superstore#col-customer-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#east-superstore-customer-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/east-superstore#col-region
    '@type': Column
    name: Region
    belongsToTable: tables/east-superstore
    sqlType: TEXT
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: east_superstore.Region
    evidence: [references/database-schema#east-superstore]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5696
      nullCount: 0
      distinctCount: 1
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: East
      maxValue: East
      frequentValue:
      - {'@type': ValueCount, storedValue: East, valueRowCount: 5696}
      frequentValuesComplete: true
    claim:
    - '@id': tables/east-superstore#col-region-description
      '@type': Claim
      statement: region of the customer's address
      about: tables/east-superstore#col-region
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#east-superstore-region]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/east-superstore#col-product-id
    '@type': Column
    name: Product ID
    belongsToTable: tables/east-superstore
    sqlType: TEXT
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: east_superstore.Product ID
    evidence: [references/database-schema#east-superstore]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5696
      nullCount: 0
      distinctCount: 1422
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: FUR-BO-10000362
      maxValue: TEC-PH-10004977
    claim:
    - '@id': tables/east-superstore#col-product-id-description
      '@type': Claim
      statement: the id of the product
      about: tables/east-superstore#col-product-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#east-superstore-product-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/east-superstore#col-sales
    '@type': Column
    name: Sales
    belongsToTable: tables/east-superstore
    sqlType: REAL
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: east_superstore.Sales
    evidence: [references/database-schema#east-superstore]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5696
      nullCount: 0
      distinctCount: 2257
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '0.852', '@type': 'xsd:decimal'}
      maxValue: {'@value': '11199.968', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/east-superstore#col-sales-description
      '@type': Claim
      statement: the sales of the product
      about: tables/east-superstore#col-sales
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#east-superstore-sales]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/east-superstore#col-sales-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Sales is the monetary amount of the product line item, so summing over rows gives total sales.'
      about: tables/east-superstore#col-sales
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#east-superstore, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/east-superstore#col-quantity
    '@type': Column
    name: Quantity
    belongsToTable: tables/east-superstore
    sqlType: INTEGER
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: east_superstore.Quantity
    evidence: [references/database-schema#east-superstore]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5696
      nullCount: 0
      distinctCount: 14
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 14
      frequentValue:
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 1422}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 1382}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 670}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 628}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 542}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 354}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 324}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 150}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 126}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 38}
      frequentValuesComplete: false
    claim:
    - '@id': tables/east-superstore#col-quantity-description
      '@type': Claim
      statement: the quantity of the product
      about: tables/east-superstore#col-quantity
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#east-superstore-quantity]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/east-superstore#col-quantity-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Quantity is the count of product units in the line item, so summing over rows gives total units sold.'
      about: tables/east-superstore#col-quantity
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#east-superstore, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/east-superstore#col-discount
    '@type': Column
    name: Discount
    belongsToTable: tables/east-superstore
    sqlType: REAL
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: east_superstore.Discount
    evidence: [references/database-schema#east-superstore]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5696
      nullCount: 0
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '0.7', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '0.0', '@type': 'xsd:decimal'}, valueRowCount: 2898}
      - {'@type': ValueCount, storedValue: {'@value': '0.2', '@type': 'xsd:decimal'}, valueRowCount: 1724}
      - {'@type': ValueCount, storedValue: {'@value': '0.7', '@type': 'xsd:decimal'}, valueRowCount: 372}
      - {'@type': ValueCount, storedValue: {'@value': '0.4', '@type': 'xsd:decimal'}, valueRowCount: 354}
      - {'@type': ValueCount, storedValue: {'@value': '0.3', '@type': 'xsd:decimal'}, valueRowCount: 160}
      - {'@type': ValueCount, storedValue: {'@value': '0.1', '@type': 'xsd:decimal'}, valueRowCount: 152}
      - {'@type': ValueCount, storedValue: {'@value': '0.5', '@type': 'xsd:decimal'}, valueRowCount: 36}
      frequentValuesComplete: true
    claim:
    - '@id': tables/east-superstore#col-discount-description
      '@type': Claim
      statement: the discount of the product
      about: tables/east-superstore#col-discount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#east-superstore-discount]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/east-superstore#col-discount-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Discount is a rate applied to the product price, so summing discounts across rows is not meaningful.'
      about: tables/east-superstore#col-discount
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#east-superstore, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/east-superstore#col-profit
    '@type': Column
    name: Profit
    belongsToTable: tables/east-superstore
    sqlType: REAL
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: east_superstore.Profit
    evidence: [references/database-schema#east-superstore]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5696
      nullCount: 0
      distinctCount: 2494
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '-6599.978', '@type': 'xsd:decimal'}
      maxValue: {'@value': '5039.9856', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/east-superstore#col-profit-description
      '@type': Claim
      statement: the profit that the company got by selling the product
      about: tables/east-superstore#col-profit
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#east-superstore-profit]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/east-superstore#col-profit-scale
      '@type': Claim
      statement: 'Scale: if the value is negative'
      about: tables/east-superstore#col-profit
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#east-superstore-profit]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: 'deficiency: if the value is negative'
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/east-superstore#col-profit-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Profit is the monetary gain from the product line item, so summing over rows gives total profit.'
      about: tables/east-superstore#col-profit
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#east-superstore, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [Row ID]
foreignKey: [mappings/east-superstore-customer-id-region-to-people, mappings/east-superstore-product-id-region-to-product]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 5696
claim:
- '@id': tables/east-superstore#row-meaning
  '@type': Claim
  statement: Each row represents one line item of an order placed by a customer in the East region, specifying the product, quantities, sales, discount, and profit for that item.
  about: tables/east-superstore
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#east-superstore, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/east-superstore#table-description
  '@type': Claim
  statement: This table contains order line items for the East region, with each row corresponding to a product within an order. It includes order and shipment details, customer and product identifiers, and financial metrics such as sales, discount, and profit. The table is linked to the people and product tables via composite foreign keys on Customer ID and Region, and Product ID and Region.
  about: tables/east-superstore
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#east-superstore, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/east-superstore#conceptual-role
  '@type': Claim
  statement: 'One of the tables `central_superstore`, `east_superstore`, `south_superstore`, `west_superstore`, which have the same columns: their rows are of one class, *order line*. The four tables have identical columns and each row represents a line item of an order, differing only by region, so they are the same class split by region.'
  about: tables/east-superstore
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#east-superstore, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `east_superstore`

- **row meaning** (candidate, hypothesized, model-proposal): Each row represents one line item of an order placed by a customer in the East region, specifying the product, quantities, sales, discount, and profit for that item.
- **table description** (candidate, hypothesized, model-proposal): This table contains order line items for the East region, with each row corresponding to a product within an order. It includes order and shipment details, customer and product identifiers, and financial metrics such as sales, discount, and profit. The table is linked to the people and product tables via composite foreign keys on Customer ID and Region, and Product ID and Region.
- **conceptual role** (candidate, hypothesized, model-proposal): One of the tables `central_superstore`, `east_superstore`, `south_superstore`, `west_superstore`, which have the same columns: their rows are of one class, *order line*. The four tables have identical columns and each row represents a line item of an order, differing only by region, so they are the same class split by region.

Each row is one [order line](../concepts/order-line.md) (candidate): An order line is a line item of an order placed by a customer in a specific region, specifying the product, quantities, sales, discount, and profit for that item.

Rows: 5696.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `Row ID` | INTEGER | PK | 0 | 5696 | 4647 | 10342 |  | the unique id for rows (accepted, documented, verbatim) |
| `Order ID` | TEXT |  | 0 | 2802 | CA-2011-100006 | US-2018-169551 | 3 most frequent of 2802 values, under 1% of the non-NULL rows: `CA-2014-100111` (14), `CA-2018-100111` (14), `CA-2014-157987` (12) | the unique identifier for the order (accepted, documented, verbatim) |
| `Order Date` | DATE |  | 0 | 1354 | 2013-01-05 | 2018-12-30 |  | the date of the order (accepted, documented, verbatim) <br> Format: yyyy-mm-dd (accepted, documented, model-extraction, data check passed on all 5696 non-NULL values, 0 not matching) Quote: “value description: yyyy-mm-dd” |
| `Ship Date` | DATE |  | 0 | 1412 | 2013-01-12 | 2019-01-04 |  | the date of the shipment (accepted, documented, verbatim) <br> Format: yyyy-mm-dd (accepted, documented, model-extraction, data check passed on all 5696 non-NULL values, 0 not matching) Quote: “value description: yyyy-mm-dd” |
| `Ship Mode` | TEXT |  | 0 | 4 | First Class | Standard Class | all 4 values: `Standard Class` (3346), `Second Class` (1060), `First Class` (980), `Same Day` (310) | the ship mode of the order (accepted, documented, verbatim) <br> Scale: Among three ship modes, First Class has the fastest delivery speed, followed by Second Class and the speed of the Standard Class is the slowest. (candidate, documented, model-extraction, data check not-possible) Quote: “commonsense evidence: Among three ship modes, First Class has the fastest delivery speed, followed by Second Class and the speed of the Standard Class is the slowest.” <br> documented codes: `First Class`; `Second Class`; `Standard Class` ([codes with quotes](../values/east-superstore-col-ship-mode.md)) |
| `Customer ID` | TEXT | FK | 0 | 674 | AA-10315 | ZC-21910 |  | the id of the customer (accepted, documented, verbatim) <br> refers to concept [customer](../concepts/customer.md): customer who placed the order line item (candidate); a customer is named by `people.Customer Name` |
| `Region` | TEXT | FK | 0 | 1 | East | East | the only value: `East` (5696) | region of the customer's address (accepted, documented, verbatim) |
| `Product ID` | TEXT | FK | 0 | 1422 | FUR-BO-10000362 | TEC-PH-10004977 |  | the id of the product (accepted, documented, verbatim) <br> refers to concept [product](../concepts/product.md): product sold in the order line item (candidate); a product is named by `product.Product Name` |
| `Sales` | REAL |  | 0 | 2257 | 0.852 | 11199.968 |  | the sales of the product (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Sales is the monetary amount of the product line item, so summing over rows gives total sales. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Quantity` | INTEGER |  | 0 | 14 | 1 | 14 | 10 most frequent of 14 values, 98% of the non-NULL rows: `2` (1422), `3` (1382), `4` (670), `5` (628), `1` (542), `6` (354), `7` (324), `9` (150), `8` (126), `10` (38) | the quantity of the product (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Quantity is the count of product units in the line item, so summing over rows gives total units sold. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Discount` | REAL |  | 0 | 7 | 0.0 | 0.7 | all 7 values: `0.0` (2898), `0.2` (1724), `0.7` (372), `0.4` (354), `0.3` (160), `0.1` (152), `0.5` (36) | the discount of the product (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Discount is a rate applied to the product price, so summing discounts across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Profit` | REAL |  | 0 | 2494 | -6599.978 | 5039.9856 |  | the profit that the company got by selling the product (accepted, documented, verbatim) <br> Scale: if the value is negative (candidate, documented, model-extraction, data check not-possible) Quote: “deficiency: if the value is negative” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Profit is the monetary gain from the product line item, so summing over rows gives total profit. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `Order Date`: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values. `Ship Date`: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.

## Relationships

- [east_superstore (Customer ID, Region) → people (Customer ID, Region)](../mappings/east-superstore-customer-id-region-to-people.md) (accepted, declared)
- [east_superstore (Product ID, Region) → product (Product ID, Region)](../mappings/east-superstore-product-id-region-to-product.md) (accepted, declared)

## Values and rules

- Values: [Codes of east_superstore.Ship Mode](../values/east-superstore-col-ship-mode.md)
- Rule: [negative profit deficiency](../rules/negative-profit-deficiency.md)
- Rule: [original price from sales and discount](../rules/original-price-from-sales-and-discount.md)
- Rule: [total cost of products](../rules/total-cost-of-products.md)
