---
type: table
title: payments
description: SQLite table payments with 4 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset/car-retails/
'@id': tables/payments
'@type': Table
isPartOf: ./
page: tables/payments.md
generated: {'@id': activities/build-bird-train-subset-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://car-retails/payments
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/payments#col-customernumber
    '@type': Column
    name: customerNumber
    belongsToTable: tables/payments
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: payments.customerNumber
    evidence: [references/database-schema#payments]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 273
      nullCount: 0
      distinctCount: 98
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 103
      maxValue: 496
    claim:
    - '@id': tables/payments#col-customernumber-description
      '@type': Claim
      statement: The identifier of the customer who made the payment, referencing the customers table.
      about: tables/payments#col-customernumber
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#payments, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/payments#col-checknumber
    '@type': Column
    name: checkNumber
    belongsToTable: tables/payments
    sqlType: TEXT
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: payments.checkNumber
    evidence: [references/database-schema#payments]
    primaryKeyPosition: 2
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 273
      nullCount: 0
      distinctCount: 273
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: AB661578
      maxValue: PT550181
    claim:
    - '@id': tables/payments#col-checknumber-description
      '@type': Claim
      statement: The unique identifier of the payment check.
      about: tables/payments#col-checknumber
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#payments, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/payments#col-paymentdate
    '@type': Column
    name: paymentDate
    belongsToTable: tables/payments
    sqlType: DATE
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:date
    label: payments.paymentDate
    evidence: [references/database-schema#payments]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 273
      nullCount: 0
      distinctCount: 232
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '2003-01-16'
      maxValue: '2005-06-09'
      description: Stored as text in the date format YYYY-MM-DD; in the first 273 non-NULL values.
    claim:
    - '@id': tables/payments#col-paymentdate-description
      '@type': Claim
      statement: The date on which the payment was made.
      about: tables/payments#col-paymentdate
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#payments, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/payments#col-amount
    '@type': Column
    name: amount
    belongsToTable: tables/payments
    sqlType: REAL
    position: 4
    required: true
    declaredNotNull: true
    datatype: xsd:double
    label: payments.amount
    evidence: [references/database-schema#payments]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 273
      nullCount: 0
      distinctCount: 273
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '615.45', '@type': 'xsd:decimal'}
      maxValue: {'@value': '120166.58', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/payments#col-amount-description
      '@type': Claim
      statement: The monetary amount of the payment.
      about: tables/payments#col-amount
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#payments, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/payments#col-amount-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The amount is the monetary value of a single payment, so summing amounts across payments is meaningful.'
      about: tables/payments#col-amount
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#payments, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [customerNumber, checkNumber]
foreignKey: [mappings/payments-customernumber-to-customers]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 273
claim:
- '@id': tables/payments#row-meaning
  '@type': Claim
  statement: A single row records one payment made by a customer, identified by the customer number and a check number.
  about: tables/payments
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#payments, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/payments#table-description
  '@type': Claim
  statement: The payments table stores payment transactions from customers, each with a unique check number and payment date. The customerNumber column links each payment to a customer in the customers table. The amount column records the monetary value of the payment.
  about: tables/payments
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#payments, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `payments`

- **row meaning** (candidate, hypothesized, model-proposal): A single row records one payment made by a customer, identified by the customer number and a check number.
- **table description** (candidate, hypothesized, model-proposal): The payments table stores payment transactions from customers, each with a unique check number and payment date. The customerNumber column links each payment to a customer in the customers table. The amount column records the monetary value of the payment.

Each row is one [payment](../concepts/payment.md) (candidate): A payment is an amount that a customer paid on a date, identified by a check number.

Rows: 273.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `customerNumber` | INTEGER | PK, FK | 0 | 98 | 103 | 496 |  | The identifier of the customer who made the payment, referencing the customers table. (candidate, hypothesized, model-proposal) <br> refers to concept [customer](../concepts/customer.md): customer who made the payment (candidate); a customer is named by `customers.customerName` |
| `checkNumber` | TEXT | PK | 0 | 273 | AB661578 | PT550181 |  | The unique identifier of the payment check. (candidate, hypothesized, model-proposal) |
| `paymentDate` | DATE |  | 0 | 232 | 2003-01-16 | 2005-06-09 |  | The date on which the payment was made. (candidate, hypothesized, model-proposal) |
| `amount` | REAL |  | 0 | 273 | 615.45 | 120166.58 |  | The monetary amount of the payment. (candidate, hypothesized, model-proposal) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The amount is the monetary value of a single payment, so summing amounts across payments is meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `paymentDate`: Stored as text in the date format YYYY-MM-DD; in the first 273 non-NULL values.

## Relationships

- [payments.customerNumber → customers.customerNumber](../mappings/payments-customernumber-to-customers.md) (accepted, declared): *customer* (inverse *payments*), the `customers` row is the customer who made the payment ([customer](../concepts/customer.md))
