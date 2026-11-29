---
type: table
title: central_superstore
description: SQLite table central_superstore with 12 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset/superstore/
'@id': tables/central-superstore
'@type': Table
isPartOf: ./
page: tables/central-superstore.md
generated: {'@id': activities/build-bird-train-subset-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://superstore/central_superstore
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/central-superstore#col-row-id
    '@type': Column
    name: Row ID
    belongsToTable: tables/central-superstore
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: false
    datatype: xsd:integer
    label: central_superstore.Row ID
    evidence: [references/database-schema#central-superstore]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 4646
      nullCount: 0
      distinctCount: 4646
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 4646
    claim:
    - '@id': tables/central-superstore#col-row-id-description
      '@type': Claim
      statement: the unique id for rows
      about: tables/central-superstore#col-row-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#central-superstore-row-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/central-superstore#col-order-id
    '@type': Column
    name: Order ID
    belongsToTable: tables/central-superstore
    sqlType: TEXT
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: central_superstore.Order ID
    evidence: [references/database-schema#central-superstore]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 4646
      nullCount: 0
      distinctCount: 2350
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: CA-2011-100678
      maxValue: US-2018-169502
      frequentValue:
      - {'@type': ValueCount, storedValue: CA-2013-105732, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: CA-2017-105732, valueRowCount: 10}
      - {'@type': ValueCount, storedValue: US-2012-163433, valueRowCount: 9}
      frequentValuesComplete: false
    claim:
    - '@id': tables/central-superstore#col-order-id-description
      '@type': Claim
      statement: the unique identifier for the order
      about: tables/central-superstore#col-order-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#central-superstore-order-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/central-superstore#col-order-date
    '@type': Column
    name: Order Date
    belongsToTable: tables/central-superstore
    sqlType: DATE
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:date
    label: central_superstore.Order Date
    evidence: [references/database-schema#central-superstore]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 4646
      nullCount: 0
      distinctCount: 1264
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '2013-01-03'
      maxValue: '2018-12-30'
      description: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/central-superstore#col-order-date-description
      '@type': Claim
      statement: the date of the order
      about: tables/central-superstore#col-order-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#central-superstore-order-date]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/central-superstore#col-order-date-format
      '@type': Claim
      statement: 'Format: yyyy-mm-dd'
      about: tables/central-superstore#col-order-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#central-superstore-order-date]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: 'value description: yyyy-mm-dd'
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 4646
        validValueCount: 4646
        invalidValueCount: 0
        sqlQuery: SELECT COUNT("Order Date"), COALESCE(SUM(CASE WHEN CAST("Order Date" AS TEXT) GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]' THEN 1 ELSE 0 END), 0) FROM "central_superstore"
        description: Character-pattern check on every non-NULL value; not a calendar validity check.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/central-superstore#col-ship-date
    '@type': Column
    name: Ship Date
    belongsToTable: tables/central-superstore
    sqlType: DATE
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:date
    label: central_superstore.Ship Date
    evidence: [references/database-schema#central-superstore]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 4646
      nullCount: 0
      distinctCount: 1298
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '2013-01-07'
      maxValue: '2019-01-05'
      description: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/central-superstore#col-ship-date-description
      '@type': Claim
      statement: the date of the shipment
      about: tables/central-superstore#col-ship-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#central-superstore-ship-date]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/central-superstore#col-ship-date-format
      '@type': Claim
      statement: 'Format: yyyy-mm-dd'
      about: tables/central-superstore#col-ship-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#central-superstore-ship-date]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: 'value description: yyyy-mm-dd'
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 4646
        validValueCount: 4646
        invalidValueCount: 0
        sqlQuery: SELECT COUNT("Ship Date"), COALESCE(SUM(CASE WHEN CAST("Ship Date" AS TEXT) GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]' THEN 1 ELSE 0 END), 0) FROM "central_superstore"
        description: Character-pattern check on every non-NULL value; not a calendar validity check.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/central-superstore#col-ship-mode
    '@type': Column
    name: Ship Mode
    belongsToTable: tables/central-superstore
    sqlType: TEXT
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: central_superstore.Ship Mode
    evidence: [references/database-schema#central-superstore]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 4646
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: First Class
      maxValue: Standard Class
      frequentValue:
      - {'@type': ValueCount, storedValue: Standard Class, valueRowCount: 2878}
      - {'@type': ValueCount, storedValue: Second Class, valueRowCount: 930}
      - {'@type': ValueCount, storedValue: First Class, valueRowCount: 598}
      - {'@type': ValueCount, storedValue: Same Day, valueRowCount: 240}
      frequentValuesComplete: true
    claim:
    - '@id': tables/central-superstore#col-ship-mode-description
      '@type': Claim
      statement: the ship mode of the order
      about: tables/central-superstore#col-ship-mode
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#central-superstore-ship-mode]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/central-superstore#col-ship-mode-scale
      '@type': Claim
      statement: 'Scale: Among three ship modes, First Class has the fastest delivery speed, followed by Second Class and the speed of the Standard Class is the slowest.'
      about: tables/central-superstore#col-ship-mode
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#central-superstore-ship-mode]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: Among three ship modes, First Class has the fastest delivery speed, followed by Second Class and the speed of the Standard Class is the slowest.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/central-superstore#col-customer-id
    '@type': Column
    name: Customer ID
    belongsToTable: tables/central-superstore
    sqlType: TEXT
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: central_superstore.Customer ID
    evidence: [references/database-schema#central-superstore]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 4646
      nullCount: 0
      distinctCount: 629
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: AA-10315
      maxValue: ZD-21925
    claim:
    - '@id': tables/central-superstore#col-customer-id-description
      '@type': Claim
      statement: the id of the customer
      about: tables/central-superstore#col-customer-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#central-superstore-customer-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/central-superstore#col-region
    '@type': Column
    name: Region
    belongsToTable: tables/central-superstore
    sqlType: TEXT
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: central_superstore.Region
    evidence: [references/database-schema#central-superstore]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 4646
      nullCount: 0
      distinctCount: 1
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Central
      maxValue: Central
      frequentValue:
      - {'@type': ValueCount, storedValue: Central, valueRowCount: 4646}
      frequentValuesComplete: true
    claim:
    - '@id': tables/central-superstore#col-region-description
      '@type': Claim
      statement: region of the customer's address
      about: tables/central-superstore#col-region
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#central-superstore-region]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/central-superstore#col-product-id
    '@type': Column
    name: Product ID
    belongsToTable: tables/central-superstore
    sqlType: TEXT
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: central_superstore.Product ID
    evidence: [references/database-schema#central-superstore]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 4646
      nullCount: 0
      distinctCount: 1310
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: FUR-BO-10000112
      maxValue: TEC-PH-10004977
    claim:
    - '@id': tables/central-superstore#col-product-id-description
      '@type': Claim
      statement: the id of the product
      about: tables/central-superstore#col-product-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#central-superstore-product-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/central-superstore#col-sales
    '@type': Column
    name: Sales
    belongsToTable: tables/central-superstore
    sqlType: REAL
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: central_superstore.Sales
    evidence: [references/database-schema#central-superstore]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 4646
      nullCount: 0
      distinctCount: 1917
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '0.444', '@type': 'xsd:decimal'}
      maxValue: {'@value': '17499.95', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/central-superstore#col-sales-description
      '@type': Claim
      statement: the sales of the product
      about: tables/central-superstore#col-sales
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#central-superstore-sales]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/central-superstore#col-sales-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Sales is the monetary amount of the product sold in each order line, so summing over rows gives total sales.'
      about: tables/central-superstore#col-sales
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#central-superstore, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/central-superstore#col-quantity
    '@type': Column
    name: Quantity
    belongsToTable: tables/central-superstore
    sqlType: INTEGER
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: central_superstore.Quantity
    evidence: [references/database-schema#central-superstore]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 4646
      nullCount: 0
      distinctCount: 14
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 14
      frequentValue:
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 1134}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 1098}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 620}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 546}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 400}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 302}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 248}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 118}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 116}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 28}
      frequentValuesComplete: false
    claim:
    - '@id': tables/central-superstore#col-quantity-description
      '@type': Claim
      statement: the quantity of the product
      about: tables/central-superstore#col-quantity
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#central-superstore-quantity]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/central-superstore#col-quantity-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Quantity is the count of product units in each order line, so summing over rows gives total units sold.'
      about: tables/central-superstore#col-quantity
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#central-superstore, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/central-superstore#col-discount
    '@type': Column
    name: Discount
    belongsToTable: tables/central-superstore
    sqlType: REAL
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: central_superstore.Discount
    evidence: [references/database-schema#central-superstore]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 4646
      nullCount: 0
      distinctCount: 9
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '0.8', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '0.2', '@type': 'xsd:decimal'}, valueRowCount: 1668}
      - {'@type': ValueCount, storedValue: {'@value': '0.0', '@type': 'xsd:decimal'}, valueRowCount: 1656}
      - {'@type': ValueCount, storedValue: {'@value': '0.8', '@type': 'xsd:decimal'}, valueRowCount: 600}
      - {'@type': ValueCount, storedValue: {'@value': '0.3', '@type': 'xsd:decimal'}, valueRowCount: 294}
      - {'@type': ValueCount, storedValue: {'@value': '0.6', '@type': 'xsd:decimal'}, valueRowCount: 276}
      - {'@type': ValueCount, storedValue: {'@value': '0.32', '@type': 'xsd:decimal'}, valueRowCount: 54}
      - {'@type': ValueCount, storedValue: {'@value': '0.1', '@type': 'xsd:decimal'}, valueRowCount: 36}
      - {'@type': ValueCount, storedValue: {'@value': '0.5', '@type': 'xsd:decimal'}, valueRowCount: 36}
      - {'@type': ValueCount, storedValue: {'@value': '0.4', '@type': 'xsd:decimal'}, valueRowCount: 26}
      frequentValuesComplete: true
    claim:
    - '@id': tables/central-superstore#col-discount-description
      '@type': Claim
      statement: the discount of the product
      about: tables/central-superstore#col-discount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#central-superstore-discount]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/central-superstore#col-discount-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Discount is a rate or percentage applied per line, so summing it over rows is not meaningful.'
      about: tables/central-superstore#col-discount
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#central-superstore, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/central-superstore#col-profit
    '@type': Column
    name: Profit
    belongsToTable: tables/central-superstore
    sqlType: REAL
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: central_superstore.Profit
    evidence: [references/database-schema#central-superstore]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 4646
      nullCount: 0
      distinctCount: 2074
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '-3701.8928', '@type': 'xsd:decimal'}
      maxValue: {'@value': '8399.976', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/central-superstore#col-profit-description
      '@type': Claim
      statement: the profit that the company got by selling the product
      about: tables/central-superstore#col-profit
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#central-superstore-profit]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/central-superstore#col-profit-scale
      '@type': Claim
      statement: 'Scale: deficiency: if the value is negative'
      about: tables/central-superstore#col-profit
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#central-superstore-profit]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: 'deficiency: if the value is negative'
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/central-superstore#col-profit-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Profit is the monetary gain per order line, so summing over rows gives total profit.'
      about: tables/central-superstore#col-profit
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#central-superstore, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [Row ID]
foreignKey: [mappings/central-superstore-customer-id-region-to-people, mappings/central-superstore-product-id-region-to-product]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 4646
claim:
- '@id': tables/central-superstore#row-meaning
  '@type': Claim
  statement: A single row represents one line item of an order placed by a customer in the Central region, including the product sold, its sales, quantity, discount, and profit.
  about: tables/central-superstore
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#central-superstore, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/central-superstore#table-description
  '@type': Claim
  statement: This table contains order line items for the Central region, with each row detailing the order, customer, product, shipping, and financial metrics. It links to customer and product information through foreign keys on Customer ID and Product ID combined with Region.
  about: tables/central-superstore
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#central-superstore, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/central-superstore#conceptual-role
  '@type': Claim
  statement: 'One of the tables `central_superstore`, `east_superstore`, `south_superstore`, `west_superstore`, which have the same columns: their rows are of one class, *order line*. The four tables have identical columns and each row represents a line item of an order, differing only by region, so they are the same class split by region.'
  about: tables/central-superstore
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#central-superstore, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/central-superstore#gap-1
  '@type': KnowledgeGap
  label: Unit of Sales
  description: Which unit does the `Sales` column use in each of the four superstore tables?
  scope: scopes/snapshot-v1
  about: [tables/central-superstore#col-sales, tables/east-superstore#col-sales, tables/south-superstore#col-sales, tables/west-superstore#col-sales]
- '@id': tables/central-superstore#gap-2
  '@type': KnowledgeGap
  label: Unit of Profit
  description: Which unit does the `Profit` column use in each of the four superstore tables?
  scope: scopes/snapshot-v1
  about: [tables/central-superstore#col-profit, tables/east-superstore#col-profit, tables/south-superstore#col-profit, tables/west-superstore#col-profit]
- '@id': tables/central-superstore#gap-3
  '@type': KnowledgeGap
  label: Meaning of Discount values
  description: 'What does the numeric value in the `Discount` column represent in each of the four superstore tables: a percentage (e.g., 0.2 = 20%) or a fraction (e.g., 0.2 = 0.2%)?'
  scope: scopes/snapshot-v1
  about: [tables/central-superstore#col-discount, tables/east-superstore#col-discount, tables/south-superstore#col-discount, tables/west-superstore#col-discount]
- '@id': tables/central-superstore#gap-4
  '@type': KnowledgeGap
  label: Meaning of Quantity values
  description: 'What does the integer in the `Quantity` column count in each of the four superstore tables: individual units, packages, or another unit?'
  scope: scopes/snapshot-v1
  about: [tables/central-superstore#col-quantity, tables/east-superstore#col-quantity, tables/south-superstore#col-quantity, tables/west-superstore#col-quantity]
- '@id': tables/central-superstore#gap-5
  '@type': KnowledgeGap
  label: Business date among Order Date and Ship Date
  description: Which of `Order Date` and `Ship Date` is the business date to use for reporting in each of the four superstore tables?
  scope: scopes/snapshot-v1
  about: [tables/central-superstore#col-order-date, tables/central-superstore#col-ship-date, tables/east-superstore#col-order-date, tables/east-superstore#col-ship-date, tables/south-superstore#col-order-date, tables/south-superstore#col-ship-date, tables/west-superstore#col-order-date, tables/west-superstore#col-ship-date]
---

# Table `central_superstore`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one line item of an order placed by a customer in the Central region, including the product sold, its sales, quantity, discount, and profit.
- **table description** (candidate, hypothesized, model-proposal): This table contains order line items for the Central region, with each row detailing the order, customer, product, shipping, and financial metrics. It links to customer and product information through foreign keys on Customer ID and Product ID combined with Region.
- **conceptual role** (candidate, hypothesized, model-proposal): One of the tables `central_superstore`, `east_superstore`, `south_superstore`, `west_superstore`, which have the same columns: their rows are of one class, *order line*. The four tables have identical columns and each row represents a line item of an order, differing only by region, so they are the same class split by region.

Each row is one [order line](../concepts/order-line.md) (candidate): An order line is a line item of an order placed by a customer in a specific region, specifying the product, quantities, sales, discount, and profit for that item.

Rows: 4646.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `Row ID` | INTEGER | PK | 0 | 4646 | 1 | 4646 |  | the unique id for rows (accepted, documented, verbatim) |
| `Order ID` | TEXT |  | 0 | 2350 | CA-2011-100678 | US-2018-169502 | 3 most frequent of 2350 values, under 1% of the non-NULL rows: `CA-2013-105732` (10), `CA-2017-105732` (10), `US-2012-163433` (9) | the unique identifier for the order (accepted, documented, verbatim) |
| `Order Date` | DATE |  | 0 | 1264 | 2013-01-03 | 2018-12-30 |  | the date of the order (accepted, documented, verbatim) <br> Format: yyyy-mm-dd (accepted, documented, model-extraction, data check passed on all 4646 non-NULL values, 0 not matching) Quote: “value description: yyyy-mm-dd” |
| `Ship Date` | DATE |  | 0 | 1298 | 2013-01-07 | 2019-01-05 |  | the date of the shipment (accepted, documented, verbatim) <br> Format: yyyy-mm-dd (accepted, documented, model-extraction, data check passed on all 4646 non-NULL values, 0 not matching) Quote: “value description: yyyy-mm-dd” |
| `Ship Mode` | TEXT |  | 0 | 4 | First Class | Standard Class | all 4 values: `Standard Class` (2878), `Second Class` (930), `First Class` (598), `Same Day` (240) | the ship mode of the order (accepted, documented, verbatim) <br> Scale: Among three ship modes, First Class has the fastest delivery speed, followed by Second Class and the speed of the Standard Class is the slowest. (candidate, documented, model-extraction, data check not-possible) Quote: “Among three ship modes, First Class has the fastest delivery speed, followed by Second Class and the speed of the Standard Class is the slowest.” <br> documented codes: `First Class`; `Second Class`; `Standard Class` ([codes with quotes](../values/central-superstore-col-ship-mode.md)) |
| `Customer ID` | TEXT | FK | 0 | 629 | AA-10315 | ZD-21925 |  | the id of the customer (accepted, documented, verbatim) <br> refers to concept [customer](../concepts/customer.md): customer who placed the order line item (candidate); a customer is named by `people.Customer Name` |
| `Region` | TEXT | FK | 0 | 1 | Central | Central | the only value: `Central` (4646) | region of the customer's address (accepted, documented, verbatim) |
| `Product ID` | TEXT | FK | 0 | 1310 | FUR-BO-10000112 | TEC-PH-10004977 |  | the id of the product (accepted, documented, verbatim) <br> refers to concept [product](../concepts/product.md): product sold in the order line item (candidate); a product is named by `product.Product Name` |
| `Sales` | REAL |  | 0 | 1917 | 0.444 | 17499.95 |  | the sales of the product (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Sales is the monetary amount of the product sold in each order line, so summing over rows gives total sales. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Quantity` | INTEGER |  | 0 | 14 | 1 | 14 | 10 most frequent of 14 values, 99% of the non-NULL rows: `2` (1134), `3` (1098), `5` (620), `4` (546), `1` (400), `7` (302), `6` (248), `9` (118), `8` (116), `10` (28) | the quantity of the product (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Quantity is the count of product units in each order line, so summing over rows gives total units sold. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Discount` | REAL |  | 0 | 9 | 0.0 | 0.8 | all 9 values: `0.2` (1668), `0.0` (1656), `0.8` (600), `0.3` (294), `0.6` (276), `0.32` (54), `0.1` (36), `0.5` (36), `0.4` (26) | the discount of the product (accepted, documented, verbatim) <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Discount is a rate or percentage applied per line, so summing it over rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Profit` | REAL |  | 0 | 2074 | -3701.8928 | 8399.976 |  | the profit that the company got by selling the product (accepted, documented, verbatim) <br> Scale: deficiency: if the value is negative (candidate, documented, model-extraction, data check not-possible) Quote: “deficiency: if the value is negative” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Profit is the monetary gain per order line, so summing over rows gives total profit. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `Order Date`: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values. `Ship Date`: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.

## Relationships

- [central_superstore (Customer ID, Region) → people (Customer ID, Region)](../mappings/central-superstore-customer-id-region-to-people.md) (accepted, declared)
- [central_superstore (Product ID, Region) → product (Product ID, Region)](../mappings/central-superstore-product-id-region-to-product.md) (accepted, declared)

## Open questions

Raised by the builder model; the documentation does not answer them.

- Which unit does the `Sales` column use in each of the four superstore tables? Affects: central_superstore.Sales, east_superstore.Sales, south_superstore.Sales, west_superstore.Sales.
- Which unit does the `Profit` column use in each of the four superstore tables? Affects: central_superstore.Profit, east_superstore.Profit, south_superstore.Profit, west_superstore.Profit.
- What does the numeric value in the `Discount` column represent in each of the four superstore tables: a percentage (e.g., 0.2 = 20%) or a fraction (e.g., 0.2 = 0.2%)? Affects: central_superstore.Discount, east_superstore.Discount, south_superstore.Discount, west_superstore.Discount.
- What does the integer in the `Quantity` column count in each of the four superstore tables: individual units, packages, or another unit? Affects: central_superstore.Quantity, east_superstore.Quantity, south_superstore.Quantity, west_superstore.Quantity.
- Which of `Order Date` and `Ship Date` is the business date to use for reporting in each of the four superstore tables? Affects: central_superstore.Order Date, central_superstore.Ship Date, east_superstore.Order Date, east_superstore.Ship Date, south_superstore.Order Date, south_superstore.Ship Date, west_superstore.Order Date, west_superstore.Ship Date.

## Values and rules

- Values: [Codes of central_superstore.Ship Mode](../values/central-superstore-col-ship-mode.md)
- Rule: [negative profit deficiency](../rules/negative-profit-deficiency.md)
- Rule: [original price from sales and discount](../rules/original-price-from-sales-and-discount.md)
- Rule: [total cost of products](../rules/total-cost-of-products.md)
