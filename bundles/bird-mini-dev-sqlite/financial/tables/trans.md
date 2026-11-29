---
type: table
title: trans
description: SQLite table trans with 10 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-sqlite/financial/
'@id': tables/trans
'@type': Table
isPartOf: ./
page: tables/trans.md
generated: {'@id': activities/build-bird-mini-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://financial/trans
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/trans#col-trans-id
    '@type': Column
    name: trans_id
    belongsToTable: tables/trans
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: trans.trans_id
    evidence: [references/database-schema#trans]
    primaryKeyPosition: 1
    semanticRole: identifier
    altLabel: transaction id
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1056320
      nullCount: 0
      distinctCount: 1056320
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 3682987
    claim:
    - '@id': tables/trans#col-trans-id-description
      '@type': Claim
      statement: A unique identifier for each transaction.
      about: tables/trans#col-trans-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#trans-trans-id]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: transaction id
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/trans#col-account-id
    '@type': Column
    name: account_id
    belongsToTable: tables/trans
    sqlType: INTEGER
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: trans.account_id
    evidence: [references/database-schema#trans]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1056320
      nullCount: 0
      distinctCount: 4500
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 11382
    claim:
    - '@id': tables/trans#col-account-id-description
      '@type': Claim
      statement: The identifier of the account on which the transaction occurred.
      about: tables/trans#col-account-id
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#trans, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/trans#col-date
    '@type': Column
    name: date
    belongsToTable: tables/trans
    sqlType: DATE
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:date
    label: trans.date
    evidence: [references/database-schema#trans]
    semanticRole: time
    altLabel: date of transaction
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1056320
      nullCount: 0
      distinctCount: 2191
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '1993-01-01'
      maxValue: '1998-12-31'
      description: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/trans#col-date-description
      '@type': Claim
      statement: The date on which the transaction occurred.
      about: tables/trans#col-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#trans-date]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: date of transaction
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/trans#col-type
    '@type': Column
    name: type
    belongsToTable: tables/trans
    sqlType: TEXT
    position: 4
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: trans.type
    evidence: [references/database-schema#trans]
    altLabel: +/- transaction
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1056320
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: PRIJEM
      maxValue: VYDAJ
      frequentValue:
      - {'@type': ValueCount, storedValue: VYDAJ, valueRowCount: 634571}
      - {'@type': ValueCount, storedValue: PRIJEM, valueRowCount: 405083}
      - {'@type': ValueCount, storedValue: VYBER, valueRowCount: 16666}
      frequentValuesComplete: true
    claim:
    - '@id': tables/trans#col-type-description
      '@type': Claim
      statement: Indicates whether the transaction is a credit (PRIJEM) or a withdrawal (VYDAJ).
      about: tables/trans#col-type
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#trans-type]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: +/- transaction
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/trans#col-operation
    '@type': Column
    name: operation
    belongsToTable: tables/trans
    sqlType: TEXT
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: trans.operation
    evidence: [references/database-schema#trans]
    altLabel: mode of transaction
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1056320
      nullCount: 183114
      distinctCount: 5
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: PREVOD NA UCET
      maxValue: VYBER KARTOU
      frequentValue:
      - {'@type': ValueCount, storedValue: VYBER, valueRowCount: 434918}
      - {'@type': ValueCount, storedValue: PREVOD NA UCET, valueRowCount: 208283}
      - {'@type': ValueCount, storedValue: VKLAD, valueRowCount: 156743}
      - {'@type': ValueCount, storedValue: PREVOD Z UCTU, valueRowCount: 65226}
      - {'@type': ValueCount, storedValue: VYBER KARTOU, valueRowCount: 8036}
      frequentValuesComplete: true
    claim:
    - '@id': tables/trans#col-operation-description
      '@type': Claim
      statement: Describes the mode of the transaction, such as cash withdrawal, credit card withdrawal, cash deposit, collection from another bank, or remittance to another bank.
      about: tables/trans#col-operation
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#trans-operation]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: mode of transaction
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/trans#col-amount
    '@type': Column
    name: amount
    belongsToTable: tables/trans
    sqlType: INTEGER
    position: 6
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: trans.amount
    evidence: [references/database-schema#trans]
    altLabel: amount of money
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1056320
      nullCount: 0
      distinctCount: 35890
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 87400
    claim:
    - '@id': tables/trans#col-amount-description
      '@type': Claim
      statement: The amount of money involved in the transaction.
      about: tables/trans#col-amount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#trans-amount]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: amount of money
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/trans#col-amount-unit
      '@type': Claim
      statement: 'Unit: USD'
      about: tables/trans#col-amount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#trans-amount]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: Unit：USD
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/trans#col-amount-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The amount is the money involved in a single transaction, so summing amounts over rows gives the total transaction value.'
      about: tables/trans#col-amount
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#trans, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/trans#col-balance
    '@type': Column
    name: balance
    belongsToTable: tables/trans
    sqlType: INTEGER
    position: 7
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: trans.balance
    evidence: [references/database-schema#trans]
    altLabel: balance after transaction
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1056320
      nullCount: 0
      distinctCount: 111042
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: -41126
      maxValue: 209637
    claim:
    - '@id': tables/trans#col-balance-description
      '@type': Claim
      statement: The account balance after the transaction was applied.
      about: tables/trans#col-balance
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#trans-balance]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: balance after transaction
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/trans#col-balance-unit
      '@type': Claim
      statement: 'Unit: USD'
      about: tables/trans#col-balance
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#trans-balance]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: Unit：USD
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/trans#col-balance-aggregation
      '@type': Claim
      statement: 'Aggregation: semi-additive over `date` per `account_id`: each row holds the value at one `date`, so a SUM over several `date` values adds the same entity more than once; which `date` a question means is not stated here. The balance is the account state after each transaction, so summing it over transactions would double count the same money.'
      about: tables/trans#col-balance
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#trans, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 1056320
        validValueCount: 594656
        invalidValueCount: 461664
        sqlQuery: WITH k AS (SELECT COUNT(*) OVER (PARTITION BY "account_id", "date") AS c FROM "trans" WHERE "balance" IS NOT NULL) SELECT COUNT(*), COALESCE(SUM(CASE WHEN c = 1 THEN 1 ELSE 0 END), 0) FROM k
        description: 'Rows that are the only row for their `account_id`, `date`: one state per entity and point.'
      aggregation: semi-additive
      aggregatedOver: tables/trans#col-date
      aggregatedPer: [tables/trans#col-account-id]
      cumulative: false
      assessment: {'@type': Assessment, supportState: unknown, rationale: 'The data check holds for 594656 of 1056320 tested; too few to confirm, too many to reject.'}
  - '@id': tables/trans#col-k-symbol
    '@type': Column
    name: k_symbol
    belongsToTable: tables/trans
    sqlType: TEXT
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: trans.k_symbol
    evidence: [references/database-schema#trans]
    altLabel: characterization of the transaction
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1056320
      nullCount: 481881
      distinctCount: 8
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: ' '
      maxValue: UVER
      frequentValue:
      - {'@type': ValueCount, storedValue: UROK, valueRowCount: 183114}
      - {'@type': ValueCount, storedValue: SLUZBY, valueRowCount: 155832}
      - {'@type': ValueCount, storedValue: SIPO, valueRowCount: 118065}
      - {'@type': ValueCount, storedValue: ' ', valueRowCount: 53433}
      - {'@type': ValueCount, storedValue: DUCHOD, valueRowCount: 30338}
      - {'@type': ValueCount, storedValue: POJISTNE, valueRowCount: 18500}
      - {'@type': ValueCount, storedValue: UVER, valueRowCount: 13580}
      - {'@type': ValueCount, storedValue: SANKC. UROK, valueRowCount: 1577}
      frequentValuesComplete: true
    claim:
    - '@id': tables/trans#col-k-symbol-description
      '@type': Claim
      statement: A characterization of the transaction, such as interest credited, payment for statement, household payment, old-age pension, loan payment, or sanction interest.
      about: tables/trans#col-k-symbol
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#trans-k-symbol]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: characterization of the transaction
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/trans#col-bank
    '@type': Column
    name: bank
    belongsToTable: tables/trans
    sqlType: TEXT
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: trans.bank
    evidence: [references/database-schema#trans]
    altLabel: bank of the partner
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1056320
      nullCount: 782812
      distinctCount: 13
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: AB
      maxValue: YZ
      frequentValue:
      - {'@type': ValueCount, storedValue: QR, valueRowCount: 22285}
      - {'@type': ValueCount, storedValue: AB, valueRowCount: 21720}
      - {'@type': ValueCount, storedValue: ST, valueRowCount: 21711}
      - {'@type': ValueCount, storedValue: YZ, valueRowCount: 21582}
      - {'@type': ValueCount, storedValue: GH, valueRowCount: 21499}
      - {'@type': ValueCount, storedValue: EF, valueRowCount: 21293}
      - {'@type': ValueCount, storedValue: KL, valueRowCount: 21234}
      - {'@type': ValueCount, storedValue: UV, valueRowCount: 21167}
      - {'@type': ValueCount, storedValue: OP, valueRowCount: 21094}
      - {'@type': ValueCount, storedValue: IJ, valueRowCount: 20525}
      frequentValuesComplete: false
    claim:
    - '@id': tables/trans#col-bank-description
      '@type': Claim
      statement: The bank of the partner involved in the transaction, identified by a unique two-letter code.
      about: tables/trans#col-bank
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#trans-bank]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: bank of the partner
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/trans#col-account
    '@type': Column
    name: account
    belongsToTable: tables/trans
    sqlType: INTEGER
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: trans.account
    evidence: [references/database-schema#trans]
    altLabel: account of the partner
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 1056320
      nullCount: 760931
      distinctCount: 7665
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 99994199
    claim:
    - '@id': tables/trans#col-account-description
      '@type': Claim
      statement: The account number of the partner involved in the transaction.
      about: tables/trans#col-account
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#trans-account]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: account of the partner
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [trans_id]
foreignKey: [mappings/trans-account-id-to-account]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 1056320
claim:
- '@id': tables/trans#row-meaning
  '@type': Claim
  statement: A single row represents one transaction on a bank account, recording the date, type, operation, amount, balance, and optionally the partner bank and account.
  about: tables/trans
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#trans, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/trans#table-description
  '@type': Claim
  statement: The table contains all transactions for accounts in the financial database. Each transaction is linked to an account via account_id and includes the transaction date, type (credit or withdrawal), operation mode, amount, and resulting balance. Optional fields describe the transaction's purpose (k_symbol) and the partner bank and account for transfers.
  about: tables/trans
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#trans, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `trans`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one transaction on a bank account, recording the date, type, operation, amount, balance, and optionally the partner bank and account.
- **table description** (candidate, hypothesized, model-proposal): The table contains all transactions for accounts in the financial database. Each transaction is linked to an account via account_id and includes the transaction date, type (credit or withdrawal), operation mode, amount, and resulting balance. Optional fields describe the transaction's purpose (k_symbol) and the partner bank and account for transfers.

Each row is one [transaction](../concepts/transaction.md) (candidate): A transaction is a transaction on a bank account, identified by trans_id and linked to account_id, recording the date, type, operation, amount, balance, and optionally the partner bank and account.

Rows: 1056320.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `trans_id` | INTEGER | PK | 0 | 1056320 | 1 | 3682987 |  | A unique identifier for each transaction. (candidate, documented, model-extraction, data check not-possible) Quote: “transaction id” |
| `account_id` | INTEGER | FK | 0 | 4500 | 1 | 11382 |  | The identifier of the account on which the transaction occurred. (candidate, hypothesized, model-proposal) <br> refers to concept [account](../concepts/account.md): account on which the transaction occurred (candidate) |
| `date` | DATE |  | 0 | 2191 | 1993-01-01 | 1998-12-31 |  | The date on which the transaction occurred. (candidate, documented, model-extraction, data check not-possible) Quote: “date of transaction” |
| `type` | TEXT |  | 0 | 3 | PRIJEM | VYDAJ | all 3 values: `VYDAJ` (634571), `PRIJEM` (405083), `VYBER` (16666) | Indicates whether the transaction is a credit (PRIJEM) or a withdrawal (VYDAJ). (candidate, documented, model-extraction, data check not-possible) Quote: “+/- transaction” <br> documented codes: `PRIJEM` = credit; `VYDAJ` = withdrawal ([codes with quotes](../values/trans-col-type.md)) |
| `operation` | TEXT |  | 183114 | 5 | PREVOD NA UCET | VYBER KARTOU | all 5 values: `VYBER` (434918), `PREVOD NA UCET` (208283), `VKLAD` (156743), `PREVOD Z UCTU` (65226), `VYBER KARTOU` (8036) | Describes the mode of the transaction, such as cash withdrawal, credit card withdrawal, cash deposit, collection from another bank, or remittance to another bank. (candidate, documented, model-extraction, data check not-possible) Quote: “mode of transaction” <br> documented codes: `VYBER KARTOU` = credit card withdrawal; `VKLAD` = credit in cash; `PREVOD Z UCTU` = collection from another bank; `VYBER` = withdrawal in cash; `PREVOD NA UCET` = remittance to another bank ([codes with quotes](../values/trans-col-operation.md)) |
| `amount` | INTEGER |  | 0 | 35890 | 0 | 87400 |  | The amount of money involved in the transaction. (candidate, documented, model-extraction, data check not-possible) Quote: “amount of money” <br> Unit: USD (candidate, documented, model-extraction, data check not-possible) Quote: “Unit：USD” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The amount is the money involved in a single transaction, so summing amounts over rows gives the total transaction value. (candidate, hypothesized, model-proposal, data check not-possible) |
| `balance` | INTEGER |  | 0 | 111042 | -41126 | 209637 |  | The account balance after the transaction was applied. (candidate, documented, model-extraction, data check not-possible) Quote: “balance after transaction” <br> Unit: USD (candidate, documented, model-extraction, data check not-possible) Quote: “Unit：USD” <br> Aggregation: semi-additive over `date` per `account_id`: each row holds the value at one `date`, so a SUM over several `date` values adds the same entity more than once; which `date` a question means is not stated here. The balance is the account state after each transaction, so summing it over transactions would double count the same money. (candidate, hypothesized, model-proposal, data check not-possible: 594656 of 1056320 hold (Rows that are the only row for their `account_id`, `date`: one state per entity and point)) Note: The data check holds for 594656 of 1056320 tested; too few to confirm, too many to reject. |
| `k_symbol` | TEXT |  | 481881 | 8 |   | UVER | all 8 values: `UROK` (183114), `SLUZBY` (155832), `SIPO` (118065), ` ` (53433), `DUCHOD` (30338), `POJISTNE` (18500), `UVER` (13580), `SANKC. UROK` (1577) | A characterization of the transaction, such as interest credited, payment for statement, household payment, old-age pension, loan payment, or sanction interest. (candidate, documented, model-extraction, data check not-possible) Quote: “characterization of the transaction” <br> documented codes: `POJISTNE` = insurrance payment; `SLUZBY` = payment for statement; `UROK` = interest credited; `SANKC. UROK` = sanction interest if negative balance; `SIPO` = household; `DUCHOD` = old-age pension; `UVER` = loan payment ([codes with quotes](../values/trans-col-k-symbol.md)) |
| `bank` | TEXT |  | 782812 | 13 | AB | YZ | 10 most frequent of 13 values, 78% of the non-NULL rows: `QR` (22285), `AB` (21720), `ST` (21711), `YZ` (21582), `GH` (21499), `EF` (21293), `KL` (21234), `UV` (21167), `OP` (21094), `IJ` (20525) | The bank of the partner involved in the transaction, identified by a unique two-letter code. (candidate, documented, model-extraction, data check not-possible) Quote: “bank of the partner” |
| `account` | INTEGER |  | 760931 | 7665 | 0 | 99994199 |  | The account number of the partner involved in the transaction. (candidate, documented, model-extraction, data check not-possible) Quote: “account of the partner” |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `date`: Stored as text in the date format YYYY-MM-DD; in the first 1000 non-NULL values.

Documented alternative names: `trans_id`: transaction id; `date`: date of transaction; `type`: +/- transaction; `operation`: mode of transaction; `amount`: amount of money; `balance`: balance after transaction; `k_symbol`: characterization of the transaction; `bank`: bank of the partner; `account`: account of the partner

## Relationships

- [trans.account_id → account.account_id](../mappings/trans-account-id-to-account.md) (accepted, declared): *account* (inverse *transactions*), the `account` row is the account on which the transaction occurred ([account](../concepts/account.md))

## Values and rules

- Values: [Codes of trans.k_symbol](../values/trans-col-k-symbol.md)
- Values: [Codes of trans.operation](../values/trans-col-operation.md)
- Values: [Codes of trans.type](../values/trans-col-type.md)
