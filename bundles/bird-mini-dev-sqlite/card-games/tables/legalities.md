---
type: table
title: legalities
description: SQLite table legalities with 4 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-sqlite/card-games/
'@id': tables/legalities
'@type': Table
isPartOf: ./
page: tables/legalities.md
generated: {'@id': activities/build-bird-mini-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://card-games/legalities
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/legalities#col-id
    '@type': Column
    name: id
    belongsToTable: tables/legalities
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: legalities.id
    evidence: [references/database-schema#legalities]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 427907
      nullCount: 0
      distinctCount: 427907
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 427907
    claim:
    - '@id': tables/legalities#col-id-description
      '@type': Claim
      statement: unique id identifying this legality
      about: tables/legalities#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#legalities-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/legalities#col-format
    '@type': Column
    name: format
    belongsToTable: tables/legalities
    sqlType: TEXT
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: legalities.format
    evidence: [references/database-schema#legalities]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 427907
      nullCount: 0
      distinctCount: 15
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: brawl
      maxValue: vintage
      frequentValue:
      - {'@type': ValueCount, storedValue: commander, valueRowCount: 55576}
      - {'@type': ValueCount, storedValue: legacy, valueRowCount: 55576}
      - {'@type': ValueCount, storedValue: vintage, valueRowCount: 55576}
      - {'@type': ValueCount, storedValue: duel, valueRowCount: 55544}
      - {'@type': ValueCount, storedValue: modern, valueRowCount: 40774}
      - {'@type': ValueCount, storedValue: penny, valueRowCount: 38159}
      - {'@type': ValueCount, storedValue: pauper, valueRowCount: 22784}
      - {'@type': ValueCount, storedValue: pioneer, valueRowCount: 22346}
      - {'@type': ValueCount, storedValue: premodern, valueRowCount: 20721}
      - {'@type': ValueCount, storedValue: gladiator, valueRowCount: 16568}
      frequentValuesComplete: false
    claim:
    - '@id': tables/legalities#col-format-description
      '@type': Claim
      statement: format of play
      about: tables/legalities#col-format
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#legalities-format]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/legalities#col-status
    '@type': Column
    name: status
    belongsToTable: tables/legalities
    sqlType: TEXT
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: legalities.status
    evidence: [references/database-schema#legalities]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 427907
      nullCount: 0
      distinctCount: 3
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Banned
      maxValue: Restricted
      frequentValue:
      - {'@type': ValueCount, storedValue: Legal, valueRowCount: 424958}
      - {'@type': ValueCount, storedValue: Banned, valueRowCount: 2313}
      - {'@type': ValueCount, storedValue: Restricted, valueRowCount: 636}
      frequentValuesComplete: true
    claim:
    - '@id': tables/legalities#col-status-description
      '@type': Claim
      statement: The status of the card in the given format, with values including legal, banned, and restricted.
      about: tables/legalities#col-status
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#legalities-status]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: '• legal

        • banned

        • restricted'
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/legalities#col-uuid
    '@type': Column
    name: uuid
    belongsToTable: tables/legalities
    sqlType: TEXT
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: legalities.uuid
    evidence: [references/database-schema#legalities]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 427907
      nullCount: 0
      distinctCount: 55608
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 00010d56-fe38-5e35-8aed-518019aa36a5
      maxValue: fffdd333-3789-5104-a8be-37be199a2cb1
    claim:
    - '@id': tables/legalities#col-uuid-description
      '@type': Claim
      statement: The identifier of the card to which this legality record applies, referencing the cards table.
      about: tables/legalities#col-uuid
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#legalities, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [id]
foreignKey: [mappings/legalities-uuid-to-cards]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 427907
claim:
- '@id': tables/legalities#row-meaning
  '@type': Claim
  statement: A row represents the legal status of a specific card (identified by uuid) in a particular format of play.
  about: tables/legalities
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#legalities, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/legalities#table-description
  '@type': Claim
  statement: This table records the legality of cards across various play formats. Each row links a card to a format and indicates whether the card is legal, banned, or restricted in that format. The table likely serves as a reference for which cards are allowed in each format.
  about: tables/legalities
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#legalities, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `legalities`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents the legal status of a specific card (identified by uuid) in a particular format of play.
- **table description** (candidate, hypothesized, model-proposal): This table records the legality of cards across various play formats. Each row links a card to a format and indicates whether the card is legal, banned, or restricted in that format. The table likely serves as a reference for which cards are allowed in each format.

Each row is one [card legality](../concepts/card-legality.md) (candidate): A card legality is the legal status of a specific card in a particular format of play.

Rows: 427907.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | INTEGER | PK | 0 | 427907 | 1 | 427907 |  | unique id identifying this legality (accepted, documented, verbatim) |
| `format` | TEXT |  | 0 | 15 | brawl | vintage | 10 most frequent of 15 values, 89% of the non-NULL rows: `commander` (55576), `legacy` (55576), `vintage` (55576), `duel` (55544), `modern` (40774), `penny` (38159), `pauper` (22784), `pioneer` (22346), `premodern` (20721), `gladiator` (16568) | format of play (accepted, documented, verbatim) |
| `status` | TEXT |  | 0 | 3 | Banned | Restricted | all 3 values: `Legal` (424958), `Banned` (2313), `Restricted` (636) | The status of the card in the given format, with values including legal, banned, and restricted. (candidate, documented, model-extraction, data check not-possible) Quote: “• legal • banned • restricted” <br> documented codes: `Legal`; `Banned`; `Restricted` ([codes with quotes](../values/legalities-col-status.md)) |
| `uuid` | TEXT | FK | 0 | 55608 | 00010d56-fe38-5e35-8aed-518019aa36a5 | fffdd333-3789-5104-a8be-37be199a2cb1 |  | The identifier of the card to which this legality record applies, referencing the cards table. (candidate, hypothesized, model-proposal) <br> refers to concept [card](../concepts/card.md): Card to which this legality record applies (candidate); a card is named by `cards.name` |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [legalities.uuid → cards.uuid](../mappings/legalities-uuid-to-cards.md) (accepted, declared): *card* (inverse *legalities*), the `cards` row is the Card to which this legality record applies ([card](../concepts/card.md))

## Values and rules

- Values: [Codes of legalities.status](../values/legalities-col-status.md)
