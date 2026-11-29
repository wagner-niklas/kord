---
type: table
title: expense
description: MySQL table expense with 7 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/student-club/
'@id': tables/expense
'@type': Table
isPartOf: ./
page: tables/expense.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: mysql://student-club/expense
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/expense#col-expense-id
    '@type': Column
    name: expense_id
    belongsToTable: tables/expense
    sqlType: varchar(256)
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: expense.expense_id
    evidence: [references/database-schema#expense]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 32
      nullCount: 0
      distinctCount: 32
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: rec017x6R3hQqkLAo
      maxValue: recytertXPNtYtkC3
    claim:
    - '@id': tables/expense#col-expense-id-description
      '@type': Claim
      statement: unique id of income
      about: tables/expense#col-expense-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#expense-expense-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The description ''unique id of income'' contradicts the column name and table context; the column is an expense identifier, not an income identifier.'}
  - '@id': tables/expense#col-expense-description
    '@type': Column
    name: expense_description
    belongsToTable: tables/expense
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: expense.expense_description
    evidence: [references/database-schema#expense]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 32
      nullCount: 0
      distinctCount: 12
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: Alumni Glass
      maxValue: Water, cookies, chips
    claim:
    - '@id': tables/expense#col-expense-description-description
      '@type': Claim
      statement: A textual description of what the money was spend for
      about: tables/expense#col-expense-description
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#expense-expense-description]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/expense#col-expense-date
    '@type': Column
    name: expense_date
    belongsToTable: tables/expense
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: expense.expense_date
    evidence: [references/database-schema#expense]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 32
      nullCount: 0
      distinctCount: 17
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '2019-08-20'
      maxValue: '2019-11-19'
      description: Stored as text in the date format YYYY-MM-DD; in the first 32 non-NULL values.
    claim:
    - '@id': tables/expense#col-expense-date-description
      '@type': Claim
      statement: The date the expense was incurred
      about: tables/expense#col-expense-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#expense-expense-date]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/expense#col-expense-date-format
      '@type': Claim
      statement: 'Format: YYYY-MM-DD'
      about: tables/expense#col-expense-date
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#expense-expense-date]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: 'value description: e.g. YYYY-MM-DD'
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 32
        validValueCount: 32
        invalidValueCount: 0
        sqlQuery: SELECT COUNT(`expense_date`), COALESCE(SUM(CASE WHEN REGEXP_LIKE(CAST(`expense_date` AS CHAR CHARACTER SET utf8mb4) COLLATE utf8mb4_0900_bin, '^[0-9][0-9][0-9][0-9]\\-[0-9][0-9]\\-[0-9][0-9]$', 'c') THEN 1 ELSE 0 END), 0) FROM `expense`
        description: Character-pattern check on every non-NULL value; not a calendar validity check.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/expense#col-cost
    '@type': Column
    name: cost
    belongsToTable: tables/expense
    sqlType: double
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: expense.cost
    evidence: [references/database-schema#expense]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 32
      nullCount: 0
      distinctCount: 21
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: {'@value': '6.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '295.12', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/expense#col-cost-description
      '@type': Claim
      statement: The dollar amount of the expense
      about: tables/expense#col-cost
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#expense-cost]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/expense#col-cost-unit
      '@type': Claim
      statement: 'Unit: dollar'
      about: tables/expense#col-cost
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#expense-cost]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: 'value description: the unit is dollar'
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/expense#col-cost-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The cost is the dollar amount of an individual expense, so summing costs across expense rows gives the total amount spent.'
      about: tables/expense#col-cost
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#expense, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/expense#col-approved
    '@type': Column
    name: approved
    belongsToTable: tables/expense
    sqlType: text
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: expense.approved
    evidence: [references/database-schema#expense]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 32
      nullCount: 1
      distinctCount: 1
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 'true'
      maxValue: 'true'
      frequentValue:
      - {'@type': ValueCount, storedValue: 'true', valueRowCount: 31}
      frequentValuesComplete: true
    claim:
    - '@id': tables/expense#col-approved-description
      '@type': Claim
      statement: A true or false value indicating if the expense was approved
      about: tables/expense#col-approved
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#expense-approved]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/expense#col-link-to-member
    '@type': Column
    name: link_to_member
    belongsToTable: tables/expense
    sqlType: varchar(256)
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: expense.link_to_member
    evidence: [references/database-schema#expense]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 32
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: rec4BLdZHS2Blfp4v
      maxValue: recro8T1MPMwRadVH
      frequentValue:
      - {'@type': ValueCount, storedValue: rec4BLdZHS2Blfp4v, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: recD078PnS3x2doBe, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: recro8T1MPMwRadVH, valueRowCount: 9}
      frequentValuesComplete: true
    claim:
    - '@id': tables/expense#col-link-to-member-description
      '@type': Claim
      statement: The member who incurred the expense
      about: tables/expense#col-link-to-member
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#expense-link-to-member]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/expense#col-link-to-budget
    '@type': Column
    name: link_to_budget
    belongsToTable: tables/expense
    sqlType: varchar(256)
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: expense.link_to_budget
    evidence: [references/database-schema#expense]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 32
      nullCount: 0
      distinctCount: 24
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: rec0QmEc3cSQFQ6V2
      maxValue: reczf4LoOK6z7oOec
    claim:
    - '@id': tables/expense#col-link-to-budget-description
      '@type': Claim
      statement: The unique identifier of the record in the Budget table that indicates the expected total expenditure for a given category and event.
      about: tables/expense#col-link-to-budget
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#expense-link-to-budget]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [expense_id]
foreignKey: [mappings/expense-link-to-budget-to-budget, mappings/expense-link-to-member-to-member]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 32
claim:
- '@id': tables/expense#row-meaning
  '@type': Claim
  statement: A single row represents one expense incurred by a member, with a description, date, cost, approval status, and links to the member and budget.
  about: tables/expense
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#expense, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/expense#table-description
  '@type': Claim
  statement: The expense table records individual expenses made by club members, each linked to a member and a budget item. It contains details such as the expense description, date, cost, and whether the expense was approved. The table appears to track spending for club activities and events.
  about: tables/expense
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#expense, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `expense`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one expense incurred by a member, with a description, date, cost, approval status, and links to the member and budget.
- **table description** (candidate, hypothesized, model-proposal): The expense table records individual expenses made by club members, each linked to a member and a budget item. It contains details such as the expense description, date, cost, and whether the expense was approved. The table appears to track spending for club activities and events.

Each row is one [expense](../concepts/expense.md) (candidate): An expense is a cost incurred by a member on a date, with a description and approval status, linked to a budget.

Rows: 32.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `expense_id` | varchar(256) | PK | 0 | 32 | rec017x6R3hQqkLAo | recytertXPNtYtkC3 |  | unique id of income (accepted, documented, verbatim) Note: Critic: The description 'unique id of income' contradicts the column name and table context; the column is an expense identifier, not an income identifier. |
| `expense_description` | text |  | 0 | 12 | Alumni Glass | Water, cookies, chips |  | A textual description of what the money was spend for (accepted, documented, verbatim) |
| `expense_date` | text |  | 0 | 17 | 2019-08-20 | 2019-11-19 |  | The date the expense was incurred (accepted, documented, verbatim) <br> Format: YYYY-MM-DD (accepted, documented, model-extraction, data check passed on all 32 non-NULL values, 0 not matching) Quote: “value description: e.g. YYYY-MM-DD” |
| `cost` | double |  | 0 | 21 | 6.0 | 295.12 |  | The dollar amount of the expense (accepted, documented, verbatim) <br> Unit: dollar (candidate, documented, model-extraction, data check not-possible) Quote: “value description: the unit is dollar” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The cost is the dollar amount of an individual expense, so summing costs across expense rows gives the total amount spent. (candidate, hypothesized, model-proposal, data check not-possible) |
| `approved` | text |  | 1 | 1 | true | true | the only value: `true` (31) | A true or false value indicating if the expense was approved (accepted, documented, verbatim) <br> documented codes: `true`; `false` (candidate) ([codes with quotes](../values/expense-col-approved.md)) |
| `link_to_member` | varchar(256) | FK | 0 | 3 | rec4BLdZHS2Blfp4v | recro8T1MPMwRadVH | all 3 values: `rec4BLdZHS2Blfp4v` (12), `recD078PnS3x2doBe` (11), `recro8T1MPMwRadVH` (9) | The member who incurred the expense (accepted, documented, verbatim) <br> refers to concept [member](../concepts/member.md): member who incurred the expense (candidate); a member is named by `member.first_name`, `member.last_name` |
| `link_to_budget` | varchar(256) | FK | 0 | 24 | rec0QmEc3cSQFQ6V2 | reczf4LoOK6z7oOec |  | The unique identifier of the record in the Budget table that indicates the expected total expenditure for a given category and event. (accepted, documented, verbatim) <br> refers to concept [budget entry](../concepts/budget-entry.md): budget entry that indicates expected total expenditure for a category and event (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `expense_date`: Stored as text in the date format YYYY-MM-DD; in the first 32 non-NULL values.

## Relationships

- [expense.link_to_budget → budget.budget_id](../mappings/expense-link-to-budget-to-budget.md) (accepted, declared): *budget entry* (inverse *expenses*), the `budget` row is the budget entry that indicates expected total expenditure for a category and event ([budget entry](../concepts/budget-entry.md))
- [expense.link_to_member → member.member_id](../mappings/expense-link-to-member-to-member.md) (accepted, declared): *expense incurrer* (inverse *expenses*), the `member` row is the member who incurred the expense ([member](../concepts/member.md))

## Values and rules

- Values: [Codes of expense.approved](../values/expense-col-approved.md)
