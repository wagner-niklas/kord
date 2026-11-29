---
type: table
title: budget
description: PostgreSQL table budget with 7 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': tables/budget
'@type': Table
isPartOf: ./
page: tables/budget.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://student-club/budget
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/budget#col-budget-id
    '@type': Column
    name: budget_id
    belongsToTable: tables/budget
    sqlType: text
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: budget.budget_id
    evidence: [references/database-schema#budget]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 52
      nullCount: 0
      distinctCount: 52
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: rec0QmEc3cSQFQ6V2
      maxValue: recZuCiQzCDAs4zDQ
    claim:
    - '@id': tables/budget#col-budget-id-description
      '@type': Claim
      statement: A unique identifier for the budget entry
      about: tables/budget#col-budget-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#budget-budget-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/budget#col-category
    '@type': Column
    name: category
    belongsToTable: tables/budget
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: budget.category
    evidence: [references/database-schema#budget]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 52
      nullCount: 0
      distinctCount: 5
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Advertisement
      maxValue: Speaker Gifts
      frequentValue:
      - {'@type': ValueCount, storedValue: Food, valueRowCount: 22}
      - {'@type': ValueCount, storedValue: Advertisement, valueRowCount: 15}
      - {'@type': ValueCount, storedValue: Parking, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: Speaker Gifts, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: Club T-Shirts, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/budget#col-category-description
      '@type': Claim
      statement: The area for which the amount is budgeted, such as, advertisement, food, parking
      about: tables/budget#col-category
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#budget-category]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/budget#col-spent
    '@type': Column
    name: spent
    belongsToTable: tables/budget
    sqlType: real
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: budget.spent
    evidence: [references/database-schema#budget]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 52
      nullCount: 0
      distinctCount: 17
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '0.0', '@type': 'xsd:decimal'}
      maxValue: {'@value': '327.07', '@type': 'xsd:decimal'}
      frequentValue:
      - {'@type': ValueCount, storedValue: {'@value': '0.0', '@type': 'xsd:decimal'}, valueRowCount: 28}
      - {'@type': ValueCount, storedValue: {'@value': '6.0', '@type': 'xsd:decimal'}, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: {'@value': '20.2', '@type': 'xsd:decimal'}, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: {'@value': '54.25', '@type': 'xsd:decimal'}, valueRowCount: 3}
      - {'@type': ValueCount, storedValue: {'@value': '13.45', '@type': 'xsd:decimal'}, valueRowCount: 2}
      - {'@type': ValueCount, storedValue: {'@value': '67.81', '@type': 'xsd:decimal'}, valueRowCount: 2}
      frequentValuesComplete: false
    claim:
    - '@id': tables/budget#col-spent-description
      '@type': Claim
      statement: The total amount spent in the budgeted category for an event.
      about: tables/budget#col-spent
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#budget-spent]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/budget#col-spent-unit
      '@type': Claim
      statement: 'Unit: dollar'
      about: tables/budget#col-spent
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#budget-spent]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: the unit is dollar.
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/budget#col-spent-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The total amount spent in a budgeted category for an event is a quantity that can be summed across rows of the same category and event.'
      about: tables/budget#col-spent
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#budget, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/budget#col-remaining
    '@type': Column
    name: remaining
    belongsToTable: tables/budget
    sqlType: real
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:double
    label: budget.remaining
    evidence: [references/database-schema#budget]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 52
      nullCount: 0
      distinctCount: 22
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: {'@value': '-24.25', '@type': 'xsd:decimal'}
      maxValue: {'@value': '150.0', '@type': 'xsd:decimal'}
    claim:
    - '@id': tables/budget#col-remaining-description
      '@type': Claim
      statement: A value calculated as the amount budgeted minus the amount spent
      about: tables/budget#col-remaining
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#budget-remaining]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/budget#col-remaining-unit
      '@type': Claim
      statement: 'Unit: dollar'
      about: tables/budget#col-remaining
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#budget-remaining]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: the unit is dollar
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/budget#col-remaining-scale
      '@type': Claim
      statement: 'Scale: If the remaining < 0, it means that the cost has exceeded the budget.'
      about: tables/budget#col-remaining
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#budget-remaining]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: If the remaining < 0, it means that the cost has exceeded the budget.
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/budget#col-remaining-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The remaining balance is calculated as amount budgeted minus amount spent, so summing it over rows would not represent a meaningful total.'
      about: tables/budget#col-remaining
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#budget, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: failed
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 24
        validValueCount: 0
        invalidValueCount: 24
        sqlQuery: SELECT COUNT(*), COALESCE(SUM(CASE WHEN ABS("remaining" - 1 * CAST("amount" AS DOUBLE PRECISION) / "spent") <= 0.001 * GREATEST(1, ABS("remaining")) THEN 1 ELSE 0 END), 0), COALESCE(SUM(CASE WHEN ABS("remaining" - 100 * CAST("amount" AS DOUBLE PRECISION) / "spent") <= 0.001 * GREATEST(1, ABS("remaining")) THEN 1 ELSE 0 END), 0), COALESCE(SUM(CASE WHEN "amount" <> 0 THEN 1 ELSE 0 END), 0) FROM "budget" WHERE "remaining" IS NOT NULL AND "amount" IS NOT NULL AND "spent" IS NOT NULL AND "spent" <> 0
        description: Rows where `remaining` equals `amount` / `spent` within 0.1% relative (0 rows fit the plain quotient, 0 the quotient times 100); rows with a NULL or zero denominator are not tested.
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown, rationale: The data contradict the ratio `amount` / `spent` (0 of 24 tested hold); it is left out.}
  - '@id': tables/budget#col-amount
    '@type': Column
    name: amount
    belongsToTable: tables/budget
    sqlType: bigint
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: budget.amount
    evidence: [references/database-schema#budget]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 52
      nullCount: 0
      distinctCount: 9
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 10
      maxValue: 350
      frequentValue:
      - {'@type': ValueCount, storedValue: 150, valueRowCount: 14}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: 20, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: 25, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: 55, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: 75, valueRowCount: 7}
      - {'@type': ValueCount, storedValue: 155, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 300, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 350, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/budget#col-amount-description
      '@type': Claim
      statement: The amount budgeted for the specified category and event
      about: tables/budget#col-amount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#budget-amount]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/budget#col-amount-unit
      '@type': Claim
      statement: 'Unit: dollar'
      about: tables/budget#col-amount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#budget-amount]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: the unit is dollar
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/budget#col-amount-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The amount budgeted for a category and event is a quantity that can be summed across rows of the same category and event.'
      about: tables/budget#col-amount
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#budget, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/budget#col-event-status
    '@type': Column
    name: event_status
    belongsToTable: tables/budget
    sqlType: text
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: budget.event_status
    evidence: [references/database-schema#budget]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 52
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Closed
      maxValue: Planning
      frequentValue:
      - {'@type': ValueCount, storedValue: Open, valueRowCount: 23}
      - {'@type': ValueCount, storedValue: Closed, valueRowCount: 22}
      - {'@type': ValueCount, storedValue: Planning, valueRowCount: 7}
      frequentValuesComplete: true
    claim:
    - '@id': tables/budget#col-event-status-description
      '@type': Claim
      statement: the status of the event
      about: tables/budget#col-event-status
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#budget-event-status]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/budget#col-link-to-event
    '@type': Column
    name: link_to_event
    belongsToTable: tables/budget
    sqlType: text
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: budget.link_to_event
    evidence: [references/database-schema#budget]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 52
      nullCount: 0
      distinctCount: 23
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: rec0akZnLLpGUloLH
      maxValue: reczhS8wix6Kzbp9P
    claim:
    - '@id': tables/budget#col-link-to-event-description
      '@type': Claim
      statement: The unique identifier of the event to which the budget line applies.
      about: tables/budget#col-link-to-event
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#budget-link-to-event]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [budget_id]
foreignKey: [mappings/budget-link-to-event-to-event]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 52
claim:
- '@id': tables/budget#row-meaning
  '@type': Claim
  statement: Each row represents a budget entry for a specific category and event, recording the budgeted amount, amount spent, and remaining balance.
  about: tables/budget
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#budget, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/budget#table-description
  '@type': Claim
  statement: The budget table contains budget lines for events, each associated with a category and an event. It tracks the amount budgeted, the amount spent, and the remaining amount, along with the event's status. The table links to the event table via the link_to_event column.
  about: tables/budget
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#budget, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `budget`

- **row meaning** (candidate, hypothesized, model-proposal): Each row represents a budget entry for a specific category and event, recording the budgeted amount, amount spent, and remaining balance.
- **table description** (candidate, hypothesized, model-proposal): The budget table contains budget lines for events, each associated with a category and an event. It tracks the amount budgeted, the amount spent, and the remaining amount, along with the event's status. The table links to the event table via the link_to_event column.

Each row is one [budget entry](../concepts/budget-entry.md) (candidate): A budget entry for a specific category and event, recording budgeted amount, spent amount, and remaining balance.

Rows: 52.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `budget_id` | text | PK | 0 | 52 | rec0QmEc3cSQFQ6V2 | recZuCiQzCDAs4zDQ |  | A unique identifier for the budget entry (accepted, documented, verbatim) |
| `category` | text |  | 0 | 5 | Advertisement | Speaker Gifts | all 5 values: `Food` (22), `Advertisement` (15), `Parking` (7), `Speaker Gifts` (7), `Club T-Shirts` (1) | The area for which the amount is budgeted, such as, advertisement, food, parking (accepted, documented, verbatim) |
| `spent` | real |  | 0 | 17 | 0.0 | 327.07 | 6 most frequent of 17 values, 78% of the non-NULL rows: `0.0` (28), `6.0` (3), `20.2` (3), `54.25` (3), `13.45` (2), `67.81` (2) | The total amount spent in the budgeted category for an event. (accepted, documented, verbatim) <br> Unit: dollar (candidate, documented, model-extraction, data check not-possible) Quote: “the unit is dollar.” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The total amount spent in a budgeted category for an event is a quantity that can be summed across rows of the same category and event. (candidate, hypothesized, model-proposal, data check not-possible) |
| `remaining` | real |  | 0 | 22 | -24.25 | 150.0 |  | A value calculated as the amount budgeted minus the amount spent (accepted, documented, verbatim) <br> Unit: dollar (candidate, documented, model-extraction, data check not-possible) Quote: “the unit is dollar” <br> Scale: If the remaining < 0, it means that the cost has exceeded the budget. (candidate, documented, model-extraction, data check not-possible) Quote: “If the remaining < 0, it means that the cost has exceeded the budget.” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The remaining balance is calculated as amount budgeted minus amount spent, so summing it over rows would not represent a meaningful total. (candidate, hypothesized, model-proposal, data check failed: 0 of 24 hold (Rows where `remaining` equals `amount` / `spent` within 0.1% relative (0 rows fit the plain quotient, 0 the quotient times 100); rows with a NULL or zero denominator are not tested)) Note: The data contradict the ratio `amount` / `spent` (0 of 24 tested hold); it is left out. |
| `amount` | bigint |  | 0 | 9 | 10 | 350 | all 9 values: `150` (14), `10` (7), `20` (7), `25` (7), `55` (7), `75` (7), `155` (1), `300` (1), `350` (1) | The amount budgeted for the specified category and event (accepted, documented, verbatim) <br> Unit: dollar (candidate, documented, model-extraction, data check not-possible) Quote: “the unit is dollar” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The amount budgeted for a category and event is a quantity that can be summed across rows of the same category and event. (candidate, hypothesized, model-proposal, data check not-possible) |
| `event_status` | text |  | 0 | 3 | Closed | Planning | all 3 values: `Open` (23), `Closed` (22), `Planning` (7) | the status of the event (accepted, documented, verbatim) <br> documented codes: `Closed` = It means that the event is closed. The spent and the remaining won't change anymore.; `Open` = It means that the event is already opened. The spent and the remaining will change with new expenses.; `Planning` = The event is not started yet but is planning. The spent and the remaining won't change at this stage. ([codes with quotes](../values/budget-col-event-status.md)) |
| `link_to_event` | text | FK | 0 | 23 | rec0akZnLLpGUloLH | reczhS8wix6Kzbp9P |  | The unique identifier of the event to which the budget line applies. (accepted, documented, verbatim) <br> refers to concept [event](../concepts/event.md): event to which the budget line applies (candidate); a event is named by `event.event_name` |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [budget.link_to_event → event.event_id](../mappings/budget-link-to-event-to-event.md) (accepted, declared): *budgeted event* (inverse *budget entries*), the `event` row is the event to which the budget line applies ([event](../concepts/event.md))
- [expense.link_to_budget → budget.budget_id](../mappings/expense-link-to-budget-to-budget.md) (accepted, declared): *budget entry* (inverse *expenses*), the `budget` row is the budget entry that indicates expected total expenditure for a category and event ([budget entry](../concepts/budget-entry.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`expense`](../tables/expense.md) to [`member`](../tables/member.md); `expense` rows per `budget` row that has any (`expense.link_to_budget`: 1.3 on average).

## Values and rules

- Values: [Codes of budget.event_status](../values/budget-col-event-status.md)
- Rule: [amount = spent + remaining](../rules/amount-spent-remaining.md)
- Rule: [cost exceeds budget](../rules/cost-exceeds-budget.md)
- Rule: [remaining](../rules/remaining.md)
