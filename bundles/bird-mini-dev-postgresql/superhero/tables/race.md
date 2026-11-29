---
type: table
title: race
description: PostgreSQL table race with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': tables/race
'@type': Table
isPartOf: ./
page: tables/race.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://superhero/race
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/race#col-id
    '@type': Column
    name: id
    belongsToTable: tables/race
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: race.id
    evidence: [references/database-schema#race]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 61
      nullCount: 0
      distinctCount: 61
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 61
    claim:
    - '@id': tables/race#col-id-description
      '@type': Claim
      statement: the unique identifier of the race
      about: tables/race#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#race-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/race#col-race
    '@type': Column
    name: race
    belongsToTable: tables/race
    sqlType: text
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: race.race
    evidence: [references/database-schema#race]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 61
      nullCount: 0
      distinctCount: 61
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '-'
      maxValue: Zombie
    claim:
    - '@id': tables/race#col-race-description
      '@type': Claim
      statement: the race of the superhero
      about: tables/race#col-race
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#race-race]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 61
claim:
- '@id': tables/race#row-meaning
  '@type': Claim
  statement: A single row represents one race category identified by a unique id.
  about: tables/race
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#race, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/race#table-description
  '@type': Claim
  statement: The race table lists distinct race categories for superheroes. Each row pairs a unique identifier with a race name. The race column contains text values such as Alien, Alpha, Amazon, and Android, and also includes a dash ('-') as a value.
  about: tables/race
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#race, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `race`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one race category identified by a unique id.
- **table description** (candidate, hypothesized, model-proposal): The race table lists distinct race categories for superheroes. Each row pairs a unique identifier with a race name. The race column contains text values such as Alien, Alpha, Amazon, and Android, and also includes a dash ('-') as a value.

Each row is one [race](../concepts/race.md) (candidate): A race category identified by a unique id. Named by `race`.

Rows: 61.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | bigint | PK | 0 | 61 | 1 | 61 |  | the unique identifier of the race (accepted, documented, verbatim) |
| `race` | text |  | 0 | 61 | - | Zombie |  | the race of the superhero (accepted, documented, verbatim) <br> names concept [race](../concepts/race.md): the race of the superhero (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [superhero.race_id → race.id](../mappings/superhero-race-id-to-race.md) (accepted, declared): *race* (inverse *superheroes*), the `race` row is the race of the superhero ([race](../concepts/race.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`superhero`](../tables/superhero.md) to [`alignment`](../tables/alignment.md), [`colour`](../tables/colour.md), [`gender`](../tables/gender.md), [`publisher`](../tables/publisher.md); `superhero` rows per `race` row that has any (`superhero.race_id`: 12.2 on average).
