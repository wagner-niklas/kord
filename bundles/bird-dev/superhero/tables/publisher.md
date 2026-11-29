---
type: table
title: publisher
description: SQLite table publisher with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/superhero/
'@id': tables/publisher
'@type': Table
isPartOf: ./
page: tables/publisher.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://superhero/publisher
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/publisher#col-id
    '@type': Column
    name: id
    belongsToTable: tables/publisher
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: publisher.id
    evidence: [references/database-schema#publisher]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25
      nullCount: 0
      distinctCount: 25
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 25
    claim:
    - '@id': tables/publisher#col-id-description
      '@type': Claim
      statement: the unique identifier of the publisher
      about: tables/publisher#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#publisher-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/publisher#col-publisher-name
    '@type': Column
    name: publisher_name
    belongsToTable: tables/publisher
    sqlType: TEXT
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: publisher.publisher_name
    evidence: [references/database-schema#publisher]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 25
      nullCount: 0
      distinctCount: 25
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: ''
      maxValue: Wildstorm
    claim:
    - '@id': tables/publisher#col-publisher-name-description
      '@type': Claim
      statement: the name of the publisher
      about: tables/publisher#col-publisher-name
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#publisher-publisher-name]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 25
claim:
- '@id': tables/publisher#row-meaning
  '@type': Claim
  statement: A single row represents one publisher, identified by a unique integer id and a publisher name.
  about: tables/publisher
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#publisher, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/publisher#table-description
  '@type': Claim
  statement: The table lists publishers of superhero-related content, with each publisher having a unique identifier and a name. The publisher_name column contains the names of various publishers, including some that are not traditional comic book publishers, such as 'George Lucas'.
  about: tables/publisher
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#publisher, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `publisher`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one publisher, identified by a unique integer id and a publisher name.
- **table description** (candidate, hypothesized, model-proposal): The table lists publishers of superhero-related content, with each publisher having a unique identifier and a name. The publisher_name column contains the names of various publishers, including some that are not traditional comic book publishers, such as 'George Lucas'.

Each row is one [publisher](../concepts/publisher.md) (candidate): A publisher of superheroes, identified by a unique integer id and a publisher name. Named by `publisher_name`.

Rows: 25.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | INTEGER | PK | 0 | 25 | 1 | 25 |  | the unique identifier of the publisher (accepted, documented, verbatim) |
| `publisher_name` | TEXT |  | 0 | 25 |  | Wildstorm |  | the name of the publisher (accepted, documented, verbatim) <br> names concept [publisher](../concepts/publisher.md): the name of the publisher (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [superhero.publisher_id → publisher.id](../mappings/superhero-publisher-id-to-publisher.md) (accepted, declared): *publisher* (inverse *superheroes*), the `publisher` row is the publisher of the superhero ([publisher](../concepts/publisher.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`superhero`](../tables/superhero.md) to [`alignment`](../tables/alignment.md), [`colour`](../tables/colour.md), [`gender`](../tables/gender.md), [`race`](../tables/race.md); `superhero` rows per `publisher` row that has any (`superhero.publisher_id`: 29.9 on average).
