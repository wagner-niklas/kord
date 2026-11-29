---
type: table
title: account
description: SQLite table account with 4 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-sqlite/financial/
'@id': tables/account
'@type': Table
isPartOf: ./
page: tables/account.md
generated: {'@id': activities/build-bird-mini-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://financial/account
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/account#col-account-id
    '@type': Column
    name: account_id
    belongsToTable: tables/account
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: account.account_id
    evidence: [references/database-schema#account]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 4500
      nullCount: 0
      distinctCount: 4500
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 11382
    claim:
    - '@id': tables/account#col-account-id-description
      '@type': Claim
      statement: the id of the account
      about: tables/account#col-account-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#account-account-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/account#col-district-id
    '@type': Column
    name: district_id
    belongsToTable: tables/account
    sqlType: INTEGER
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: account.district_id
    evidence: [references/database-schema#account]
    semanticRole: reference
    altLabel: location of branch
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 4500
      nullCount: 0
      distinctCount: 77
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 77
    claim:
    - '@id': tables/account#col-district-id-description
      '@type': Claim
      statement: The district_id identifies the location of the branch associated with the account, as indicated by its expanded name.
      about: tables/account#col-district-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#account-district-id]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: location of branch
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/account#col-frequency
    '@type': Column
    name: frequency
    belongsToTable: tables/account
    sqlType: TEXT
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: account.frequency
    evidence: [references/database-schema#account]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 4500
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: POPLATEK MESICNE
      maxValue: POPLATEK TYDNE
      frequentValue:
      - {'@type': ValueCount, storedValue: POPLATEK MESICNE, valueRowCount: 4167}
      - {'@type': ValueCount, storedValue: POPLATEK TYDNE, valueRowCount: 240}
      - {'@type': ValueCount, storedValue: POPLATEK PO OBRATU, valueRowCount: 93}
      frequentValuesComplete: true
    claim:
    - '@id': tables/account#col-frequency-description
      '@type': Claim
      statement: frequency of the acount
      about: tables/account#col-frequency
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#account-frequency]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/account#col-date
    '@type': Column
    name: date
    belongsToTable: tables/account
    sqlType: DATE
    position: 4
    required: true
    declaredNotNull: true
    datatype: xsd:date
    label: account.date
    evidence: [references/database-schema#account]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 4500
      nullCount: 0
      distinctCount: 1535
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '1993-01-01'
      maxValue: '1997-12-29'
      description: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/account#col-date-description
      '@type': Claim
      statement: the creation date of the account
      about: tables/account#col-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#account-date]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [account_id]
foreignKey: [mappings/account-district-id-to-district]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 4500
claim:
- '@id': tables/account#row-meaning
  '@type': Claim
  statement: A row represents one bank account, identified by its account_id, with its associated district, issuance frequency, and creation date.
  about: tables/account
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#account, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/account#table-description
  '@type': Claim
  statement: The account table stores information about bank accounts, including a unique identifier, the district where the account's branch is located, the frequency of account-related transactions or statements, and the date the account was created. Each account is linked to a district via a foreign key.
  about: tables/account
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#account, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `account`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents one bank account, identified by its account_id, with its associated district, issuance frequency, and creation date.
- **table description** (candidate, hypothesized, model-proposal): The account table stores information about bank accounts, including a unique identifier, the district where the account's branch is located, the frequency of account-related transactions or statements, and the date the account was created. Each account is linked to a district via a foreign key.

Each row is one [account](../concepts/account.md) (candidate): A bank account identified by account_id, with its associated district, issuance frequency, and creation date.

Rows: 4500.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `account_id` | INTEGER | PK | 0 | 4500 | 1 | 11382 |  | the id of the account (accepted, documented, verbatim) |
| `district_id` | INTEGER | FK | 0 | 77 | 1 | 77 |  | The district_id identifies the location of the branch associated with the account, as indicated by its expanded name. (candidate, documented, model-extraction, data check not-possible) Quote: “location of branch” <br> refers to concept [district](../concepts/district.md): district of the branch associated with the account (candidate) |
| `frequency` | TEXT |  | 0 | 3 | POPLATEK MESICNE | POPLATEK TYDNE | all 3 values: `POPLATEK MESICNE` (4167), `POPLATEK TYDNE` (240), `POPLATEK PO OBRATU` (93) | frequency of the acount (accepted, documented, verbatim) <br> documented codes: `POPLATEK MESICNE` = monthly issuance; `POPLATEK TYDNE` = weekly issuance; `POPLATEK PO OBRATU` = issuance after transaction ([codes with quotes](../values/account-col-frequency.md)) |
| `date` | DATE |  | 0 | 1535 | 1993-01-01 | 1997-12-29 |  | the creation date of the account (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `date`: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.

Documented alternative names: `district_id`: location of branch

## Relationships

- [account.district_id → district.district_id](../mappings/account-district-id-to-district.md) (accepted, declared): *district* (inverse *accounts*), the `district` row is the district of the branch associated with the account ([district](../concepts/district.md))
- [disp.account_id → account.account_id](../mappings/disp-account-id-to-account.md) (accepted, declared): *account* (inverse *dispositions*), the `account` row is the account that the disposition relates to a client ([account](../concepts/account.md))
- [loan.account_id → account.account_id](../mappings/loan-account-id-to-account.md) (accepted, declared): *account* (inverse *loans*), the `account` row is the account to which the loan is granted ([account](../concepts/account.md))
- [order.account_id → account.account_id](../mappings/order-account-id-to-account.md) (accepted, declared): *account* (inverse *orders*), the `account` row is the account from which the order is issued ([account](../concepts/account.md))
- [trans.account_id → account.account_id](../mappings/trans-account-id-to-account.md) (accepted, declared): *account* (inverse *transactions*), the `account` row is the account on which the transaction occurred ([account](../concepts/account.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`disp`](../tables/disp.md) to [`client`](../tables/client.md); `disp` rows per `account` row that has any (`disp.account_id`: 1.2 on average).

## Values and rules

- Values: [Codes of account.frequency](../values/account-col-frequency.md)
