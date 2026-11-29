---
type: table
title: loan
description: SQLite table loan with 7 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/financial/
'@id': tables/loan
'@type': Table
isPartOf: ./
page: tables/loan.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://financial/loan
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/loan#col-loan-id
    '@type': Column
    name: loan_id
    belongsToTable: tables/loan
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: loan.loan_id
    evidence: [references/database-schema#loan]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 682
      nullCount: 0
      distinctCount: 682
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 4959
      maxValue: 7308
    claim:
    - '@id': tables/loan#col-loan-id-description
      '@type': Claim
      statement: the id number identifying the loan data
      about: tables/loan#col-loan-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#loan-loan-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/loan#col-account-id
    '@type': Column
    name: account_id
    belongsToTable: tables/loan
    sqlType: INTEGER
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: loan.account_id
    evidence: [references/database-schema#loan]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 682
      nullCount: 0
      distinctCount: 682
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 2
      maxValue: 11362
    claim:
    - '@id': tables/loan#col-account-id-description
      '@type': Claim
      statement: the id number identifying the account
      about: tables/loan#col-account-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#loan-account-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/loan#col-date
    '@type': Column
    name: date
    belongsToTable: tables/loan
    sqlType: DATE
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:date
    label: loan.date
    evidence: [references/database-schema#loan]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 682
      nullCount: 0
      distinctCount: 559
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '1993-07-05'
      maxValue: '1998-12-08'
      description: Stored as text in the date format YYYY-MM-DD; in the first 682 non-NULL values.
    claim:
    - '@id': tables/loan#col-date-description
      '@type': Claim
      statement: the date when the loan is approved
      about: tables/loan#col-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#loan-date]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/loan#col-amount
    '@type': Column
    name: amount
    belongsToTable: tables/loan
    sqlType: INTEGER
    position: 4
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: loan.amount
    evidence: [references/database-schema#loan]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 682
      nullCount: 0
      distinctCount: 645
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 4980
      maxValue: 590820
    claim:
    - '@id': tables/loan#col-amount-description
      '@type': Claim
      statement: approved amount
      about: tables/loan#col-amount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#loan-amount]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/loan#col-amount-unit
      '@type': Claim
      statement: 'Unit: US dollar'
      about: tables/loan#col-amount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#loan-amount]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: unit：US dollar
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/loan#col-amount-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The approved loan amount is a quantity that can be summed across loans to get total approved amounts.'
      about: tables/loan#col-amount
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#loan, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/loan#col-duration
    '@type': Column
    name: duration
    belongsToTable: tables/loan
    sqlType: INTEGER
    position: 5
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: loan.duration
    evidence: [references/database-schema#loan]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 682
      nullCount: 0
      distinctCount: 5
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 12
      maxValue: 60
      frequentValue:
      - {'@type': ValueCount, storedValue: 60, valueRowCount: 145}
      - {'@type': ValueCount, storedValue: 24, valueRowCount: 138}
      - {'@type': ValueCount, storedValue: 48, valueRowCount: 138}
      - {'@type': ValueCount, storedValue: 12, valueRowCount: 131}
      - {'@type': ValueCount, storedValue: 36, valueRowCount: 130}
      frequentValuesComplete: true
    claim:
    - '@id': tables/loan#col-duration-description
      '@type': Claim
      statement: loan duration
      about: tables/loan#col-duration
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#loan-duration]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/loan#col-duration-unit
      '@type': Claim
      statement: 'Unit: month'
      about: tables/loan#col-duration
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#loan-duration]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: unit：month
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/loan#col-duration-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Loan duration in months is a quantity that can be summed across loans to get total loan-months.'
      about: tables/loan#col-duration
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#loan, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/loan#col-payments
    '@type': Column
    name: payments
    belongsToTable: tables/loan
    sqlType: REAL
    position: 6
    required: true
    declaredNotNull: true
    datatype: xsd:double
    label: loan.payments
    evidence: [references/database-schema#loan]
    altLabel: monthly payments
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 682
      nullCount: 0
      distinctCount: 577
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: {'@value': '304.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '9910.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/loan#col-payments-description
      '@type': Claim
      statement: The monthly payments for the loan, as indicated by the expanded name.
      about: tables/loan#col-payments
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#loan-payments]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: monthly payments
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/loan#col-payments-unit
      '@type': Claim
      statement: 'Unit: month'
      about: tables/loan#col-payments
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#loan-payments]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: unit：month
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/loan#col-payments-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Monthly payment amount is a quantity that can be summed across loans to get total monthly payments.'
      about: tables/loan#col-payments
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#loan, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/loan#col-status
    '@type': Column
    name: status
    belongsToTable: tables/loan
    sqlType: TEXT
    position: 7
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: loan.status
    evidence: [references/database-schema#loan]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 682
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: A
      maxValue: D
      frequentValue:
      - {'@type': ValueCount, storedValue: C, valueRowCount: 403}
      - {'@type': ValueCount, storedValue: A, valueRowCount: 203}
      - {'@type': ValueCount, storedValue: D, valueRowCount: 45}
      - {'@type': ValueCount, storedValue: B, valueRowCount: 31}
      frequentValuesComplete: true
    claim:
    - '@id': tables/loan#col-status-description
      '@type': Claim
      statement: repayment status
      about: tables/loan#col-status
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#loan-status]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [loan_id]
foreignKey: [mappings/loan-account-id-to-account]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 682
claim:
- '@id': tables/loan#row-meaning
  '@type': Claim
  statement: Each row represents a single loan granted to an account, identified by loan_id and linked to an account via account_id.
  about: tables/loan
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#loan, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/loan#table-description
  '@type': Claim
  statement: The loan table contains records of loans, each with an identifier, the account that received the loan, the approval date, the approved amount, the duration, the monthly payments, and the repayment status. The table is linked to the account table through the account_id foreign key.
  about: tables/loan
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#loan, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `loan`

- **row meaning** (candidate, hypothesized, model-proposal): Each row represents a single loan granted to an account, identified by loan_id and linked to an account via account_id.
- **table description** (candidate, hypothesized, model-proposal): The loan table contains records of loans, each with an identifier, the account that received the loan, the approval date, the approved amount, the duration, the monthly payments, and the repayment status. The table is linked to the account table through the account_id foreign key.

Each row is one [loan](../concepts/loan.md) (candidate): A loan is an amount granted to an account on a date, to be repaid over a duration with regular payments and a status.

Rows: 682.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `loan_id` | INTEGER | PK | 0 | 682 | 4959 | 7308 |  | the id number identifying the loan data (accepted, documented, verbatim) |
| `account_id` | INTEGER | FK | 0 | 682 | 2 | 11362 |  | the id number identifying the account (accepted, documented, verbatim) <br> refers to concept [account](../concepts/account.md): account to which the loan is granted (candidate) |
| `date` | DATE |  | 0 | 559 | 1993-07-05 | 1998-12-08 |  | the date when the loan is approved (accepted, documented, verbatim) |
| `amount` | INTEGER |  | 0 | 645 | 4980 | 590820 |  | approved amount (accepted, documented, verbatim) <br> Unit: US dollar (candidate, documented, model-extraction, data check not-possible) Quote: “unit：US dollar” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The approved loan amount is a quantity that can be summed across loans to get total approved amounts. (candidate, hypothesized, model-proposal, data check not-possible) |
| `duration` | INTEGER |  | 0 | 5 | 12 | 60 | all 5 values: `60` (145), `24` (138), `48` (138), `12` (131), `36` (130) | loan duration (accepted, documented, verbatim) <br> Unit: month (candidate, documented, model-extraction, data check not-possible) Quote: “unit：month” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Loan duration in months is a quantity that can be summed across loans to get total loan-months. (candidate, hypothesized, model-proposal, data check not-possible) |
| `payments` | REAL |  | 0 | 577 | 304.0 | 9910.0 |  | The monthly payments for the loan, as indicated by the expanded name. (candidate, documented, model-extraction, data check not-possible) Quote: “monthly payments” <br> Unit: month (candidate, documented, model-extraction, data check not-possible) Quote: “unit：month” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Monthly payment amount is a quantity that can be summed across loans to get total monthly payments. (candidate, hypothesized, model-proposal, data check not-possible) |
| `status` | TEXT |  | 0 | 4 | A | D | all 4 values: `C` (403), `A` (203), `D` (45), `B` (31) | repayment status (accepted, documented, verbatim) <br> documented codes: `A` = contract finished, no problems; `B` = contract finished, loan not paid; `C` = running contract, OK so far; `D` = running contract, client in debt ([codes with quotes](../values/loan-col-status.md)) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `date`: Stored as text in the date format YYYY-MM-DD; in the first 682 non-NULL values.

Documented alternative names: `payments`: monthly payments

## Relationships

- [loan.account_id → account.account_id](../mappings/loan-account-id-to-account.md) (accepted, declared): *account* (inverse *loans*), the `account` row is the account to which the loan is granted ([account](../concepts/account.md))

## Values and rules

- Values: [Codes of loan.status](../values/loan-col-status.md)
