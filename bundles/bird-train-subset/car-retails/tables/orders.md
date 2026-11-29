---
type: table
title: orders
description: SQLite table orders with 7 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset/car-retails/
'@id': tables/orders
'@type': Table
isPartOf: ./
page: tables/orders.md
generated: {'@id': activities/build-bird-train-subset-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://car-retails/orders
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/orders#col-ordernumber
    '@type': Column
    name: orderNumber
    belongsToTable: tables/orders
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: orders.orderNumber
    evidence: [references/database-schema#orders]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 326
      nullCount: 0
      distinctCount: 326
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 10100
      maxValue: 10425
    claim:
    - '@id': tables/orders#col-ordernumber-description
      '@type': Claim
      statement: unique order number
      about: tables/orders#col-ordernumber
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#orders-ordernumber]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/orders#col-orderdate
    '@type': Column
    name: orderDate
    belongsToTable: tables/orders
    sqlType: DATE
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:date
    label: orders.orderDate
    evidence: [references/database-schema#orders]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 326
      nullCount: 0
      distinctCount: 265
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '2003-01-06'
      maxValue: '2005-05-31'
      description: Stored as text in the date format YYYY-MM-DD; in the first 326 non-NULL values.
    claim:
    - '@id': tables/orders#col-orderdate-description
      '@type': Claim
      statement: The date the order was placed.
      about: tables/orders#col-orderdate
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#orders, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/orders#col-requireddate
    '@type': Column
    name: requiredDate
    belongsToTable: tables/orders
    sqlType: DATE
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:date
    label: orders.requiredDate
    evidence: [references/database-schema#orders]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 326
      nullCount: 0
      distinctCount: 264
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '2003-01-13'
      maxValue: '2005-06-11'
      description: Stored as text in the date format YYYY-MM-DD; in the first 326 non-NULL values.
    claim:
    - '@id': tables/orders#col-requireddate-description
      '@type': Claim
      statement: The date by which the order is required.
      about: tables/orders#col-requireddate
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#orders, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/orders#col-shippeddate
    '@type': Column
    name: shippedDate
    belongsToTable: tables/orders
    sqlType: DATE
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:date
    label: orders.shippedDate
    evidence: [references/database-schema#orders]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 326
      nullCount: 14
      distinctCount: 247
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '2003-01-10'
      maxValue: '2005-05-20'
      description: Stored as text in the date format YYYY-MM-DD; in the first 312 non-NULL values.
    claim:
    - '@id': tables/orders#col-shippeddate-description
      '@type': Claim
      statement: The date the order was shipped; null if not yet shipped.
      about: tables/orders#col-shippeddate
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#orders, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/orders#col-status
    '@type': Column
    name: status
    belongsToTable: tables/orders
    sqlType: TEXT
    position: 5
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: orders.status
    evidence: [references/database-schema#orders]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 326
      nullCount: 0
      distinctCount: 6
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Cancelled
      maxValue: Shipped
      frequentValue:
      - {'@type': ValueCount, storedValue: Shipped, valueRowCount: 303}
      - {'@type': ValueCount, storedValue: Cancelled, valueRowCount: 6}
      - {'@type': ValueCount, storedValue: In Process, valueRowCount: 6}
      - {'@type': ValueCount, storedValue: On Hold, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: Resolved, valueRowCount: 4}
      - {'@type': ValueCount, storedValue: Disputed, valueRowCount: 3}
      frequentValuesComplete: true
    claim:
    - '@id': tables/orders#col-status-description
      '@type': Claim
      statement: The current status of the order, such as Shipped, Cancelled, or In Process.
      about: tables/orders#col-status
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#orders, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/orders#col-comments
    '@type': Column
    name: comments
    belongsToTable: tables/orders
    sqlType: TEXT
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: orders.comments
    evidence: [references/database-schema#orders]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 326
      nullCount: 246
      distinctCount: 37
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: ' I need all the information I can get on our competitors.'
      maxValue: We need to keep in close contact with their Marketing VP. He is the decision maker for all their purchases.
    claim:
    - '@id': tables/orders#col-comments-description
      '@type': Claim
      statement: Optional free-text comments about the order.
      about: tables/orders#col-comments
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#orders, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/orders#col-customernumber
    '@type': Column
    name: customerNumber
    belongsToTable: tables/orders
    sqlType: INTEGER
    position: 7
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: orders.customerNumber
    evidence: [references/database-schema#orders]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 326
      nullCount: 0
      distinctCount: 98
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 103
      maxValue: 496
    claim:
    - '@id': tables/orders#col-customernumber-description
      '@type': Claim
      statement: The identifier of the customer who placed the order.
      about: tables/orders#col-customernumber
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#orders, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [orderNumber]
foreignKey: [mappings/orders-customernumber-to-customers]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 326
claim:
- '@id': tables/orders#row-meaning
  '@type': Claim
  statement: A single row represents one customer order, identified by a unique order number.
  about: tables/orders
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#orders, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/orders#table-description
  '@type': Claim
  statement: The table records customer orders, including order dates, required and shipped dates, status, optional comments, and the customer who placed the order. It links to the customers table via customerNumber.
  about: tables/orders
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#orders, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/orders#gap-7
  '@type': KnowledgeGap
  label: Which date is the business date of an order
  description: Which of `orders.orderDate`, `orders.requiredDate`, and `orders.shippedDate` is the business date of an order?
  scope: scopes/snapshot-v1
  about: [tables/orders#col-orderdate, tables/orders#col-requireddate, tables/orders#col-shippeddate]
---

# Table `orders`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one customer order, identified by a unique order number.
- **table description** (candidate, hypothesized, model-proposal): The table records customer orders, including order dates, required and shipped dates, status, optional comments, and the customer who placed the order. It links to the customers table via customerNumber.

Each row is one [order](../concepts/order.md) (candidate): A customer order, identified by a unique order number.

Rows: 326.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `orderNumber` | INTEGER | PK | 0 | 326 | 10100 | 10425 |  | unique order number (accepted, documented, verbatim) |
| `orderDate` | DATE |  | 0 | 265 | 2003-01-06 | 2005-05-31 |  | The date the order was placed. (candidate, hypothesized, model-proposal) |
| `requiredDate` | DATE |  | 0 | 264 | 2003-01-13 | 2005-06-11 |  | The date by which the order is required. (candidate, hypothesized, model-proposal) |
| `shippedDate` | DATE |  | 14 | 247 | 2003-01-10 | 2005-05-20 |  | The date the order was shipped; null if not yet shipped. (candidate, hypothesized, model-proposal) |
| `status` | TEXT |  | 0 | 6 | Cancelled | Shipped | all 6 values: `Shipped` (303), `Cancelled` (6), `In Process` (6), `On Hold` (4), `Resolved` (4), `Disputed` (3) | The current status of the order, such as Shipped, Cancelled, or In Process. (candidate, hypothesized, model-proposal) |
| `comments` | TEXT |  | 246 | 37 |  I need all the information I can get on… | We need to keep in close contact with th… |  | Optional free-text comments about the order. (candidate, hypothesized, model-proposal) |
| `customerNumber` | INTEGER | FK | 0 | 98 | 103 | 496 |  | The identifier of the customer who placed the order. (candidate, hypothesized, model-proposal) <br> refers to concept [customer](../concepts/customer.md): customer who placed the order (candidate); a customer is named by `customers.customerName` |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `orderDate`: Stored as text in the date format YYYY-MM-DD; in the first 326 non-NULL values. `requiredDate`: Stored as text in the date format YYYY-MM-DD; in the first 326 non-NULL values. `shippedDate`: Stored as text in the date format YYYY-MM-DD; in the first 312 non-NULL values.

## Relationships

- [orderdetails.orderNumber → orders.orderNumber](../mappings/orderdetails-ordernumber-to-orders.md) (accepted, declared): *order* (inverse *order line items*), the `orders` row is the order to which the line item belongs ([order](../concepts/order.md))
- [orders.customerNumber → customers.customerNumber](../mappings/orders-customernumber-to-customers.md) (accepted, declared): *customer* (inverse *orders*), the `customers` row is the customer who placed the order ([customer](../concepts/customer.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`orderdetails`](../tables/orderdetails.md) to [`products`](../tables/products.md); `orderdetails` rows per `orders` row that has any (`orderdetails.orderNumber`: 9.2 on average).

## Open questions

Raised by the builder model; the documentation does not answer them.

- Which of `orders.orderDate`, `orders.requiredDate`, and `orders.shippedDate` is the business date of an order? Affects: orders.orderDate, orders.requiredDate, orders.shippedDate.
