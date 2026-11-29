---
type: table
title: rulings
description: MySQL table rulings with 4 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/card-games/
'@id': tables/rulings
'@type': Table
isPartOf: ./
page: tables/rulings.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: mysql://card-games/rulings
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/rulings#col-id
    '@type': Column
    name: id
    belongsToTable: tables/rulings
    sqlType: int
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: rulings.id
    evidence: [references/database-schema#rulings]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 87769
      nullCount: 0
      distinctCount: 87769
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 1
      maxValue: 87769
    claim:
    - '@id': tables/rulings#col-id-description
      '@type': Claim
      statement: unique id identifying this ruling
      about: tables/rulings#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#rulings-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/rulings#col-date
    '@type': Column
    name: date
    belongsToTable: tables/rulings
    sqlType: date
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:date
    label: rulings.date
    evidence: [references/database-schema#rulings]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 87769
      nullCount: 0
      distinctCount: 109
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: '2004-10-04'
      maxValue: '2021-02-05'
    claim:
    - '@id': tables/rulings#col-date-description
      '@type': Claim
      statement: The date on which the ruling was issued or published.
      about: tables/rulings#col-date
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#rulings, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/rulings#col-text
    '@type': Column
    name: text
    belongsToTable: tables/rulings
    sqlType: text
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: rulings.text
    evidence: [references/database-schema#rulings]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 87769
      nullCount: 0
      distinctCount: 19593
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: +1/+1 counters on The Ozolith have no effect unless it becomes a creature. Keyword counters on The Ozolith will grant it keywords that may have no practical effect. For example, flying on a noncreature artifact is just strange, but hexproof on a noncreatu
      maxValue: “You” refers to the controller of Curiosity, which may be different from the controller of the enchanted creature. “An opponent” refers to an opponent of Curiosity’s controller.
      foldedDistinctCount: 19590
      collationDistinctCount: 19590
      comparisonCollation: utf8mb4_0900_ai_ci
    claim:
    - '@id': tables/rulings#col-text-description
      '@type': Claim
      statement: description about this ruling
      about: tables/rulings#col-text
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#rulings-text]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/rulings#col-uuid
    '@type': Column
    name: uuid
    belongsToTable: tables/rulings
    sqlType: varchar(256)
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: rulings.uuid
    evidence: [references/database-schema#rulings]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 87769
      nullCount: 0
      distinctCount: 26141
      sampled: false
      profileTemplate: kordp:column-profile-mysql
      minValue: 00010d56-fe38-5e35-8aed-518019aa36a5
      maxValue: fffbc95a-c4d1-56aa-8653-8a7c71fe19ce
    claim:
    - '@id': tables/rulings#col-uuid-description
      '@type': Claim
      statement: The UUID of the card to which this ruling applies, referencing the cards table.
      about: tables/rulings#col-uuid
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#rulings, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 87769
claim:
- '@id': tables/rulings#row-meaning
  '@type': Claim
  statement: Each row represents one official ruling or clarification about a specific card, identified by the card's UUID.
  about: tables/rulings
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#rulings, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/rulings#table-description
  '@type': Claim
  statement: The table stores rulings that provide additional rules text or clarifications for cards. Each ruling is linked to a card via the uuid foreign key, and includes the date the ruling was issued and the ruling text. Multiple rulings can exist for the same card.
  about: tables/rulings
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#rulings, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `rulings`

- **row meaning** (candidate, hypothesized, model-proposal): Each row represents one official ruling or clarification about a specific card, identified by the card's UUID.
- **table description** (candidate, hypothesized, model-proposal): The table stores rulings that provide additional rules text or clarifications for cards. Each ruling is linked to a card via the uuid foreign key, and includes the date the ruling was issued and the ruling text. Multiple rulings can exist for the same card.

Each row is one [card ruling](../concepts/card-ruling.md) (candidate): A card ruling is an official ruling or clarification about a specific card, recorded with a date and text.

Rows: 87769.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | int | PK | 0 | 87769 | 1 | 87769 |  | unique id identifying this ruling (accepted, documented, verbatim) |
| `date` | date |  | 0 | 109 | 2004-10-04 | 2021-02-05 |  | The date on which the ruling was issued or published. (candidate, hypothesized, model-proposal) |
| `text` | text |  | 0 | 19593 | +1/+1 counters on The Ozolith have no ef… | “You” refers to the controller of Curios… |  | description about this ruling (accepted, documented, verbatim) |
| `uuid` | varchar(256) | ref | 0 | 26141 | 00010d56-fe38-5e35-8aed-518019aa36a5 | fffbc95a-c4d1-56aa-8653-8a7c71fe19ce |  | The UUID of the card to which this ruling applies, referencing the cards table. (candidate, hypothesized, model-proposal) <br> refers to concept [card](../concepts/card.md): Card to which this ruling applies (candidate); a card is named by `cards.name` |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

Values that differ only in case or surrounding spaces: `text` has 19593 distinct values, 19590 when case and surrounding spaces are ignored; MySQL compares `text` under its collation utf8mb4_0900_ai_ci, in which `=`, `IN`, `GROUP BY` and `DISTINCT` treat its 19593 stored values as 19590 (case and accents ignored). Where the collation merges spellings, a filter or GROUP BY treats them as one value; everywhere else SQL compares the stored strings. That they mean the same is not documented.

## Relationships

- [rulings.uuid → cards.uuid](../mappings/rulings-uuid-to-cards.md) (accepted, original-schema): *card* (inverse *rulings*), the `cards` row is the Card to which this ruling applies ([card](../concepts/card.md))
