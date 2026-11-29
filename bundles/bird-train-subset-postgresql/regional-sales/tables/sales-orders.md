---
type: table
title: sales orders
description: PostgreSQL table sales orders with 16 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/regional-sales/
'@id': tables/sales-orders
'@type': Table
isPartOf: ./
page: tables/sales-orders.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://regional-sales/sales orders
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/sales-orders#col-ordernumber
    '@type': Column
    name: ordernumber
    belongsToTable: tables/sales-orders
    sqlType: text
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: sales orders.ordernumber
    evidence: [references/database-schema#sales-orders]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7991
      nullCount: 0
      distinctCount: 7991
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: SO - 0001000
      maxValue: SO - 000999
    claim:
    - '@id': tables/sales-orders#col-ordernumber-description
      '@type': Claim
      statement: the unique number identifying the order
      about: tables/sales-orders#col-ordernumber
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sales-orders-ordernumber]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sales-orders#col-sales-channel
    '@type': Column
    name: Sales Channel
    belongsToTable: tables/sales-orders
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: sales orders.Sales Channel
    evidence: [references/database-schema#sales-orders]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7991
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Distributor
      maxValue: Wholesale
      frequentValue:
      - {'@type': ValueCount, storedValue: In-Store, valueRowCount: 3298}
      - {'@type': ValueCount, storedValue: Online, valueRowCount: 2425}
      - {'@type': ValueCount, storedValue: Distributor, valueRowCount: 1375}
      - {'@type': ValueCount, storedValue: Wholesale, valueRowCount: 893}
      frequentValuesComplete: true
    claim:
    - '@id': tables/sales-orders#col-sales-channel-description
      '@type': Claim
      statement: The channel through which the sale was made, with possible values including In-Store, Online, Distributor, and Wholesale.
      about: tables/sales-orders#col-sales-channel
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sales-orders-sales-channel]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: 'In-Store

        • Online

        • Distributor

        • Wholesale'
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sales-orders#col-warehousecode
    '@type': Column
    name: warehousecode
    belongsToTable: tables/sales-orders
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: sales orders.warehousecode
    evidence: [references/database-schema#sales-orders]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7991
      nullCount: 0
      distinctCount: 6
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: WARE-MKL1006
      maxValue: WARE-XYS1001
      frequentValue:
      - {'@type': ValueCount, storedValue: WARE-NMK1003, valueRowCount: 2505}
      - {'@type': ValueCount, storedValue: WARE-PUJ1005, valueRowCount: 1451}
      - {'@type': ValueCount, storedValue: WARE-UHY1004, valueRowCount: 1265}
      - {'@type': ValueCount, storedValue: WARE-XYS1001, valueRowCount: 1222}
      - {'@type': ValueCount, storedValue: WARE-MKL1006, valueRowCount: 857}
      - {'@type': ValueCount, storedValue: WARE-NBV1002, valueRowCount: 691}
      frequentValuesComplete: true
    claim:
    - '@id': tables/sales-orders#col-warehousecode-description
      '@type': Claim
      statement: A code identifying the warehouse from which the product is shipped; same code indicates same warehouse.
      about: tables/sales-orders#col-warehousecode
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sales-orders-warehousecode]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: if the warehouse code is the same, it means this product is shipped from the same ware house
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sales-orders#col-procureddate
    '@type': Column
    name: procureddate
    belongsToTable: tables/sales-orders
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: sales orders.procureddate
    evidence: [references/database-schema#sales-orders]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7991
      nullCount: 0
      distinctCount: 11
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 10/27/18
      maxValue: 9/26/20
      description: Stored as text in the date format M/D/YY; in the first 1000 non-NULL values.
      frequentValue:
      - {'@type': ValueCount, storedValue: 6/18/20, valueRowCount: 865}
      - {'@type': ValueCount, storedValue: 12/1/19, valueRowCount: 856}
      - {'@type': ValueCount, storedValue: 3/10/20, valueRowCount: 854}
      - {'@type': ValueCount, storedValue: 10/27/18, valueRowCount: 853}
      - {'@type': ValueCount, storedValue: 2/4/19, valueRowCount: 843}
      - {'@type': ValueCount, storedValue: 7/19/18, valueRowCount: 843}
      - {'@type': ValueCount, storedValue: 8/23/19, valueRowCount: 835}
      - {'@type': ValueCount, storedValue: 4/10/18, valueRowCount: 825}
      - {'@type': ValueCount, storedValue: 5/15/19, valueRowCount: 808}
      - {'@type': ValueCount, storedValue: 9/26/20, valueRowCount: 299}
      frequentValuesComplete: false
    claim:
    - '@id': tables/sales-orders#col-procureddate-description
      '@type': Claim
      statement: The date the product was procured, formatted as month/day/year with two-digit year (e.g., 17 means 2017).
      about: tables/sales-orders#col-procureddate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sales-orders-procureddate]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: 'date: month/date/year, 17--> 2017'
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/sales-orders#col-procureddate-format
      '@type': Claim
      statement: 'Format: month/date/year'
      about: tables/sales-orders#col-procureddate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sales-orders-procureddate]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: 'date: month/date/year, 17--> 2017'
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sales-orders#col-orderdate
    '@type': Column
    name: orderdate
    belongsToTable: tables/sales-orders
    sqlType: text
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: sales orders.orderdate
    evidence: [references/database-schema#sales-orders]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7991
      nullCount: 0
      distinctCount: 945
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 10/10/18
      maxValue: 9/9/20
      description: Stored as text in the date format M/D/YY; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/sales-orders#col-orderdate-description
      '@type': Claim
      statement: The date the order was placed.
      about: tables/sales-orders#col-orderdate
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#sales-orders, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/sales-orders#col-shipdate
    '@type': Column
    name: shipdate
    belongsToTable: tables/sales-orders
    sqlType: text
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: sales orders.shipdate
    evidence: [references/database-schema#sales-orders]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7991
      nullCount: 0
      distinctCount: 966
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 10/10/18
      maxValue: 9/9/20
      description: Stored as text in the date format M/D/YY; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/sales-orders#col-shipdate-description
      '@type': Claim
      statement: The date the order was shipped.
      about: tables/sales-orders#col-shipdate
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#sales-orders, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/sales-orders#col-deliverydate
    '@type': Column
    name: deliverydate
    belongsToTable: tables/sales-orders
    sqlType: text
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: sales orders.deliverydate
    evidence: [references/database-schema#sales-orders]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7991
      nullCount: 0
      distinctCount: 966
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 10/10/18
      maxValue: 9/9/20
      description: Stored as text in the date format M/D/YY; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/sales-orders#col-deliverydate-description
      '@type': Claim
      statement: The date the order was delivered; a smaller difference between DeliveryDate and OrderDate indicates faster delivery.
      about: tables/sales-orders#col-deliverydate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sales-orders-deliverydate]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: the difference "DeliveryDate - OrderDate" is smaller, it means faster delivery
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/sales-orders#col-deliverydate-scale
      '@type': Claim
      statement: 'Scale: the difference "DeliveryDate - OrderDate" is smaller, it means faster delivery'
      about: tables/sales-orders#col-deliverydate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sales-orders-deliverydate]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: the difference "DeliveryDate - OrderDate" is smaller, it means faster delivery
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sales-orders#col-currencycode
    '@type': Column
    name: currencycode
    belongsToTable: tables/sales-orders
    sqlType: text
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: sales orders.currencycode
    evidence: [references/database-schema#sales-orders]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7991
      nullCount: 0
      distinctCount: 1
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: USD
      maxValue: USD
      frequentValue:
      - {'@type': ValueCount, storedValue: USD, valueRowCount: 7991}
      frequentValuesComplete: true
    claim:
    - '@id': tables/sales-orders#col-currencycode-description
      '@type': Claim
      statement: The currency code for the order, which is USD.
      about: tables/sales-orders#col-currencycode
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sales-orders-currencycode]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: USD
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/sales-orders#col-salesteamid
    '@type': Column
    name: _salesteamid
    belongsToTable: tables/sales-orders
    sqlType: bigint
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: sales orders._salesteamid
    evidence: [references/database-schema#sales-orders]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7991
      nullCount: 0
      distinctCount: 28
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 28
    claim:
    - '@id': tables/sales-orders#col-salesteamid-description
      '@type': Claim
      statement: Identifier for the sales team associated with the order.
      about: tables/sales-orders#col-salesteamid
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#sales-orders, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/sales-orders#col-customerid
    '@type': Column
    name: _customerid
    belongsToTable: tables/sales-orders
    sqlType: bigint
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: sales orders._customerid
    evidence: [references/database-schema#sales-orders]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7991
      nullCount: 0
      distinctCount: 50
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 50
    claim:
    - '@id': tables/sales-orders#col-customerid-description
      '@type': Claim
      statement: Identifier for the customer who placed the order.
      about: tables/sales-orders#col-customerid
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#sales-orders, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/sales-orders#col-storeid
    '@type': Column
    name: _storeid
    belongsToTable: tables/sales-orders
    sqlType: bigint
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: sales orders._storeid
    evidence: [references/database-schema#sales-orders]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7991
      nullCount: 0
      distinctCount: 367
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 367
    claim:
    - '@id': tables/sales-orders#col-storeid-description
      '@type': Claim
      statement: Identifier for the store associated with the order.
      about: tables/sales-orders#col-storeid
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#sales-orders, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/sales-orders#col-productid
    '@type': Column
    name: _productid
    belongsToTable: tables/sales-orders
    sqlType: bigint
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: sales orders._productid
    evidence: [references/database-schema#sales-orders]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7991
      nullCount: 0
      distinctCount: 47
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 47
    claim:
    - '@id': tables/sales-orders#col-productid-description
      '@type': Claim
      statement: Identifier for the product ordered.
      about: tables/sales-orders#col-productid
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#sales-orders, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/sales-orders#col-order-quantity
    '@type': Column
    name: Order Quantity
    belongsToTable: tables/sales-orders
    sqlType: bigint
    position: 13
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: sales orders.Order Quantity
    evidence: [references/database-schema#sales-orders]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7991
      nullCount: 0
      distinctCount: 8
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 8
      frequentValue:
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 1068}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 1014}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 1014}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 1009}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 996}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 977}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 962}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 951}
      frequentValuesComplete: true
    claim:
    - '@id': tables/sales-orders#col-order-quantity-description
      '@type': Claim
      statement: The quantity of the product ordered, with higher values indicating a larger order or greater customer need.
      about: tables/sales-orders#col-order-quantity
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sales-orders-order-quantity]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: higher means order quantity is higher or customer needs more
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/sales-orders#col-order-quantity-scale
      '@type': Claim
      statement: 'Scale: higher means order quantity is higher or customer needs more'
      about: tables/sales-orders#col-order-quantity
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sales-orders-order-quantity]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: higher means order quantity is higher or customer needs more
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The record claims a scale for Order Quantity, but the passage only says ''higher means order quantity is higher or customer needs more'', which does not define a scale or range.'}
    - '@id': tables/sales-orders#col-order-quantity-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Order Quantity is the number of units of the product ordered on each order line, so summing over rows gives the total quantity ordered.'
      about: tables/sales-orders#col-order-quantity
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#sales-orders, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/sales-orders#col-discount-applied
    '@type': Column
    name: Discount Applied
    belongsToTable: tables/sales-orders
    sqlType: real
    position: 14
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: sales orders.Discount Applied
    evidence: [references/database-schema#sales-orders]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7991
      nullCount: 0
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.05', '@type': 'xsd:decimal'}
      maxValue: {'@value': '0.4', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '0.05', '@type': 'xsd:decimal'}, valueRowCount: 2348}
      - {'@type': ValueCount, storedValue: {'@value': '0.075', '@type': 'xsd:decimal'}, valueRowCount: 2005}
      - {'@type': ValueCount, storedValue: {'@value': '0.1', '@type': 'xsd:decimal'}, valueRowCount: 1346}
      - {'@type': ValueCount, storedValue: {'@value': '0.15', '@type': 'xsd:decimal'}, valueRowCount: 959}
      - {'@type': ValueCount, storedValue: {'@value': '0.2', '@type': 'xsd:decimal'}, valueRowCount: 666}
      - {'@type': ValueCount, storedValue: {'@value': '0.4', '@type': 'xsd:decimal'}, valueRowCount: 346}
      - {'@type': ValueCount, storedValue: {'@value': '0.3', '@type': 'xsd:decimal'}, valueRowCount: 321}
      frequentValuesComplete: true
    claim:
    - '@id': tables/sales-orders#col-discount-applied-description
      '@type': Claim
      statement: The discount applied to the order, expressed as a decimal (e.g., 0.2 means 20% discount).
      about: tables/sales-orders#col-discount-applied
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sales-orders-discount-applied]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: '0.2: 20% discount'
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/sales-orders#col-discount-applied-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Discount Applied is a rate expressed as a decimal, so summing it over rows is not meaningful.'
      about: tables/sales-orders#col-discount-applied
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#sales-orders, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/sales-orders#col-unit-price
    '@type': Column
    name: Unit Price
    belongsToTable: tables/sales-orders
    sqlType: text
    position: 15
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: sales orders.Unit Price
    evidence: [references/database-schema#sales-orders]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7991
      nullCount: 0
      distinctCount: 664
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1,005.00
      maxValue: '998.30'
      description: 'Stored as text: number stored as text with '','' as thousands separator; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/sales-orders#col-unit-price-description
      '@type': Claim
      statement: The price per unit of the product.
      about: tables/sales-orders#col-unit-price
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#sales-orders, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/sales-orders#col-unit-cost
    '@type': Column
    name: Unit Cost
    belongsToTable: tables/sales-orders
    sqlType: text
    position: 16
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: sales orders.Unit Cost
    evidence: [references/database-schema#sales-orders]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 7991
      nullCount: 0
      distinctCount: 5252
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1,001.18
      maxValue: '999.91'
      description: 'Stored as text: number stored as text with '','' as thousands separator; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/sales-orders#col-unit-cost-description
      '@type': Claim
      statement: The cost per unit of the product; net profit can be calculated as Unit Price minus Unit Cost.
      about: tables/sales-orders#col-unit-cost
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#sales-orders-unit-cost]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: net profit = Unit Price - Unit Cost
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [ordernumber]
foreignKey: [mappings/sales-orders-customerid-to-customers, mappings/sales-orders-productid-to-products, mappings/sales-orders-salesteamid-to-sales-team, mappings/sales-orders-storeid-to-store-locations]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 7991
claim:
- '@id': tables/sales-orders#row-meaning
  '@type': Claim
  statement: Each row represents a single sales order for a product, including the order number, sales channel, warehouse, dates, currency, and references to the sales team, customer, store, and product, along with quantity, discount, unit price, and unit cost.
  about: tables/sales-orders
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#sales-orders, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/sales-orders#table-description
  '@type': Claim
  statement: The Sales Orders table records individual sales transactions, linking each order to a sales team, customer, store, and product. It captures the order's lifecycle dates (procurement, order, ship, delivery), the sales channel, warehouse, currency, and financial details such as quantity, discount, unit price, and unit cost. The table appears to be the central fact table for sales analysis.
  about: tables/sales-orders
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#sales-orders, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/sales-orders#gap-1
  '@type': KnowledgeGap
  label: Unit of Discount Applied
  description: Which unit does `sales orders.Discount Applied` use?
  scope: scopes/snapshot-v1
  about: [tables/sales-orders#col-discount-applied]
- '@id': tables/sales-orders#gap-2
  '@type': KnowledgeGap
  label: Unit of Unit Price
  description: Which currency does `sales orders.Unit Price` use?
  scope: scopes/snapshot-v1
  about: [tables/sales-orders#col-unit-price]
- '@id': tables/sales-orders#gap-3
  '@type': KnowledgeGap
  label: Meaning of WarehouseCode
  description: What does each value of `sales orders.warehousecode` stand for?
  scope: scopes/snapshot-v1
  about: [tables/sales-orders#col-warehousecode]
- '@id': tables/sales-orders#gap-6
  '@type': KnowledgeGap
  label: Business date among order dates
  description: Which of `procureddate`, `orderdate`, `shipdate`, and `deliverydate` is the business date of a sales order?
  scope: scopes/snapshot-v1
  about: [tables/sales-orders#col-procureddate, tables/sales-orders#col-orderdate, tables/sales-orders#col-shipdate, tables/sales-orders#col-deliverydate]
---

# Table `sales orders`

- **row meaning** (candidate, hypothesized, model-proposal): Each row represents a single sales order for a product, including the order number, sales channel, warehouse, dates, currency, and references to the sales team, customer, store, and product, along with quantity, discount, unit price, and unit cost.
- **table description** (candidate, hypothesized, model-proposal): The Sales Orders table records individual sales transactions, linking each order to a sales team, customer, store, and product. It captures the order's lifecycle dates (procurement, order, ship, delivery), the sales channel, warehouse, currency, and financial details such as quantity, discount, unit price, and unit cost. The table appears to be the central fact table for sales analysis.

Each row is one [sales order](../concepts/sales-order.md) (candidate): A sales order is a request to sell a product to a customer, recording the order number, dates, channel, warehouse, currency, references to sales team, customer, store, and product, and the quantity, discount, unit price, and unit cost.

Rows: 7991.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `ordernumber` | text | PK | 0 | 7991 | SO - 0001000 | SO - 000999 |  | the unique number identifying the order (accepted, documented, verbatim) |
| `Sales Channel` | text |  | 0 | 4 | Distributor | Wholesale | all 4 values: `In-Store` (3298), `Online` (2425), `Distributor` (1375), `Wholesale` (893) | The channel through which the sale was made, with possible values including In-Store, Online, Distributor, and Wholesale. (candidate, documented, model-extraction, data check not-possible) Quote: “In-Store • Online • Distributor • Wholesale” <br> documented codes: `In-Store`; `Online`; `Distributor`; `Wholesale` ([codes with quotes](../values/sales-orders-col-sales-channel.md)) |
| `warehousecode` | text |  | 0 | 6 | WARE-MKL1006 | WARE-XYS1001 | all 6 values: `WARE-NMK1003` (2505), `WARE-PUJ1005` (1451), `WARE-UHY1004` (1265), `WARE-XYS1001` (1222), `WARE-MKL1006` (857), `WARE-NBV1002` (691) | A code identifying the warehouse from which the product is shipped; same code indicates same warehouse. (candidate, documented, model-extraction, data check not-possible) Quote: “if the warehouse code is the same, it means this product is shipped from the same ware house” |
| `procureddate` | text |  | 0 | 11 | 10/27/18 | 9/26/20 | 10 most frequent of 11 values, 98% of the non-NULL rows: `6/18/20` (865), `12/1/19` (856), `3/10/20` (854), `10/27/18` (853), `2/4/19` (843), `7/19/18` (843), `8/23/19` (835), `4/10/18` (825), `5/15/19` (808), `9/26/20` (299) | The date the product was procured, formatted as month/day/year with two-digit year (e.g., 17 means 2017). (candidate, documented, model-extraction, data check not-possible) Quote: “date: month/date/year, 17--> 2017” <br> Format: month/date/year (candidate, documented, model-extraction, data check not-possible) Quote: “date: month/date/year, 17--> 2017” |
| `orderdate` | text |  | 0 | 945 | 10/10/18 | 9/9/20 |  | The date the order was placed. (candidate, hypothesized, model-proposal) |
| `shipdate` | text |  | 0 | 966 | 10/10/18 | 9/9/20 |  | The date the order was shipped. (candidate, hypothesized, model-proposal) |
| `deliverydate` | text |  | 0 | 966 | 10/10/18 | 9/9/20 |  | The date the order was delivered; a smaller difference between DeliveryDate and OrderDate indicates faster delivery. (candidate, documented, model-extraction, data check not-possible) Quote: “the difference "DeliveryDate - OrderDate" is smaller, it means faster delivery” <br> Scale: the difference "DeliveryDate - OrderDate" is smaller, it means faster delivery (candidate, documented, model-extraction, data check not-possible) Quote: “the difference "DeliveryDate - OrderDate" is smaller, it means faster delivery” |
| `currencycode` | text |  | 0 | 1 | USD | USD | the only value: `USD` (7991) | The currency code for the order, which is USD. (candidate, documented, model-extraction, data check not-possible) Quote: “USD” <br> documented codes: `USD` ([codes with quotes](../values/sales-orders-col-currencycode.md)) |
| `_salesteamid` | bigint | FK | 0 | 28 | 1 | 28 |  | Identifier for the sales team associated with the order. (candidate, hypothesized, model-proposal) <br> refers to concept [sales team](../concepts/sales-team.md): sales team associated with the order (candidate); a sales team is named by `sales team.Sales Team` |
| `_customerid` | bigint | FK | 0 | 50 | 1 | 50 |  | Identifier for the customer who placed the order. (candidate, hypothesized, model-proposal) <br> refers to concept [customer](../concepts/customer.md): customer who placed the order (candidate); a customer is named by `customers.Customer Names` |
| `_storeid` | bigint | FK | 0 | 367 | 1 | 367 |  | Identifier for the store associated with the order. (candidate, hypothesized, model-proposal) <br> refers to concept [store location](../concepts/store-location.md): store associated with the order (candidate) |
| `_productid` | bigint | FK | 0 | 47 | 1 | 47 |  | Identifier for the product ordered. (candidate, hypothesized, model-proposal) <br> refers to concept [product](../concepts/product.md): product ordered in the sales order (candidate); a product is named by `products.Product Name` |
| `Order Quantity` | bigint |  | 0 | 8 | 1 | 8 | all 8 values: `8` (1068), `1` (1014), `3` (1014), `7` (1009), `4` (996), `5` (977), `2` (962), `6` (951) | The quantity of the product ordered, with higher values indicating a larger order or greater customer need. (candidate, documented, model-extraction, data check not-possible) Quote: “higher means order quantity is higher or customer needs more” <br> Scale: higher means order quantity is higher or customer needs more (candidate, documented, model-extraction, data check not-possible) Quote: “higher means order quantity is higher or customer needs more” Note: Critic: The record claims a scale for Order Quantity, but the passage only says 'higher means order quantity is higher or customer needs more', which does not define a scale or range. <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Order Quantity is the number of units of the product ordered on each order line, so summing over rows gives the total quantity ordered. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Discount Applied` | real |  | 0 | 7 | 0.05 | 0.4 | all 7 values: `0.05` (2348), `0.075` (2005), `0.1` (1346), `0.15` (959), `0.2` (666), `0.4` (346), `0.3` (321) | The discount applied to the order, expressed as a decimal (e.g., 0.2 means 20% discount). (candidate, documented, model-extraction, data check not-possible) Quote: “0.2: 20% discount” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. Discount Applied is a rate expressed as a decimal, so summing it over rows is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) <br> documented codes: `0.2` = 20% discount ([codes with quotes](../values/sales-orders-col-discount-applied.md)) |
| `Unit Price` | text |  | 0 | 664 | 1,005.00 (as text) | 998.30 (as text) |  | The price per unit of the product. (candidate, hypothesized, model-proposal) |
| `Unit Cost` | text |  | 0 | 5252 | 1,001.18 (as text) | 999.91 (as text) |  | The cost per unit of the product; net profit can be calculated as Unit Price minus Unit Cost. (candidate, documented, model-extraction, data check not-possible) Quote: “net profit = Unit Price - Unit Cost” |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `procureddate`: Stored as text in the date format M/D/YY; in the first 1000 non-NULL values. `orderdate`: Stored as text in the date format M/D/YY; in the first 1000 non-NULL values. `shipdate`: Stored as text in the date format M/D/YY; in the first 1000 non-NULL values. `deliverydate`: Stored as text in the date format M/D/YY; in the first 1000 non-NULL values. `Unit Price`: Stored as text: number stored as text with ',' as thousands separator; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`). `Unit Cost`: Stored as text: number stored as text with ',' as thousands separator; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).

## Relationships

- [sales orders._customerid → customers.customerid](../mappings/sales-orders-customerid-to-customers.md) (accepted, declared): *customer* (inverse *orders*), the `customers` row is the customer who placed the order ([customer](../concepts/customer.md))
- [sales orders._productid → products.productid](../mappings/sales-orders-productid-to-products.md) (accepted, declared): *product* (inverse *orders*), the `products` row is the product ordered in the sales order ([product](../concepts/product.md))
- [sales orders._salesteamid → sales team.salesteamid](../mappings/sales-orders-salesteamid-to-sales-team.md) (accepted, declared): *sales team* (inverse *orders*), the `sales team` row is the sales team associated with the order ([sales team](../concepts/sales-team.md))
- [sales orders._storeid → store locations.storeid](../mappings/sales-orders-storeid-to-store-locations.md) (accepted, declared): *store* (inverse *orders*), the `store locations` row is the store associated with the order ([store location](../concepts/store-location.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- Which unit does `sales orders.Discount Applied` use? Affects: sales orders.Discount Applied.
- Which currency does `sales orders.Unit Price` use? Affects: sales orders.Unit Price.
- What does each value of `sales orders.warehousecode` stand for? Affects: sales orders.warehousecode.
- Which of `procureddate`, `orderdate`, `shipdate`, and `deliverydate` is the business date of a sales order? Affects: sales orders.procureddate, sales orders.orderdate, sales orders.shipdate, sales orders.deliverydate.

## Values and rules

- Values: [Codes of sales orders.currencycode](../values/sales-orders-col-currencycode.md)
- Values: [Codes of sales orders.Discount Applied](../values/sales-orders-col-discount-applied.md)
- Values: [Codes of sales orders.Sales Channel](../values/sales-orders-col-sales-channel.md)
- Rule: [net profit](../rules/net-profit.md)
- Rule: [Order quantity range 1-8](../rules/order-quantity-range-1-8.md)
- Rule: [ProcuredDate year interpretation](../rules/procureddate-year-interpretation.md)
