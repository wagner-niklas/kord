---
type: table
title: yearmonth
description: SQLite table yearmonth with 3 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/debit-card-specializing/
'@id': tables/yearmonth
'@type': Table
isPartOf: ./
page: tables/yearmonth.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://debit-card-specializing/yearmonth
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/yearmonth#col-customerid
    '@type': Column
    name: CustomerID
    belongsToTable: tables/yearmonth
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: yearmonth.CustomerID
    evidence: [references/database-schema#yearmonth]
    primaryKeyPosition: 2
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 383282
      nullCount: 0
      distinctCount: 30566
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 5
      maxValue: 52353
    claim:
    - '@id': tables/yearmonth#col-customerid-description
      '@type': Claim
      statement: Identifier of the customer, referencing the customers table.
      about: tables/yearmonth#col-customerid
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#yearmonth, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/yearmonth#col-date
    '@type': Column
    name: Date
    belongsToTable: tables/yearmonth
    sqlType: TEXT
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: yearmonth.Date
    evidence: [references/database-schema#yearmonth]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 383282
      nullCount: 0
      distinctCount: 21
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '201112'
      maxValue: '201311'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/yearmonth#col-date-description
      '@type': Claim
      statement: The year and month of the consumption record, stored as text in YYYYMM format.
      about: tables/yearmonth#col-date
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#yearmonth, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/yearmonth#col-consumption
    '@type': Column
    name: Consumption
    belongsToTable: tables/yearmonth
    sqlType: REAL
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: yearmonth.Consumption
    evidence: [references/database-schema#yearmonth]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 383282
      nullCount: 0
      distinctCount: 279091
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '-582092.86', '@type': 'xsd:decimal'}
      maxValue: {'@value': '2052187.11', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/yearmonth#col-consumption-description
      '@type': Claim
      statement: The measured consumption amount for the customer in that month.
      about: tables/yearmonth#col-consumption
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#yearmonth, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
    - '@id': tables/yearmonth#col-consumption-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Consumption is the amount consumed by a customer in a month, so summing over rows of the same customer and month type is meaningful.'
      about: tables/yearmonth#col-consumption
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#yearmonth, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [Date, CustomerID]
foreignKey: [mappings/yearmonth-customerid-to-customers]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 383282
claim:
- '@id': tables/yearmonth#row-meaning
  '@type': Claim
  statement: A row represents the consumption value recorded for a specific customer in a specific year-month period.
  about: tables/yearmonth
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#yearmonth, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/yearmonth#table-description
  '@type': Claim
  statement: The table stores monthly consumption figures per customer, identified by a customer ID and a year-month date. Each customer can have multiple rows, one per month, and the combination of customer and date is unique. The consumption value is a numeric measure, but its unit is not documented.
  about: tables/yearmonth
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#yearmonth, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/yearmonth#gap-5
  '@type': KnowledgeGap
  label: Unit of consumption value
  description: Which unit does `yearmonth.Consumption` use?
  scope: scopes/snapshot-v1
  about: [tables/yearmonth#col-consumption]
---

# Table `yearmonth`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents the consumption value recorded for a specific customer in a specific year-month period.
- **table description** (candidate, hypothesized, model-proposal): The table stores monthly consumption figures per customer, identified by a customer ID and a year-month date. Each customer can have multiple rows, one per month, and the combination of customer and date is unique. The consumption value is a numeric measure, but its unit is not documented.

Each row is one [monthly consumption record](../concepts/monthly-consumption-record.md) (candidate): A monthly consumption record is the consumption value recorded for a customer in a specific year-month period.

Rows: 383282.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `CustomerID` | INTEGER | PK, FK | 0 | 30566 | 5 | 52353 |  | Identifier of the customer, referencing the customers table. (candidate, hypothesized, model-proposal) <br> refers to concept [customer](../concepts/customer.md): customer whose consumption is recorded (candidate) |
| `Date` | TEXT | PK | 0 | 21 | 201112 (as text) | 201311 (as text) |  | The year and month of the consumption record, stored as text in YYYYMM format. (candidate, hypothesized, model-proposal) |
| `Consumption` | REAL |  | 0 | 279091 | -582092.86 | 2052187.11 |  | The measured consumption amount for the customer in that month. (candidate, hypothesized, model-proposal) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Consumption is the amount consumed by a customer in a month, so summing over rows of the same customer and month type is meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `Date`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).

## Relationships

- [yearmonth.CustomerID → customers.CustomerID](../mappings/yearmonth-customerid-to-customers.md) (accepted, declared): *customer* (inverse *consumption records*), the `customers` row is the customer whose consumption is recorded ([customer](../concepts/customer.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- Which unit does `yearmonth.Consumption` use? Affects: yearmonth.Consumption.
