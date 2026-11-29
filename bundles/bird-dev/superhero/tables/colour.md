---
type: table
title: colour
description: SQLite table colour with 2 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/superhero/
'@id': tables/colour
'@type': Table
isPartOf: ./
page: tables/colour.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://superhero/colour
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/colour#col-id
    '@type': Column
    name: id
    belongsToTable: tables/colour
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: colour.id
    evidence: [references/database-schema#colour]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 35
      nullCount: 0
      distinctCount: 35
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 35
    claim:
    - '@id': tables/colour#col-id-description
      '@type': Claim
      statement: the unique identifier of the color
      about: tables/colour#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#colour-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/colour#col-colour
    '@type': Column
    name: colour
    belongsToTable: tables/colour
    sqlType: TEXT
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: colour.colour
    evidence: [references/database-schema#colour]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 35
      nullCount: 0
      distinctCount: 35
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Amber
      maxValue: Yellow/Red
    claim:
    - '@id': tables/colour#col-colour-description
      '@type': Claim
      statement: the color of the superhero's skin/eye/hair/etc
      about: tables/colour#col-colour
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#colour-colour]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [id]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 35
claim:
- '@id': tables/colour#row-meaning
  '@type': Claim
  statement: A single row represents one distinct colour value used to describe a superhero's appearance.
  about: tables/colour
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#colour, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/colour#table-description
  '@type': Claim
  statement: The table appears to be a lookup or reference table listing possible colour values for superhero attributes such as skin, eye, or hair. Each row pairs a unique identifier with a colour name. The colour column contains textual colour names, some of which combine two colours with a slash.
  about: tables/colour
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#colour, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `colour`

- **row meaning** (candidate, hypothesized, model-proposal): A single row represents one distinct colour value used to describe a superhero's appearance.
- **table description** (candidate, hypothesized, model-proposal): The table appears to be a lookup or reference table listing possible colour values for superhero attributes such as skin, eye, or hair. Each row pairs a unique identifier with a colour name. The colour column contains textual colour names, some of which combine two colours with a slash.

Each row is one [colour](../concepts/colour.md) (candidate): A distinct colour value used to describe a superhero's appearance. Named by `colour`.

Rows: 35.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `id` | INTEGER | PK | 0 | 35 | 1 | 35 |  | the unique identifier of the color (accepted, documented, verbatim) |
| `colour` | TEXT |  | 0 | 35 | Amber | Yellow/Red |  | the color of the superhero's skin/eye/hair/etc (accepted, documented, verbatim) <br> names concept [colour](../concepts/colour.md): the colour value (candidate) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [superhero.eye_colour_id → colour.id](../mappings/superhero-eye-colour-id-to-colour.md) (accepted, declared): *eye colour* (inverse *superheroes with this eye colour*), the `colour` row is the eye colour of the superhero ([colour](../concepts/colour.md))
- [superhero.hair_colour_id → colour.id](../mappings/superhero-hair-colour-id-to-colour.md) (accepted, declared): *hair colour* (inverse *superheroes with this hair colour*), the `colour` row is the hair colour of the superhero ([colour](../concepts/colour.md))
- [superhero.skin_colour_id → colour.id](../mappings/superhero-skin-colour-id-to-colour.md) (accepted, declared): *skin colour* (inverse *superheroes with this skin colour*), the `colour` row is the skin colour of the superhero ([colour](../concepts/colour.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`superhero`](../tables/superhero.md) to [`alignment`](../tables/alignment.md), [`gender`](../tables/gender.md), [`publisher`](../tables/publisher.md), [`race`](../tables/race.md); `superhero` rows per `colour` row that has any (`superhero.eye_colour_id`: 35.7 on average; `superhero.hair_colour_id`: 28.8 on average; `superhero.skin_colour_id`: 46.9 on average).
