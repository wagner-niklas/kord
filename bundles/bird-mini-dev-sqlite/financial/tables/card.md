---
type: table
title: card
description: SQLite table card with 4 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-sqlite/financial/
'@id': tables/card
'@type': Table
isPartOf: ./
page: tables/card.md
generated: {'@id': activities/build-bird-mini-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://financial/card
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/card#col-card-id
    '@type': Column
    name: card_id
    belongsToTable: tables/card
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: card.card_id
    evidence: [references/database-schema#card]
    primaryKeyPosition: 1
    semanticRole: identifier
    altLabel: credit card id
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 892
      nullCount: 0
      distinctCount: 892
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 1247
    claim:
    - '@id': tables/card#col-card-id-description
      '@type': Claim
      statement: id number of credit card
      about: tables/card#col-card-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#card-card-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/card#col-disp-id
    '@type': Column
    name: disp_id
    belongsToTable: tables/card
    sqlType: INTEGER
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: card.disp_id
    evidence: [references/database-schema#card]
    semanticRole: reference
    altLabel: disposition id
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 892
      nullCount: 0
      distinctCount: 892
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 9
      maxValue: 13660
    claim:
    - '@id': tables/card#col-disp-id-description
      '@type': Claim
      statement: The disposition id, which references the disposition table and identifies the disposition associated with the credit card.
      about: tables/card#col-disp-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#card-disp-id]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: disposition id
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/card#col-type
    '@type': Column
    name: type
    belongsToTable: tables/card
    sqlType: TEXT
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: card.type
    evidence: [references/database-schema#card]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 892
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: classic
      maxValue: junior
      frequentValue:
      - {'@type': ValueCount, storedValue: classic, valueRowCount: 659}
      - {'@type': ValueCount, storedValue: junior, valueRowCount: 145}
      - {'@type': ValueCount, storedValue: gold, valueRowCount: 88}
      frequentValuesComplete: true
    claim:
    - '@id': tables/card#col-type-description
      '@type': Claim
      statement: type of credit card
      about: tables/card#col-type
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#card-type]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/card#col-issued
    '@type': Column
    name: issued
    belongsToTable: tables/card
    sqlType: DATE
    position: 4
    required: true
    declaredNotNull: true
    datatype: xsd:date
    label: card.issued
    evidence: [references/database-schema#card]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 892
      nullCount: 0
      distinctCount: 607
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '1993-11-07'
      maxValue: '1998-12-29'
      description: Stored as text in the date format YYYY-MM-DD; in the first 892 non-NULL values.
    claim:
    - '@id': tables/card#col-issued-description
      '@type': Claim
      statement: the date when the credit card issued
      about: tables/card#col-issued
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#card-issued]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [card_id]
foreignKey: [mappings/card-disp-id-to-disp]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 892
claim:
- '@id': tables/card#row-meaning
  '@type': Claim
  statement: A single row represents one credit card issued to a client's disposition.
  about: tables/card
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#card, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/card#table-description
  '@type': Claim
  statement: The table contains credit cards, each linked to a disposition (disp_id) and characterized by a type and an issue date. The type values indicate the class of the card, and the issued date records when the card was issued.
  about: tables/card
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#card, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `card`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one credit card issued to a client's disposition.
- **table description** (candidate, hypothesized, model-proposal): The table contains credit cards, each linked to a disposition (disp_id) and characterized by a type and an issue date. The type values indicate the class of the card, and the issued date records when the card was issued.

Each row is one [credit card](../concepts/credit-card.md) (candidate): A credit card is a card issued to a client's disposition, identified by card_id and linked to disp_id, with a type and an issue date.

Rows: 892.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `card_id` | INTEGER | PK | 0 | 892 | 1 | 1247 |  | id number of credit card (accepted, documented, verbatim) |
| `disp_id` | INTEGER | FK | 0 | 892 | 9 | 13660 |  | The disposition id, which references the disposition table and identifies the disposition associated with the credit card. (candidate, documented, model-extraction, data check not-possible) Quote: “disposition id” <br> refers to concept [disposition](../concepts/disposition.md): disposition to which the credit card is issued (candidate) |
| `type` | TEXT |  | 0 | 3 | classic | junior | all 3 values: `classic` (659), `junior` (145), `gold` (88) | type of credit card (accepted, documented, verbatim) <br> documented codes: `junior` = junior class of credit card; `classic` = standard class of credit card; `gold` = high-level credit card ([codes with quotes](../values/card-col-type.md)) |
| `issued` | DATE |  | 0 | 607 | 1993-11-07 | 1998-12-29 |  | the date when the credit card issued (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `issued`: Stored as text in the date format YYYY-MM-DD; in the first 892 non-NULL values.

Documented alternative names: `card_id`: credit card id; `disp_id`: disposition id

## Relationships

- [card.disp_id → disp.disp_id](../mappings/card-disp-id-to-disp.md) (accepted, declared): *disposition* (inverse *cards*), the `disp` row is the disposition to which the credit card is issued ([disposition](../concepts/disposition.md))

## Values and rules

- Values: [Codes of card.type](../values/card-col-type.md)
