---
type: table
title: order
description: PostgreSQL table order with 6 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': tables/order
'@type': Table
isPartOf: ./
page: tables/order.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://financial/order
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/order#col-order-id
    '@type': Column
    name: order_id
    belongsToTable: tables/order
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: order.order_id
    evidence: [references/database-schema#order]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 6471
      nullCount: 0
      distinctCount: 6471
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 29401
      maxValue: 46338
    claim:
    - '@id': tables/order#col-order-id-description
      '@type': Claim
      statement: identifying the unique order
      about: tables/order#col-order-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#order-order-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/order#col-account-id
    '@type': Column
    name: account_id
    belongsToTable: tables/order
    sqlType: bigint
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: order.account_id
    evidence: [references/database-schema#order]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 6471
      nullCount: 0
      distinctCount: 3758
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 11362
    claim:
    - '@id': tables/order#col-account-id-description
      '@type': Claim
      statement: id number of account
      about: tables/order#col-account-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#order-account-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/order#col-bank-to
    '@type': Column
    name: bank_to
    belongsToTable: tables/order
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: order.bank_to
    evidence: [references/database-schema#order]
    altLabel: bank of the recipient
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 6471
      nullCount: 0
      distinctCount: 13
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: AB
      maxValue: YZ
      frequentValue:
      - {'@type': ValueCount, storedValue: QR, valueRowCount: 531}
      - {'@type': ValueCount, storedValue: YZ, valueRowCount: 521}
      - {'@type': ValueCount, storedValue: AB, valueRowCount: 519}
      - {'@type': ValueCount, storedValue: WX, valueRowCount: 515}
      - {'@type': ValueCount, storedValue: ST, valueRowCount: 511}
      - {'@type': ValueCount, storedValue: KL, valueRowCount: 500}
      - {'@type': ValueCount, storedValue: UV, valueRowCount: 499}
      - {'@type': ValueCount, storedValue: IJ, valueRowCount: 496}
      - {'@type': ValueCount, storedValue: GH, valueRowCount: 487}
      - {'@type': ValueCount, storedValue: OP, valueRowCount: 485}
      frequentValuesComplete: false
    claim:
    - '@id': tables/order#col-bank-to-description
      '@type': Claim
      statement: The two-letter code of the recipient's bank.
      about: tables/order#col-bank-to
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#order-bank-to]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: bank of the recipient
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/order#col-account-to
    '@type': Column
    name: account_to
    belongsToTable: tables/order
    sqlType: bigint
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: order.account_to
    evidence: [references/database-schema#order]
    altLabel: account of the recipient
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 6471
      nullCount: 0
      distinctCount: 6446
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 399
      maxValue: 99994199
    claim:
    - '@id': tables/order#col-account-to-description
      '@type': Claim
      statement: The account number of the recipient, where each bank has a unique two-letter code.
      about: tables/order#col-account-to
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#order-account-to]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: account of the recipient
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/order#col-amount
    '@type': Column
    name: amount
    belongsToTable: tables/order
    sqlType: real
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: order.amount
    evidence: [references/database-schema#order]
    altLabel: debited amount
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 6471
      nullCount: 0
      distinctCount: 4412
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '1.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '14882.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/order#col-amount-description
      '@type': Claim
      statement: The amount debited from the source account for this order.
      about: tables/order#col-amount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#order-amount]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: debited amount
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/order#col-amount-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The amount debited from the source account is a monetary quantity per order, so summing over orders is meaningful.'
      about: tables/order#col-amount
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#order, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/order#col-k-symbol
    '@type': Column
    name: k_symbol
    belongsToTable: tables/order
    sqlType: text
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: order.k_symbol
    evidence: [references/database-schema#order]
    altLabel: characterization of the payment
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 6471
      nullCount: 0
      distinctCount: 5
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: ''
      maxValue: UVER
      frequentValue:
      - {'@type': ValueCount, storedValue: SIPO, valueRowCount: 3502}
      - {'@type': ValueCount, storedValue: '', valueRowCount: 1379}
      - {'@type': ValueCount, storedValue: UVER, valueRowCount: 717}
      - {'@type': ValueCount, storedValue: POJISTNE, valueRowCount: 532}
      - {'@type': ValueCount, storedValue: LEASING, valueRowCount: 341}
      frequentValuesComplete: true
    claim:
    - '@id': tables/order#col-k-symbol-description
      '@type': Claim
      statement: purpose of the payment
      about: tables/order#col-k-symbol
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#order-k-symbol]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [order_id]
foreignKey: [mappings/order-account-id-to-account]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 6471
claim:
- '@id': tables/order#row-meaning
  '@type': Claim
  statement: A single row represents one payment order issued from an account to a recipient at another bank.
  about: tables/order
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#order, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/order#table-description
  '@type': Claim
  statement: The table contains payment orders, each identified by a unique order_id and linked to the source account via account_id. Each order specifies the recipient's bank and account, the amount debited, and a purpose code (k_symbol).
  about: tables/order
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#order, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/order#gap-3
  '@type': KnowledgeGap
  label: Unit of order.amount
  description: Which unit does `order.amount` use?
  scope: scopes/snapshot-v1
  about: [tables/order#col-amount]
- '@id': tables/order#gap-6
  '@type': KnowledgeGap
  label: Meaning of order.bank_to and trans.bank codes
  description: What do the two-letter codes in `order.bank_to` and `trans.bank` stand for?
  scope: scopes/snapshot-v1
  about: [tables/order#col-bank-to, tables/trans#col-bank]
---

# Table `order`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one payment order issued from an account to a recipient at another bank.
- **table description** (candidate, hypothesized, model-proposal): The table contains payment orders, each identified by a unique order_id and linked to the source account via account_id. Each order specifies the recipient's bank and account, the amount debited, and a purpose code (k_symbol).

Each row is one [payment order](../concepts/payment-order.md) (candidate): A payment order is an order issued from an account to a recipient at another bank, identified by order_id and linked to account_id, with a bank_to, account_to, amount, and k_symbol.

Rows: 6471.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `order_id` | bigint | PK | 0 | 6471 | 29401 | 46338 |  | identifying the unique order (accepted, documented, verbatim) |
| `account_id` | bigint | FK | 0 | 3758 | 1 | 11362 |  | id number of account (accepted, documented, verbatim) <br> refers to concept [account](../concepts/account.md): account from which the order is issued (candidate) |
| `bank_to` | text |  | 0 | 13 | AB | YZ | 10 most frequent of 13 values, 78% of the non-NULL rows: `QR` (531), `YZ` (521), `AB` (519), `WX` (515), `ST` (511), `KL` (500), `UV` (499), `IJ` (496), `GH` (487), `OP` (485) | The two-letter code of the recipient's bank. (candidate, documented, model-extraction, data check not-possible) Quote: “bank of the recipient” |
| `account_to` | bigint |  | 0 | 6446 | 399 | 99994199 |  | The account number of the recipient, where each bank has a unique two-letter code. (candidate, documented, model-extraction, data check not-possible) Quote: “account of the recipient” |
| `amount` | real |  | 0 | 4412 | 1.0 | 14882.0 |  | The amount debited from the source account for this order. (candidate, documented, model-extraction, data check not-possible) Quote: “debited amount” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The amount debited from the source account is a monetary quantity per order, so summing over orders is meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |
| `k_symbol` | text |  | 0 | 5 |  | UVER | all 5 values: `SIPO` (3502), (empty string) (1379), `UVER` (717), `POJISTNE` (532), `LEASING` (341) | purpose of the payment (accepted, documented, verbatim) <br> documented codes: `POJISTNE` = insurance payment; `SIPO` = household payment; `LEASING`; `UVER` = loan payment ([codes with quotes](../values/order-col-k-symbol.md)) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `bank_to`: bank of the recipient; `account_to`: account of the recipient; `amount`: debited amount; `k_symbol`: characterization of the payment

## Relationships

- [order.account_id → account.account_id](../mappings/order-account-id-to-account.md) (accepted, declared): *account* (inverse *orders*), the `account` row is the account from which the order is issued ([account](../concepts/account.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- Which unit does `order.amount` use? Affects: order.amount.
- What do the two-letter codes in `order.bank_to` and `trans.bank` stand for? Affects: order.bank_to, trans.bank.

## Values and rules

- Values: [Codes of order.k_symbol](../values/order-col-k-symbol.md)
