---
type: table
title: customers
description: SQLite table customers with 3 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/debit-card-specializing/
'@id': tables/customers
'@type': Table
isPartOf: ./
page: tables/customers.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://debit-card-specializing/customers
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/customers#col-customerid
    '@type': Column
    name: CustomerID
    belongsToTable: tables/customers
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: customers.CustomerID
    evidence: [references/database-schema#customers]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 32461
      nullCount: 0
      distinctCount: 32461
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 3
      maxValue: 53314
    claim:
    - '@id': tables/customers#col-customerid-description
      '@type': Claim
      statement: identification of the customer
      about: tables/customers#col-customerid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#customers-customerid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/customers#col-segment
    '@type': Column
    name: Segment
    belongsToTable: tables/customers
    sqlType: TEXT
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: customers.Segment
    evidence: [references/database-schema#customers]
    altLabel: client segment
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 32461
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: KAM
      maxValue: SME
      frequentValue:
      - {'@type': ValueCount, storedValue: SME, valueRowCount: 26763}
      - {'@type': ValueCount, storedValue: LAM, valueRowCount: 3658}
      - {'@type': ValueCount, storedValue: KAM, valueRowCount: 2040}
      frequentValuesComplete: true
    claim:
    - '@id': tables/customers#col-segment-description
      '@type': Claim
      statement: The client segment to which the customer belongs.
      about: tables/customers#col-segment
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#customers-segment]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: client segment
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/customers#col-currency
    '@type': Column
    name: Currency
    belongsToTable: tables/customers
    sqlType: TEXT
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: customers.Currency
    evidence: [references/database-schema#customers]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 32461
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: CZK
      maxValue: EUR
      frequentValue:
      - {'@type': ValueCount, storedValue: CZK, valueRowCount: 30459}
      - {'@type': ValueCount, storedValue: EUR, valueRowCount: 2002}
      frequentValuesComplete: true
    claim:
    - '@id': tables/customers#col-currency-description
      '@type': Claim
      statement: The currency associated with the customer, with values appearing to be CZK and EUR.
      about: tables/customers#col-currency
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#customers, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [CustomerID]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 32461
claim:
- '@id': tables/customers#row-meaning
  '@type': Claim
  statement: A single row represents one customer identified by a unique CustomerID.
  about: tables/customers
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#customers, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/customers#table-description
  '@type': Claim
  statement: The table stores customer records, each with a unique identifier, a client segment, and a currency. The segment and currency values are categorical and appear to classify customers for business purposes.
  about: tables/customers
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#customers, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/customers#gap-1
  '@type': KnowledgeGap
  label: Meaning of customer segment codes
  description: What do the values 'SME', 'LAM', and 'KAM' in `customers.Segment` stand for?
  scope: scopes/snapshot-v1
  about: [tables/customers#col-segment]
- '@id': tables/customers#gap-2
  '@type': KnowledgeGap
  label: Meaning of customer currency codes
  description: What do the values 'CZK' and 'EUR' in `customers.Currency` represent?
  scope: scopes/snapshot-v1
  about: [tables/customers#col-currency]
---

# Table `customers`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one customer identified by a unique CustomerID.
- **table description** (candidate, hypothesized, model-proposal): The table stores customer records, each with a unique identifier, a client segment, and a currency. The segment and currency values are categorical and appear to classify customers for business purposes.

Each row is one [customer](../concepts/customer.md) (candidate): A customer identified by a unique CustomerID, with segment and currency properties, referenced by transactions and yearmonth records.

Rows: 32461.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `CustomerID` | INTEGER | PK | 0 | 32461 | 3 | 53314 |  | identification of the customer (accepted, documented, verbatim) |
| `Segment` | TEXT |  | 0 | 3 | KAM | SME | all 3 values: `SME` (26763), `LAM` (3658), `KAM` (2040) | The client segment to which the customer belongs. (candidate, documented, model-extraction, data check not-possible) Quote: “client segment” |
| `Currency` | TEXT |  | 0 | 2 | CZK | EUR | all 2 values: `CZK` (30459), `EUR` (2002) | The currency associated with the customer, with values appearing to be CZK and EUR. (candidate, hypothesized, model-proposal) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `Segment`: client segment

## Relationships

- [transactions_1k.CustomerID → customers.CustomerID](../mappings/transactions-1k-customerid-to-customers.md) (candidate, data-proposal): *customer* (inverse *transactions*), the `customers` row is the customer who made the transaction ([customer](../concepts/customer.md))
- [yearmonth.CustomerID → customers.CustomerID](../mappings/yearmonth-customerid-to-customers.md) (accepted, declared): *customer* (inverse *consumption records*), the `customers` row is the customer whose consumption is recorded ([customer](../concepts/customer.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`transactions_1k`](../tables/transactions-1k.md) to [`gasstations`](../tables/gasstations.md), [`products`](../tables/products.md); `transactions_1k` rows per `customers` row that has any (`transactions_1k.CustomerID`: 1.9 on average).

## Open questions

Raised by the builder model; the documentation does not answer them.

- What do the values 'SME', 'LAM', and 'KAM' in `customers.Segment` stand for? Affects: customers.Segment.
- What do the values 'CZK' and 'EUR' in `customers.Currency` represent? Affects: customers.Currency.
