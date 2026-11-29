---
type: table
title: customers
description: PostgreSQL table customers with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/regional-sales/
'@id': tables/customers
'@type': Table
isPartOf: ./
page: tables/customers.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://regional-sales/customers
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/customers#col-customerid
    '@type': Column
    name: customerid
    belongsToTable: tables/customers
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: customers.customerid
    evidence: [references/database-schema#customers]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 50
      nullCount: 0
      distinctCount: 50
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 50
    claim:
    - '@id': tables/customers#col-customerid-description
      '@type': Claim
      statement: unique id number indicating which customer
      about: tables/customers#col-customerid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#customers-customerid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/customers#col-customer-names
    '@type': Column
    name: Customer Names
    belongsToTable: tables/customers
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: customers.Customer Names
    evidence: [references/database-schema#customers]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 50
      nullCount: 0
      distinctCount: 50
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 21st Ltd
      maxValue: Wuxi Group
    claim:
    - '@id': tables/customers#col-customer-names-description
      '@type': Claim
      statement: the name of the customer
      about: tables/customers#col-customer-names
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#customers-customer-names]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [customerid]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 50
claim:
- '@id': tables/customers#row-meaning
  '@type': Claim
  statement: A single row represents one customer, identified by a unique customer ID and the customer's name.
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
  statement: The Customers table contains a list of customers, each with a unique identifier and a name. It appears to be a simple reference table for customer entities in the regional sales database.
  about: tables/customers
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#customers, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `customers`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one customer, identified by a unique customer ID and the customer's name.
- **table description** (candidate, hypothesized, model-proposal): The Customers table contains a list of customers, each with a unique identifier and a name. It appears to be a simple reference table for customer entities in the regional sales database.

Each row is one [customer](../concepts/customer.md) (candidate): A customer is identified by a unique customer ID and has a name. Named by `Customer Names`.

Rows: 50.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `customerid` | bigint | PK | 0 | 50 | 1 | 50 |  | unique id number indicating which customer (accepted, documented, verbatim) |
| `Customer Names` | text |  | 0 | 50 | 21st Ltd | Wuxi Group |  | the name of the customer (accepted, documented, verbatim) <br> names concept [customer](../concepts/customer.md): name of the customer (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [sales orders._customerid → customers.customerid](../mappings/sales-orders-customerid-to-customers.md) (accepted, declared): *customer* (inverse *orders*), the `customers` row is the customer who placed the order ([customer](../concepts/customer.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`sales orders`](../tables/sales-orders.md) to [`products`](../tables/products.md), [`sales team`](../tables/sales-team.md), [`store locations`](../tables/store-locations.md); `sales orders` rows per `customers` row that has any (`sales orders._customerid`: 159.8 on average).
