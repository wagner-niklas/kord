---
type: table
title: yearmonth
description: PostgreSQL table yearmonth with 3 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/debit-card-specializing/
'@id': tables/yearmonth
'@type': Table
isPartOf: ./
page: tables/yearmonth.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://debit-card-specializing/yearmonth
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/yearmonth#col-customerid
    '@type': Column
    name: customerid
    belongsToTable: tables/yearmonth
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: false
    datatype: xsd:integer
    label: yearmonth.customerid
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
      profileTemplate: kordp:column-profile-postgresql
      minValue: 5
      maxValue: 52353
    claim:
    - '@id': tables/yearmonth#col-customerid-description
      '@type': Claim
      statement: The identifier of the customer, referencing the customers table.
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
    name: date
    belongsToTable: tables/yearmonth
    sqlType: text
    position: 2
    required: true
    declaredNotNull: false
    datatype: xsd:string
    label: yearmonth.date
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
      profileTemplate: kordp:column-profile-postgresql
      minValue: '201112'
      maxValue: '201311'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
    claim:
    - '@id': tables/yearmonth#col-date-description
      '@type': Claim
      statement: The year-month period (formatted as YYYYMM) for which the consumption is recorded.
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
    name: consumption
    belongsToTable: tables/yearmonth
    sqlType: real
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: yearmonth.consumption
    evidence: [references/database-schema#yearmonth]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 383282
      nullCount: 0
      distinctCount: 279091
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '-582092.9', '@type': 'xsd:decimal'}
      maxValue: {'@value': '2052187.1', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/yearmonth#col-consumption-description
      '@type': Claim
      statement: The measured consumption value for the customer in that period.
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
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Consumption is the amount consumed by a customer in a period, so summing over rows of the same customer and period type is meaningful.'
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
  primaryKey: [date, customerid]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 383282
claim:
- '@id': tables/yearmonth#row-meaning
  '@type': Claim
  statement: A row represents the consumption value recorded for one customer in one year-month period.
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
  statement: The table stores monthly consumption figures per customer, with each customer having at most one record per year-month. It links to the customers table via CustomerID, and the primary key is the combination of Date and CustomerID.
  about: tables/yearmonth
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#yearmonth, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/yearmonth#gap-2
  '@type': KnowledgeGap
  label: Unit of Consumption
  description: Which unit does `yearmonth.consumption` use?
  scope: scopes/snapshot-v1
  about: [tables/yearmonth#col-consumption]
---

# Table `yearmonth`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents the consumption value recorded for one customer in one year-month period.
- **table description** (candidate, hypothesized, model-proposal): The table stores monthly consumption figures per customer, with each customer having at most one record per year-month. It links to the customers table via CustomerID, and the primary key is the combination of Date and CustomerID.

Each row is one [monthly consumption record](../concepts/monthly-consumption-record.md) (candidate): A monthly consumption record is the consumption value recorded for one customer in one year-month period.

Rows: 383282.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `customerid` | bigint | PK, ref | 0 | 30566 | 5 | 52353 |  | The identifier of the customer, referencing the customers table. (candidate, hypothesized, model-proposal) <br> refers to concept [customer](../concepts/customer.md): customer for whom the consumption is recorded (candidate) |
| `date` | text | PK | 0 | 21 | 201112 (as text) | 201311 (as text) |  | The year-month period (formatted as YYYYMM) for which the consumption is recorded. (candidate, hypothesized, model-proposal) |
| `consumption` | real |  | 0 | 279091 | -582092.9 | 2052187.1 |  | The measured consumption value for the customer in that period. (candidate, hypothesized, model-proposal) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Consumption is the amount consumed by a customer in a period, so summing over rows of the same customer and period type is meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `date`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).

Keys from the original SQLite schema of the database, not declared by this server; the server's data hold them at this snapshot (no duplicate, and no NULL in a primary key): primary key `date`, `customerid` (the server declares it as a unique key) ([original schema](../references/original-schema.md)).

## Relationships

- [yearmonth.customerid → customers.customerid](../mappings/yearmonth-customerid-to-customers.md) (accepted, original-schema): *customer* (inverse *consumption records*), the `customers` row is the customer for whom the consumption is recorded ([customer](../concepts/customer.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- Which unit does `yearmonth.consumption` use? Affects: yearmonth.consumption.
