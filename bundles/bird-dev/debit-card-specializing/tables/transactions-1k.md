---
type: table
title: transactions_1k
description: SQLite table transactions_1k with 9 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/debit-card-specializing/
'@id': tables/transactions-1k
'@type': Table
isPartOf: ./
page: tables/transactions-1k.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://debit-card-specializing/transactions_1k
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/transactions-1k#col-transactionid
    '@type': Column
    name: TransactionID
    belongsToTable: tables/transactions-1k
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: false
    datatype: xsd:integer
    label: transactions_1k.TransactionID
    evidence: [references/database-schema#transactions-1k]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1000
      nullCount: 0
      distinctCount: 1000
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 1000
    claim:
    - '@id': tables/transactions-1k#col-transactionid-description
      '@type': Claim
      statement: A unique identifier for each transaction, serving as the primary key.
      about: tables/transactions-1k#col-transactionid
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#transactions-1k, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/transactions-1k#col-date
    '@type': Column
    name: Date
    belongsToTable: tables/transactions-1k
    sqlType: DATE
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:date
    label: transactions_1k.Date
    evidence: [references/database-schema#transactions-1k]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1000
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '2012-08-23'
      maxValue: '2012-08-26'
      description: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.
      frequentValue:
      - {'@type': ValueCount, storedValue: '2012-08-24', valueRowCount: 492}
      - {'@type': ValueCount, storedValue: '2012-08-25', valueRowCount: 425}
      - {'@type': ValueCount, storedValue: '2012-08-26', valueRowCount: 73}
      - {'@type': ValueCount, storedValue: '2012-08-23', valueRowCount: 10}
      frequentValuesComplete: true
    claim:
    - '@id': tables/transactions-1k#col-date-description
      '@type': Claim
      statement: The calendar date on which the transaction occurred.
      about: tables/transactions-1k#col-date
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#transactions-1k, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/transactions-1k#col-time
    '@type': Column
    name: Time
    belongsToTable: tables/transactions-1k
    sqlType: TEXT
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: transactions_1k.Time
    evidence: [references/database-schema#transactions-1k]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1000
      nullCount: 0
      distinctCount: 599
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 00:07:00
      maxValue: '23:20:00'
      description: 'Stored as text in 1 form (of 1000 non-NULL rows): like `08:57:00` (1000 rows). Min and Max compare these values as text, not by size.'
    claim:
    - '@id': tables/transactions-1k#col-time-description
      '@type': Claim
      statement: The time of day at which the transaction occurred, stored as text.
      about: tables/transactions-1k#col-time
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#transactions-1k, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/transactions-1k#col-customerid
    '@type': Column
    name: CustomerID
    belongsToTable: tables/transactions-1k
    sqlType: INTEGER
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: transactions_1k.CustomerID
    evidence: [references/database-schema#transactions-1k]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1000
      nullCount: 0
      distinctCount: 517
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 96
      maxValue: 49838
    claim:
    - '@id': tables/transactions-1k#col-customerid-description
      '@type': Claim
      statement: An identifier for the customer who made the transaction.
      about: tables/transactions-1k#col-customerid
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#transactions-1k, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/transactions-1k#col-cardid
    '@type': Column
    name: CardID
    belongsToTable: tables/transactions-1k
    sqlType: INTEGER
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: transactions_1k.CardID
    evidence: [references/database-schema#transactions-1k]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1000
      nullCount: 0
      distinctCount: 902
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 26228
      maxValue: 775970
    claim:
    - '@id': tables/transactions-1k#col-cardid-description
      '@type': Claim
      statement: An identifier for the card used in the transaction.
      about: tables/transactions-1k#col-cardid
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#transactions-1k, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/transactions-1k#col-gasstationid
    '@type': Column
    name: GasStationID
    belongsToTable: tables/transactions-1k
    sqlType: INTEGER
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: transactions_1k.GasStationID
    evidence: [references/database-schema#transactions-1k]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1000
      nullCount: 0
      distinctCount: 437
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 48
      maxValue: 5481
    claim:
    - '@id': tables/transactions-1k#col-gasstationid-description
      '@type': Claim
      statement: An identifier for the gas station where the transaction took place.
      about: tables/transactions-1k#col-gasstationid
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#transactions-1k, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/transactions-1k#col-productid
    '@type': Column
    name: ProductID
    belongsToTable: tables/transactions-1k
    sqlType: INTEGER
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: transactions_1k.ProductID
    evidence: [references/database-schema#transactions-1k]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1000
      nullCount: 0
      distinctCount: 28
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 2
      maxValue: 352
    claim:
    - '@id': tables/transactions-1k#col-productid-description
      '@type': Claim
      statement: An identifier for the product purchased in the transaction.
      about: tables/transactions-1k#col-productid
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#transactions-1k, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/transactions-1k#col-amount
    '@type': Column
    name: Amount
    belongsToTable: tables/transactions-1k
    sqlType: INTEGER
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: transactions_1k.Amount
    evidence: [references/database-schema#transactions-1k]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1000
      nullCount: 0
      distinctCount: 83
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 264
    claim:
    - '@id': tables/transactions-1k#col-amount-description
      '@type': Claim
      statement: The quantity of the product purchased in the transaction.
      about: tables/transactions-1k#col-amount
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#transactions-1k, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/transactions-1k#col-amount-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Amount is the quantity of product purchased in each transaction, so summing over rows gives the total quantity purchased.'
      about: tables/transactions-1k#col-amount
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#transactions-1k, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/transactions-1k#col-price
    '@type': Column
    name: Price
    belongsToTable: tables/transactions-1k
    sqlType: REAL
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: transactions_1k.Price
    evidence: [references/database-schema#transactions-1k]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1000
      nullCount: 0
      distinctCount: 930
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '1.76', '@type': 'xsd:decimal'}
      maxValue: {'@value': '5762.49', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/transactions-1k#col-price-description
      '@type': Claim
      statement: The total price of the transaction, which is the product of the amount and the unit price.
      about: tables/transactions-1k#col-price
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#transactions-1k-price]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: total price = Amount x Price
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/transactions-1k#col-price-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Price is the total price of each transaction, so summing over rows gives the total revenue from those transactions.'
      about: tables/transactions-1k#col-price
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#transactions-1k, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [TransactionID]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 1000
claim:
- '@id': tables/transactions-1k#row-meaning
  '@type': Claim
  statement: A single row records one transaction at a gas station, identified by a unique transaction ID, with the date and time, the customer, card, gas station, product, amount, and price.
  about: tables/transactions-1k
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#transactions-1k, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/transactions-1k#table-description
  '@type': Claim
  statement: This table appears to contain a sample of 1,000 gas station transactions, each linked to a customer, a card, a gas station, and a product. The data spans a few days in August 2012 and includes the amount and total price for each transaction. The table is likely a subset of a larger transaction log.
  about: tables/transactions-1k
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#transactions-1k, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/transactions-1k#gap-4
  '@type': KnowledgeGap
  label: Unit of transaction price
  description: Which unit does `transactions_1k.Price` use?
  scope: scopes/snapshot-v1
  about: [tables/transactions-1k#col-price]
---

# Table `transactions_1k`

- **row meaning** (candidate, hypothesized, model-proposal): A single row records one transaction at a gas station, identified by a unique transaction ID, with the date and time, the customer, card, gas station, product, amount, and price.
- **table description** (candidate, hypothesized, model-proposal): This table appears to contain a sample of 1,000 gas station transactions, each linked to a customer, a card, a gas station, and a product. The data spans a few days in August 2012 and includes the amount and total price for each transaction. The table is likely a subset of a larger transaction log.

Each row is one [gas station transaction](../concepts/gas-station-transaction.md) (candidate): A gas station transaction is a purchase of a product at a gas station by a customer using a card, recorded with an amount and price at a date and time.

Rows: 1000.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `TransactionID` | INTEGER | PK | 0 | 1000 | 1 | 1000 |  | A unique identifier for each transaction, serving as the primary key. (candidate, hypothesized, model-proposal) |
| `Date` | DATE |  | 0 | 4 | 2012-08-23 | 2012-08-26 | all 4 values: `2012-08-24` (492), `2012-08-25` (425), `2012-08-26` (73), `2012-08-23` (10) | The calendar date on which the transaction occurred. (candidate, hypothesized, model-proposal) |
| `Time` | TEXT |  | 0 | 599 | 00:07:00 (as text) | 23:20:00 (as text) |  | The time of day at which the transaction occurred, stored as text. (candidate, hypothesized, model-proposal) |
| `CustomerID` | INTEGER | ref | 0 | 517 | 96 | 49838 |  | An identifier for the customer who made the transaction. (candidate, hypothesized, model-proposal) <br> refers to concept [customer](../concepts/customer.md): customer who made the transaction (candidate) |
| `CardID` | INTEGER |  | 0 | 902 | 26228 | 775970 |  | An identifier for the card used in the transaction. (candidate, hypothesized, model-proposal) |
| `GasStationID` | INTEGER | ref | 0 | 437 | 48 | 5481 |  | An identifier for the gas station where the transaction took place. (candidate, hypothesized, model-proposal) <br> refers to concept [gas station](../concepts/gas-station.md): gas station where the transaction took place (candidate) |
| `ProductID` | INTEGER | ref | 0 | 28 | 2 | 352 |  | An identifier for the product purchased in the transaction. (candidate, hypothesized, model-proposal) <br> refers to concept [product](../concepts/product.md): product purchased in the transaction (candidate) |
| `Amount` | INTEGER |  | 0 | 83 | 0 | 264 |  | The quantity of the product purchased in the transaction. (candidate, hypothesized, model-proposal) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Amount is the quantity of product purchased in each transaction, so summing over rows gives the total quantity purchased. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Price` | REAL |  | 0 | 930 | 1.76 | 5762.49 |  | The total price of the transaction, which is the product of the amount and the unit price. (candidate, documented, model-extraction, data check not-possible) Quote: “total price = Amount x Price” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Price is the total price of each transaction, so summing over rows gives the total revenue from those transactions. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `Date`: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values. `Time`: Stored as text in 1 form (of 1000 non-NULL rows): like `08:57:00` (1000 rows). Min and Max compare these values as text, not by size.

## Relationships

- [transactions_1k.CustomerID → customers.CustomerID](../mappings/transactions-1k-customerid-to-customers.md) (candidate, data-proposal): *customer* (inverse *transactions*), the `customers` row is the customer who made the transaction ([customer](../concepts/customer.md))
- [transactions_1k.GasStationID → gasstations.GasStationID](../mappings/transactions-1k-gasstationid-to-gasstations.md) (candidate, data-proposal): *gas station* (inverse *transactions*), the `gasstations` row is the gas station where the transaction took place ([gas station](../concepts/gas-station.md))
- [transactions_1k.ProductID → products.ProductID](../mappings/transactions-1k-productid-to-products.md) (candidate, data-proposal): *product* (inverse *transactions*), the `products` row is the product purchased in the transaction ([product](../concepts/product.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- Which unit does `transactions_1k.Price` use? Affects: transactions_1k.Price.

## Values and rules

- Rule: [total price](../rules/total-price.md)
