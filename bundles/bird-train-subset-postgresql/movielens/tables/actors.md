---
type: table
title: actors
description: PostgreSQL table actors with 3 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': tables/actors
'@type': Table
isPartOf: ./
page: tables/actors.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://movielens/actors
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/actors#col-actorid
    '@type': Column
    name: actorid
    belongsToTable: tables/actors
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: actors.actorid
    evidence: [references/database-schema#actors]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 98690
      nullCount: 0
      distinctCount: 98690
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 4
      maxValue: 2749386
    claim:
    - '@id': tables/actors#col-actorid-description
      '@type': Claim
      statement: unique identificator number of actors
      about: tables/actors#col-actorid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#actors-actorid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/actors#col-a-gender
    '@type': Column
    name: a_gender
    belongsToTable: tables/actors
    sqlType: text
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: actors.a_gender
    evidence: [references/database-schema#actors]
    altLabel: actor gender
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 98690
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: F
      maxValue: M
      frequentValue:
      - {'@type': ValueCount, storedValue: M, valueRowCount: 65794}
      - {'@type': ValueCount, storedValue: F, valueRowCount: 32896}
      frequentValuesComplete: true
    claim:
    - '@id': tables/actors#col-a-gender-description
      '@type': Claim
      statement: The gender of the actor, with 'M' for male and 'F' for female.
      about: tables/actors#col-a-gender
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#actors-a-gender]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: 'M: male;

        F: female'
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/actors#col-a-quality
    '@type': Column
    name: a_quality
    belongsToTable: tables/actors
    sqlType: bigint
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: actors.a_quality
    evidence: [references/database-schema#actors]
    altLabel: actor quality
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 98690
      nullCount: 0
      distinctCount: 6
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 5
      frequentValue:
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 40193}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 39066}
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 14171}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 4490}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 568}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 202}
      frequentValuesComplete: true
    claim:
    - '@id': tables/actors#col-a-quality-description
      '@type': Claim
      statement: A quality rating for the actor, where higher values are better and lower values are worse.
      about: tables/actors#col-a-quality
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#actors-a-quality]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: higher is better, lower is the worse
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/actors#col-a-quality-scale
      '@type': Claim
      statement: 'Scale: higher is better, lower is the worse'
      about: tables/actors#col-a-quality
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#actors-a-quality]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: higher is better, lower is the worse
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/actors#col-a-quality-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The column is a quality rating on a scale from 0 to 5, so summing ratings across actors is not meaningful.'
      about: tables/actors#col-a-quality
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#actors, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [actorid]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 98690
claim:
- '@id': tables/actors#row-meaning
  '@type': Claim
  statement: A row represents one actor, identified by a unique actor ID, with their gender and a quality rating.
  about: tables/actors
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#actors, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/actors#table-description
  '@type': Claim
  statement: The table contains information about individual actors, including a unique identifier, gender, and a quality score. The gender is recorded as 'M' for male and 'F' for female, and the quality appears to be a rating where higher values are better.
  about: tables/actors
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#actors, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `actors`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents one actor, identified by a unique actor ID, with their gender and a quality rating.
- **table description** (candidate, hypothesized, model-proposal): The table contains information about individual actors, including a unique identifier, gender, and a quality score. The gender is recorded as 'M' for male and 'F' for female, and the quality appears to be a rating where higher values are better.

Each row is one [actor](../concepts/actor.md) (candidate): An actor identified by a unique actor ID, with gender and quality rating.

Rows: 98690.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `actorid` | bigint | PK | 0 | 98690 | 4 | 2749386 |  | unique identificator number of actors (accepted, documented, verbatim) |
| `a_gender` | text |  | 0 | 2 | F | M | all 2 values: `M` (65794), `F` (32896) | The gender of the actor, with 'M' for male and 'F' for female. (candidate, documented, model-extraction, data check not-possible) Quote: “M: male; F: female” <br> documented codes: `M` = male; `F` = female ([codes with quotes](../values/actors-col-a-gender.md)) |
| `a_quality` | bigint |  | 0 | 6 | 0 | 5 | all 6 values: `3` (40193), `4` (39066), `0` (14171), `2` (4490), `5` (568), `1` (202) | A quality rating for the actor, where higher values are better and lower values are worse. (candidate, documented, model-extraction, data check not-possible) Quote: “higher is better, lower is the worse” <br> Scale: higher is better, lower is the worse (candidate, documented, model-extraction, data check not-possible) Quote: “higher is better, lower is the worse” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The column is a quality rating on a scale from 0 to 5, so summing ratings across actors is not meaningful. (candidate, hypothesized, model-proposal, data check not-possible) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `a_gender`: actor gender; `a_quality`: actor quality

## Relationships

- [movies2actors.actorid → actors.actorid](../mappings/movies2actors-actorid-to-actors.md) (accepted, declared): *actor* (inverse *movie assignments*), the `actors` row is the actor assigned to the movie ([actor](../concepts/actor.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`movies2actors`](../tables/movies2actors.md) to [`movies`](../tables/movies.md); `movies2actors` rows per `actors` row that has any (`movies2actors.actorid`: 1.6 on average).

## Values and rules

- Values: [Codes of actors.a_gender](../values/actors-col-a-gender.md)
