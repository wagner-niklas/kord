---
type: table
title: gasstations
description: PostgreSQL table gasstations with 4 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/debit-card-specializing/
'@id': tables/gasstations
'@type': Table
isPartOf: ./
page: tables/gasstations.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://debit-card-specializing/gasstations
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/gasstations#col-gasstationid
    '@type': Column
    name: gasstationid
    belongsToTable: tables/gasstations
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: gasstations.gasstationid
    evidence: [references/database-schema#gasstations]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5716
      nullCount: 0
      distinctCount: 5716
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 44
      maxValue: 5772
    claim:
    - '@id': tables/gasstations#col-gasstationid-description
      '@type': Claim
      statement: A unique identifier for each gas station.
      about: tables/gasstations#col-gasstationid
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#gasstations, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/gasstations#col-chainid
    '@type': Column
    name: chainid
    belongsToTable: tables/gasstations
    sqlType: bigint
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: gasstations.chainid
    evidence: [references/database-schema#gasstations]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5716
      nullCount: 0
      distinctCount: 233
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 290
      frequentValue:
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 1462}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 853}
      - {'@type': ValueCount, storedValue: 33, valueRowCount: 340}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 285}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 227}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 212}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 196}
      - {'@type': ValueCount, storedValue: 51, valueRowCount: 146}
      - {'@type': ValueCount, storedValue: 13, valueRowCount: 132}
      - {'@type': ValueCount, storedValue: 16, valueRowCount: 130}
      frequentValuesComplete: false
    claim:
    - '@id': tables/gasstations#col-chainid-description
      '@type': Claim
      statement: An identifier for the chain to which the gas station belongs.
      about: tables/gasstations#col-chainid
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#gasstations, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/gasstations#col-country
    '@type': Column
    name: country
    belongsToTable: tables/gasstations
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: gasstations.country
    evidence: [references/database-schema#gasstations]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5716
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: CZE
      maxValue: SVK
      frequentValue:
      - {'@type': ValueCount, storedValue: CZE, valueRowCount: 4836}
      - {'@type': ValueCount, storedValue: SVK, valueRowCount: 880}
      frequentValuesComplete: true
    claim:
    - '@id': tables/gasstations#col-country-description
      '@type': Claim
      statement: The country where the gas station is located.
      about: tables/gasstations#col-country
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#gasstations, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/gasstations#col-segment
    '@type': Column
    name: segment
    belongsToTable: tables/gasstations
    sqlType: text
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: gasstations.segment
    evidence: [references/database-schema#gasstations]
    altLabel: chain segment
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 5716
      nullCount: 0
      distinctCount: 5
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Discount
      maxValue: Value for money
      frequentValue:
      - {'@type': ValueCount, storedValue: Other, valueRowCount: 2392}
      - {'@type': ValueCount, storedValue: Premium, valueRowCount: 1428}
      - {'@type': ValueCount, storedValue: Noname, valueRowCount: 1005}
      - {'@type': ValueCount, storedValue: Value for money, valueRowCount: 597}
      - {'@type': ValueCount, storedValue: Discount, valueRowCount: 294}
      frequentValuesComplete: true
    claim:
    - '@id': tables/gasstations#col-segment-description
      '@type': Claim
      statement: The market segment of the chain to which the gas station belongs.
      about: tables/gasstations#col-segment
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#gasstations-segment]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: chain segment
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [gasstationid]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 5716
claim:
- '@id': tables/gasstations#row-meaning
  '@type': Claim
  statement: A single row represents one gas station, identified by its unique GasStationID.
  about: tables/gasstations
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#gasstations, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/gasstations#table-description
  '@type': Claim
  statement: The table contains information about gas stations, including their chain, country, and market segment. Each gas station is uniquely identified and belongs to a chain, is located in a country, and is categorized by a segment.
  about: tables/gasstations
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#gasstations, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/gasstations#gap-5
  '@type': KnowledgeGap
  label: Meaning of Country codes
  description: What do the codes 'CZE' and 'SVK' in `gasstations.country` stand for?
  scope: scopes/snapshot-v1
  about: [tables/gasstations#col-country]
---

# Table `gasstations`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one gas station, identified by its unique GasStationID.
- **table description** (candidate, hypothesized, model-proposal): The table contains information about gas stations, including their chain, country, and market segment. Each gas station is uniquely identified and belongs to a chain, is located in a country, and is categorized by a segment.

Each row is one [gas station](../concepts/gas-station.md) (candidate): A gas station is identified by a unique GasStationID and is located in a country, belongs to a chain, and has a market segment.

Rows: 5716.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `gasstationid` | bigint | PK | 0 | 5716 | 44 | 5772 |  | A unique identifier for each gas station. (candidate, hypothesized, model-proposal) |
| `chainid` | bigint |  | 0 | 233 | 1 | 290 | 10 most frequent of 233 values, 69% of the non-NULL rows: `3` (1462), `2` (853), `33` (340), `1` (285), `4` (227), `6` (212), `9` (196), `51` (146), `13` (132), `16` (130) | An identifier for the chain to which the gas station belongs. (candidate, hypothesized, model-proposal) |
| `country` | text |  | 0 | 2 | CZE | SVK | all 2 values: `CZE` (4836), `SVK` (880) | The country where the gas station is located. (candidate, hypothesized, model-proposal) |
| `segment` | text |  | 0 | 5 | Discount | Value for money | all 5 values: `Other` (2392), `Premium` (1428), `Noname` (1005), `Value for money` (597), `Discount` (294) | The market segment of the chain to which the gas station belongs. (candidate, documented, model-extraction, data check not-possible) Quote: “chain segment” |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `segment`: chain segment

## Relationships

- [transactions_1k.gasstationid → gasstations.gasstationid](../mappings/transactions-1k-gasstationid-to-gasstations.md) (candidate, data-proposal): *gas station* (inverse *transactions*), the `gasstations` row is the gas station where the transaction took place ([gas station](../concepts/gas-station.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`transactions_1k`](../tables/transactions-1k.md) to [`customers`](../tables/customers.md), [`products`](../tables/products.md); `transactions_1k` rows per `gasstations` row that has any (`transactions_1k.gasstationid`: 2.3 on average).

## Open questions

Raised by the builder model; the documentation does not answer them.

- What do the codes 'CZE' and 'SVK' in `gasstations.country` stand for? Affects: gasstations.country.
