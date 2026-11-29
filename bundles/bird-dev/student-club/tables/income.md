---
type: table
title: income
description: SQLite table income with 6 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/student-club/
'@id': tables/income
'@type': Table
isPartOf: ./
page: tables/income.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://student-club/income
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/income#col-income-id
    '@type': Column
    name: income_id
    belongsToTable: tables/income
    sqlType: TEXT
    position: 1
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: income.income_id
    evidence: [references/database-schema#income]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 36
      nullCount: 0
      distinctCount: 36
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: rec0s9ZrO15zhzUeE
      maxValue: reczYkzM4iPYdi8rh
    claim:
    - '@id': tables/income#col-income-id-description
      '@type': Claim
      statement: A unique identifier for each record of income
      about: tables/income#col-income-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#income-income-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/income#col-date-received
    '@type': Column
    name: date_received
    belongsToTable: tables/income
    sqlType: TEXT
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: income.date_received
    evidence: [references/database-schema#income]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 36
      nullCount: 0
      distinctCount: 29
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '2019-09-01'
      maxValue: '2019-10-31'
      description: Stored as text in the date format YYYY-MM-DD; in the first 36 non-NULL values.
    claim:
    - '@id': tables/income#col-date-received-description
      '@type': Claim
      statement: the date that the fund received
      about: tables/income#col-date-received
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#income-date-received]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/income#col-amount
    '@type': Column
    name: amount
    belongsToTable: tables/income
    sqlType: INTEGER
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: income.amount
    evidence: [references/database-schema#income]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 36
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 50
      maxValue: 3000
      frequentValue:
      - {'@type': ValueCount, storedValue: 50, valueRowCount: 33}
      - {'@type': ValueCount, storedValue: 200, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 1000, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: 3000, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/income#col-amount-description
      '@type': Claim
      statement: amount of funds
      about: tables/income#col-amount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#income-amount]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/income#col-amount-unit
      '@type': Claim
      statement: 'Unit: dollar'
      about: tables/income#col-amount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#income-amount]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: the unit is dollar
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/income#col-amount-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The amount is a receipt of funds in dollars, so summing over rows gives the total funds received.'
      about: tables/income#col-amount
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#income, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/income#col-source
    '@type': Column
    name: source
    belongsToTable: tables/income
    sqlType: TEXT
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: income.source
    evidence: [references/database-schema#income]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 36
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Dues
      maxValue: Sponsorship
      frequentValue:
      - {'@type': ValueCount, storedValue: Dues, valueRowCount: 33}
      - {'@type': ValueCount, storedValue: Fundraising, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: School Appropration, valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Sponsorship, valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/income#col-source-description
      '@type': Claim
      statement: A value indicating where the funds come from such as dues, or the annual university allocation
      about: tables/income#col-source
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#income-source]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/income#col-notes
    '@type': Column
    name: notes
    belongsToTable: tables/income
    sqlType: TEXT
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: income.notes
    evidence: [references/database-schema#income]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 36
      nullCount: 33
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Ad revenue for use on flyers used to advertise upcoming events.
      maxValue: Secured donations to help pay for speaker gifts.
      frequentValue:
      - {'@type': ValueCount, storedValue: Ad revenue for use on flyers used to advertise upcoming events., valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Annual funding from Student Government., valueRowCount: 1}
      - {'@type': ValueCount, storedValue: Secured donations to help pay for speaker gifts., valueRowCount: 1}
      frequentValuesComplete: true
    claim:
    - '@id': tables/income#col-notes-description
      '@type': Claim
      statement: A free-text value giving any needed details about the receipt of funds
      about: tables/income#col-notes
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#income-notes]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/income#col-link-to-member
    '@type': Column
    name: link_to_member
    belongsToTable: tables/income
    sqlType: TEXT
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: income.link_to_member
    evidence: [references/database-schema#income]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 36
      nullCount: 3
      distinctCount: 31
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: rec1x5zBFIqoOuPW8
      maxValue: recxBj3tjKTGHqucS
    claim:
    - '@id': tables/income#col-link-to-member-description
      '@type': Claim
      statement: A reference to the member associated with this income record, likely the member who paid or is responsible for the income.
      about: tables/income#col-link-to-member
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#income, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [income_id]
foreignKey: [mappings/income-link-to-member-to-member]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 36
claim:
- '@id': tables/income#row-meaning
  '@type': Claim
  statement: A single row records one receipt of funds into the club, including the date, amount, source, optional notes, and the member who is linked to that receipt.
  about: tables/income
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#income, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/income#table-description
  '@type': Claim
  statement: The income table logs all money received by the student club, with each row representing a distinct income event. It records the date the funds were received, the amount, the source of the funds, optional notes, and a link to a member. The table appears to track both regular membership dues and other income sources such as fundraising, sponsorship, and school appropriations.
  about: tables/income
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#income, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `income`

- **row meaning** (candidate, hypothesized, model-proposal): A single row records one receipt of funds into the club, including the date, amount, source, optional notes, and the member who is linked to that receipt.
- **table description** (candidate, hypothesized, model-proposal): The income table logs all money received by the student club, with each row representing a distinct income event. It records the date the funds were received, the amount, the source of the funds, optional notes, and a link to a member. The table appears to track both regular membership dues and other income sources such as fundraising, sponsorship, and school appropriations.

Each row is one [income receipt](../concepts/income-receipt.md) (candidate): An income receipt is a fund received by the club on a date, with an amount, source, optional notes, and a linked member.

Rows: 36.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `income_id` | TEXT | PK | 0 | 36 | rec0s9ZrO15zhzUeE | reczYkzM4iPYdi8rh |  | A unique identifier for each record of income (accepted, documented, verbatim) |
| `date_received` | TEXT |  | 0 | 29 | 2019-09-01 | 2019-10-31 |  | the date that the fund received (accepted, documented, verbatim) |
| `amount` | INTEGER |  | 0 | 4 | 50 | 3000 | all 4 values: `50` (33), `200` (1), `1000` (1), `3000` (1) | amount of funds (accepted, documented, verbatim) <br> Unit: dollar (candidate, documented, model-extraction, data check not-possible) Quote: “the unit is dollar” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. The amount is a receipt of funds in dollars, so summing over rows gives the total funds received. (candidate, hypothesized, model-proposal, data check not-possible) |
| `source` | TEXT |  | 0 | 4 | Dues | Sponsorship | all 4 values: `Dues` (33), `Fundraising` (1), `School Appropration` (1), `Sponsorship` (1) | A value indicating where the funds come from such as dues, or the annual university allocation (accepted, documented, verbatim) |
| `notes` | TEXT |  | 33 | 3 | Ad revenue for use on flyers used to adv… | Secured donations to help pay for speake… | all 3 values: `Ad revenue for use on flyers used to advertise upcoming events.` (1), `Annual funding from Student Government.` (1), `Secured donations to help pay for speaker gifts.` (1) | A free-text value giving any needed details about the receipt of funds (accepted, documented, verbatim) |
| `link_to_member` | TEXT | FK | 3 | 31 | rec1x5zBFIqoOuPW8 | recxBj3tjKTGHqucS |  | A reference to the member associated with this income record, likely the member who paid or is responsible for the income. (candidate, hypothesized, model-proposal) <br> refers to concept [member](../concepts/member.md): member associated with the income record (candidate); a member is named by `member.first_name`, `member.last_name` |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `date_received`: Stored as text in the date format YYYY-MM-DD; in the first 36 non-NULL values.

## Relationships

- [income.link_to_member → member.member_id](../mappings/income-link-to-member-to-member.md) (accepted, declared): *associated member* (inverse *income records*), the `member` row is the member associated with the income record ([member](../concepts/member.md))
