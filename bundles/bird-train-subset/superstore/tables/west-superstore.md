---
type: table
title: west_superstore
description: SQLite table west_superstore with 12 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset/superstore/
'@id': tables/west-superstore
'@type': Table
isPartOf: ./
page: tables/west-superstore.md
generated: {'@id': activities/build-bird-train-subset-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://superstore/west_superstore
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/west-superstore#col-row-id
    '@type': Column
    name: Row ID
    belongsToTable: tables/west-superstore
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: false
    datatype: xsd:integer
    label: west_superstore.Row ID
    evidence: [references/database-schema#west-superstore]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 6406
      nullCount: 0
      distinctCount: 6406
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 13583
      maxValue: 19988
    claim:
    - '@id': tables/west-superstore#col-row-id-description
      '@type': Claim
      statement: the unique id for rows
      about: tables/west-superstore#col-row-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#west-superstore-row-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/west-superstore#col-order-id
    '@type': Column
    name: Order ID
    belongsToTable: tables/west-superstore
    sqlType: TEXT
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: west_superstore.Order ID
    evidence: [references/database-schema#west-superstore]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 6406
      nullCount: 0
      distinctCount: 3222
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: CA-2011-100090
      maxValue: US-2018-168802
      frequentValue:
      - {'@type': ValueCount, storedValue: CA-2013-165330, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: CA-2017-165330, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: CA-2011-106439, valueRowCount: 9}
      frequentValuesComplete: false
    claim:
    - '@id': tables/west-superstore#col-order-id-description
      '@type': Claim
      statement: the unique identifier for the order
      about: tables/west-superstore#col-order-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#west-superstore-order-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/west-superstore#col-order-date
    '@type': Column
    name: Order Date
    belongsToTable: tables/west-superstore
    sqlType: DATE
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:date
    label: west_superstore.Order Date
    evidence: [references/database-schema#west-superstore]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 6406
      nullCount: 0
      distinctCount: 1448
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '2013-01-06'
      maxValue: '2018-12-30'
      description: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/west-superstore#col-order-date-description
      '@type': Claim
      statement: the date of the order
      about: tables/west-superstore#col-order-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#west-superstore-order-date]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/west-superstore#col-order-date-format
      '@type': Claim
      statement: 'Format: yyyy-mm-dd'
      about: tables/west-superstore#col-order-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#west-superstore-order-date]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: 'value description: yyyy-mm-dd'
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 6406
        validValueCount: 6406
        invalidValueCount: 0
        sqlQuery: SELECT COUNT("Order Date"), COALESCE(SUM(CASE WHEN CAST("Order Date" AS TEXT) GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]' THEN 1 ELSE 0 END), 0) FROM "west_superstore"
        description: Character-pattern check on every non-NULL value; not a calendar validity check.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/west-superstore#col-ship-date
    '@type': Column
    name: Ship Date
    belongsToTable: tables/west-superstore
    sqlType: DATE
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:date
    label: west_superstore.Ship Date
    evidence: [references/database-schema#west-superstore]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 6406
      nullCount: 0
      distinctCount: 1519
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '2013-01-08'
      maxValue: '2019-01-05'
      description: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/west-superstore#col-ship-date-description
      '@type': Claim
      statement: the date of the shipment
      about: tables/west-superstore#col-ship-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#west-superstore-ship-date]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/west-superstore#col-ship-date-format
      '@type': Claim
      statement: 'Format: yyyy-mm-dd'
      about: tables/west-superstore#col-ship-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#west-superstore-ship-date]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: 'value description: yyyy-mm-dd'
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 6406
        validValueCount: 6406
        invalidValueCount: 0
        sqlQuery: SELECT COUNT("Ship Date"), COALESCE(SUM(CASE WHEN CAST("Ship Date" AS TEXT) GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]' THEN 1 ELSE 0 END), 0) FROM "west_superstore"
        description: Character-pattern check on every non-NULL value; not a calendar validity check.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/west-superstore#col-ship-mode
    '@type': Column
    name: Ship Mode
    belongsToTable: tables/west-superstore
    sqlType: TEXT
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: west_superstore.Ship Mode
    evidence: [references/database-schema#west-superstore]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 6406
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: First Class
      maxValue: Standard Class
      frequentValue:
      - {'@type': ValueCount, storedValue: Standard Class, valueRowCount: 3764}
      - {'@type': ValueCount, storedValue: Second Class, valueRowCount: 1242}
      - {'@type': ValueCount, storedValue: First Class, valueRowCount: 1030}
      - {'@type': ValueCount, storedValue: Same Day, valueRowCount: 370}
      frequentValuesComplete: true
    claim:
    - '@id': tables/west-superstore#col-ship-mode-description
      '@type': Claim
      statement: the ship mode of the order
      about: tables/west-superstore#col-ship-mode
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#west-superstore-ship-mode]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/west-superstore#col-ship-mode-scale
      '@type': Claim
      statement: 'Scale: Among three ship modes, First Class has the fastest delivery speed, followed by Second Class and the speed of the Standard Class is the slowest.'
      about: tables/west-superstore#col-ship-mode
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#west-superstore-ship-mode]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: 'commonsense evidence: Among three ship modes, First Class has the fastest delivery speed, followed by Second Class and the speed of the Standard Class is the slowest.'
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/west-superstore#col-customer-id
    '@type': Column
    name: Customer ID
    belongsToTable: tables/west-superstore
    sqlType: TEXT
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: west_superstore.Customer ID
    evidence: [references/database-schema#west-superstore]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 6406
      nullCount: 0
      distinctCount: 686
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: AA-10315
      maxValue: ZD-21925
    claim:
    - '@id': tables/west-superstore#col-customer-id-description
      '@type': Claim
      statement: the id of the customer
      about: tables/west-superstore#col-customer-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#west-superstore-customer-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/west-superstore#col-region
    '@type': Column
    name: Region
    belongsToTable: tables/west-superstore
    sqlType: TEXT
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: west_superstore.Region
    evidence: [references/database-schema#west-superstore]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 6406
      nullCount: 0
      distinctCount: 1
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: West
      maxValue: West
      frequentValue:
      - {'@type': ValueCount, storedValue: West, valueRowCount: 6406}
      frequentValuesComplete: true
    claim:
    - '@id': tables/west-superstore#col-region-description
      '@type': Claim
      statement: region of the customer's address
      about: tables/west-superstore#col-region
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#west-superstore-region]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/west-superstore#col-product-id
    '@type': Column
    name: Product ID
    belongsToTable: tables/west-superstore
    sqlType: TEXT
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: west_superstore.Product ID
    evidence: [references/database-schema#west-superstore]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 6406
      nullCount: 0
      distinctCount: 1509
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: FUR-BO-10000330
      maxValue: TEC-PH-10004977
    claim:
    - '@id': tables/west-superstore#col-product-id-description
      '@type': Claim
      statement: the id of the product
      about: tables/west-superstore#col-product-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#west-superstore-product-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/west-superstore#col-sales
    '@type': Column
    name: Sales
    belongsToTable: tables/west-superstore
    sqlType: REAL
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: west_superstore.Sales
    evidence: [references/database-schema#west-superstore]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 6406
      nullCount: 0
      distinctCount: 2348
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '0.99', '@type': 'xsd:decimal'}
      maxValue: {'@value': '13999.96', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/west-superstore#col-sales-description
      '@type': Claim
      statement: the sales of the product
      about: tables/west-superstore#col-sales
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#west-superstore-sales]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/west-superstore#col-sales-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Sales is the monetary amount of the product line item, so summing over rows gives total sales.'
      about: tables/west-superstore#col-sales
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#west-superstore, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/west-superstore#col-quantity
    '@type': Column
    name: Quantity
    belongsToTable: tables/west-superstore
    sqlType: INTEGER
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: west_superstore.Quantity
    evidence: [references/database-schema#west-superstore]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 6406
      nullCount: 0
      distinctCount: 14
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 14
      frequentValue:
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 1530}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 1522}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 810}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 758}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 566}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 382}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 374}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 174}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 166}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 38}
      frequentValuesComplete: false
    claim:
    - '@id': tables/west-superstore#col-quantity-description
      '@type': Claim
      statement: the quantity of the product
      about: tables/west-superstore#col-quantity
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#west-superstore-quantity]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/west-superstore#col-quantity-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Quantity is the count of product units in the line item, so summing over rows gives total units sold.'
      about: tables/west-superstore#col-quantity
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#west-superstore, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/west-superstore#col-discount
    '@type': Column
    name: Discount
    belongsToTable: tables/west-superstore
    sqlType: REAL
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: west_superstore.Discount
    evidence: [references/database-schema#west-superstore]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 6406
      nullCount: 0
      distinctCount: 5
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '0.7', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '0.0', '@type': 'xsd:decimal'}, valueRowCount: 3432}
      - {'@type': ValueCount, storedValue: {'@value': '0.2', '@type': 'xsd:decimal'}, valueRowCount: 2634}
      - {'@type': ValueCount, storedValue: {'@value': '0.7', '@type': 'xsd:decimal'}, valueRowCount: 200}
      - {'@type': ValueCount, storedValue: {'@value': '0.15', '@type': 'xsd:decimal'}, valueRowCount: 104}
      - {'@type': ValueCount, storedValue: {'@value': '0.5', '@type': 'xsd:decimal'}, valueRowCount: 36}
      frequentValuesComplete: true
    claim:
    - '@id': tables/west-superstore#col-discount-description
      '@type': Claim
      statement: the discount of the product
      about: tables/west-superstore#col-discount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#west-superstore-discount]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/west-superstore#col-discount-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Discount is a rate applied to the line item, so summing discounts across rows is not meaningful.'
      about: tables/west-superstore#col-discount
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#west-superstore, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/west-superstore#col-profit
    '@type': Column
    name: Profit
    belongsToTable: tables/west-superstore
    sqlType: REAL
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: west_superstore.Profit
    evidence: [references/database-schema#west-superstore]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 6406
      nullCount: 0
      distinctCount: 2614
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '-3399.98', '@type': 'xsd:decimal'}
      maxValue: {'@value': '6719.9808', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/west-superstore#col-profit-description
      '@type': Claim
      statement: the profit that the company got by selling the product
      about: tables/west-superstore#col-profit
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#west-superstore-profit]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/west-superstore#col-profit-scale
      '@type': Claim
      statement: 'Scale: if the value is negative'
      about: tables/west-superstore#col-profit
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#west-superstore-profit]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: 'deficiency: if the value is negative'
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/west-superstore#col-profit-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Profit is the monetary gain from the product line item, so summing over rows gives total profit.'
      about: tables/west-superstore#col-profit
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#west-superstore, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [Row ID]
foreignKey: [mappings/west-superstore-customer-id-region-to-people, mappings/west-superstore-product-id-region-to-product]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 6406
claim:
- '@id': tables/west-superstore#row-meaning
  '@type': Claim
  statement: Each row represents a line item of an order placed by a customer in the West region, specifying the product, quantities, sales, discount, and profit for that item.
  about: tables/west-superstore
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#west-superstore, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/west-superstore#table-description
  '@type': Claim
  statement: This table contains order line items for the West region, with each row detailing an order's product, shipping, and financial metrics. It includes information about the order, customer, product, and the sales transaction. The table appears to be a regional subset of a larger superstore dataset.
  about: tables/west-superstore
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#west-superstore, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/west-superstore#conceptual-role
  '@type': Claim
  statement: 'One of the tables `central_superstore`, `east_superstore`, `south_superstore`, `west_superstore`, which have the same columns: their rows are of one class, *order line*. The four tables have identical columns and each row represents a line item of an order, differing only by region, so they are the same class split by region.'
  about: tables/west-superstore
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#west-superstore, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `west_superstore`

- **row meaning** (candidate, hypothesized, model-proposal): Each row represents a line item of an order placed by a customer in the West region, specifying the product, quantities, sales, discount, and profit for that item.
- **table description** (candidate, hypothesized, model-proposal): This table contains order line items for the West region, with each row detailing an order's product, shipping, and financial metrics. It includes information about the order, customer, product, and the sales transaction. The table appears to be a regional subset of a larger superstore dataset.
- **conceptual role** (candidate, hypothesized, model-proposal): One of the tables `central_superstore`, `east_superstore`, `south_superstore`, `west_superstore`, which have the same columns: their rows are of one class, *order line*. The four tables have identical columns and each row represents a line item of an order, differing only by region, so they are the same class split by region.

Each row is one [order line](../concepts/order-line.md) (candidate): An order line is a line item of an order placed by a customer in a specific region, specifying the product, quantities, sales, discount, and profit for that item.

Rows: 6406.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `Row ID` | INTEGER | PK | 0 | 6406 | 13583 | 19988 |  | the unique id for rows (accepted, documented, verbatim) |
| `Order ID` | TEXT |  | 0 | 3222 | CA-2011-100090 | US-2018-168802 | 3 most frequent of 3222 values, under 1% of the non-NULL rows: `CA-2013-165330` (11), `CA-2017-165330` (11), `CA-2011-106439` (9) | the unique identifier for the order (accepted, documented, verbatim) |
| `Order Date` | DATE |  | 0 | 1448 | 2013-01-06 | 2018-12-30 |  | the date of the order (accepted, documented, verbatim) <br> Format: yyyy-mm-dd (accepted, documented, model-extraction, data check passed on all 6406 non-NULL values, 0 not matching) Quote: “value description: yyyy-mm-dd” |
| `Ship Date` | DATE |  | 0 | 1519 | 2013-01-08 | 2019-01-05 |  | the date of the shipment (accepted, documented, verbatim) <br> Format: yyyy-mm-dd (accepted, documented, model-extraction, data check passed on all 6406 non-NULL values, 0 not matching) Quote: “value description: yyyy-mm-dd” |
| `Ship Mode` | TEXT |  | 0 | 4 | First Class | Standard Class | all 4 values: `Standard Class` (3764), `Second Class` (1242), `First Class` (1030), `Same Day` (370) | the ship mode of the order (accepted, documented, verbatim) <br> Scale: Among three ship modes, First Class has the fastest delivery speed, followed by Second Class and the speed of the Standard Class is the slowest. (candidate, documented, model-extraction, data check not-possible) Quote: “commonsense evidence: Among three ship modes, First Class has the fastest delivery speed, followed by Second Class and the speed of the Standard Class is the slowest.” <br> documented codes: `First Class`; `Second Class`; `Standard Class` ([codes with quotes](../values/west-superstore-col-ship-mode.md)) |
| `Customer ID` | TEXT | FK | 0 | 686 | AA-10315 | ZD-21925 |  | the id of the customer (accepted, documented, verbatim) <br> refers to concept [customer](../concepts/customer.md): customer who placed the order line item (candidate); a customer is named by `people.Customer Name` |
| `Region` | TEXT | FK | 0 | 1 | West | West | the only value: `West` (6406) | region of the customer's address (accepted, documented, verbatim) |
| `Product ID` | TEXT | FK | 0 | 1509 | FUR-BO-10000330 | TEC-PH-10004977 |  | the id of the product (accepted, documented, verbatim) <br> refers to concept [product](../concepts/product.md): product sold in the order line item (candidate); a product is named by `product.Product Name` |
| `Sales` | REAL |  | 0 | 2348 | 0.99 | 13999.96 |  | the sales of the product (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Sales is the monetary amount of the product line item, so summing over rows gives total sales. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Quantity` | INTEGER |  | 0 | 14 | 1 | 14 | 10 most frequent of 14 values, 98% of the non-NULL rows: `3` (1530), `2` (1522), `5` (810), `4` (758), `1` (566), `7` (382), `6` (374), `8` (174), `9` (166), `10` (38) | the quantity of the product (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Quantity is the count of product units in the line item, so summing over rows gives total units sold. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Discount` | REAL |  | 0 | 5 | 0.0 | 0.7 | all 5 values: `0.0` (3432), `0.2` (2634), `0.7` (200), `0.15` (104), `0.5` (36) | the discount of the product (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Discount is a rate applied to the line item, so summing discounts across rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Profit` | REAL |  | 0 | 2614 | -3399.98 | 6719.9808 |  | the profit that the company got by selling the product (accepted, documented, verbatim) <br> Scale: if the value is negative (candidate, documented, model-extraction, data check not-possible) Quote: “deficiency: if the value is negative” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Profit is the monetary gain from the product line item, so summing over rows gives total profit. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `Order Date`: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values. `Ship Date`: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.

## Relationships

- [west_superstore (Customer ID, Region) → people (Customer ID, Region)](../mappings/west-superstore-customer-id-region-to-people.md) (accepted, declared)
- [west_superstore (Product ID, Region) → product (Product ID, Region)](../mappings/west-superstore-product-id-region-to-product.md) (accepted, declared)

## Values and rules

- Values: [Codes of west_superstore.Ship Mode](../values/west-superstore-col-ship-mode.md)
- Rule: [negative profit deficiency](../rules/negative-profit-deficiency.md)
- Rule: [original price from sales and discount](../rules/original-price-from-sales-and-discount.md)
- Rule: [total cost of products](../rules/total-cost-of-products.md)
