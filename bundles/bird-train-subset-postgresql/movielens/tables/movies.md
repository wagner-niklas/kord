---
type: table
title: movies
description: PostgreSQL table movies with 5 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': tables/movies
'@type': Table
isPartOf: ./
page: tables/movies.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://movielens/movies
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/movies#col-movieid
    '@type': Column
    name: movieid
    belongsToTable: tables/movies
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: movies.movieid
    evidence: [references/database-schema#movies]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3832
      nullCount: 0
      distinctCount: 3832
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1672052
      maxValue: 2593313
    claim:
    - '@id': tables/movies#col-movieid-description
      '@type': Claim
      statement: unique identifier number of movies
      about: tables/movies#col-movieid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#movies-movieid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/movies#col-year
    '@type': Column
    name: year
    belongsToTable: tables/movies
    sqlType: bigint
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: movies.year
    evidence: [references/database-schema#movies]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3832
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 4
      frequentValue:
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 2723}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 749}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 310}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 50}
      frequentValuesComplete: true
    claim:
    - '@id': tables/movies#col-year-description
      '@type': Claim
      statement: The year column appears to be an ordinal category indicating the relative recency of the movie's publication, with higher values meaning newer published dates.
      about: tables/movies#col-year
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#movies-year]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: '4: newest;


        1: oldest


        higher value means newer published date'
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/movies#col-year-scale
      '@type': Claim
      statement: 'Scale: higher value means newer published date'
      about: tables/movies#col-year
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#movies-year]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: higher value means newer published date
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/movies#col-isenglish
    '@type': Column
    name: isenglish
    belongsToTable: tables/movies
    sqlType: text
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: movies.isenglish
    evidence: [references/database-schema#movies]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3832
      nullCount: 0
      distinctCount: 2
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: F
      maxValue: T
      frequentValue:
      - {'@type': ValueCount, storedValue: T, valueRowCount: 3411}
      - {'@type': ValueCount, storedValue: F, valueRowCount: 421}
      frequentValuesComplete: true
    claim:
    - '@id': tables/movies#col-isenglish-description
      '@type': Claim
      statement: The isEnglish column is a flag indicating whether the movie is in English, with 'T' for true and 'F' for false.
      about: tables/movies#col-isenglish
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#movies, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/movies#col-country
    '@type': Column
    name: country
    belongsToTable: tables/movies
    sqlType: text
    position: 4
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: movies.country
    evidence: [references/database-schema#movies]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3832
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: France
      maxValue: USA
      frequentValue:
      - {'@type': ValueCount, storedValue: USA, valueRowCount: 2725}
      - {'@type': ValueCount, storedValue: other, valueRowCount: 531}
      - {'@type': ValueCount, storedValue: UK, valueRowCount: 384}
      - {'@type': ValueCount, storedValue: France, valueRowCount: 192}
      frequentValuesComplete: true
    claim:
    - '@id': tables/movies#col-country-description
      '@type': Claim
      statement: The country column indicates the country of origin of the movie, with values such as USA, UK, France, and other.
      about: tables/movies#col-country
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#movies, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/movies#col-runningtime
    '@type': Column
    name: runningtime
    belongsToTable: tables/movies
    sqlType: bigint
    position: 5
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: movies.runningtime
    evidence: [references/database-schema#movies]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 3832
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 3
      frequentValue:
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 1297}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 1261}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 1221}
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 53}
      frequentValuesComplete: true
    claim:
    - '@id': tables/movies#col-runningtime-description
      '@type': Claim
      statement: The runningtime column holds a categorical value representing the movie's running time.
      about: tables/movies#col-runningtime
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#movies, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: unknown}
  primaryKey: [movieid]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 3832
claim:
- '@id': tables/movies#row-meaning
  '@type': Claim
  statement: Each row represents a movie identified by a unique movieid, with attributes for its release year category, English-language flag, country, and running time category.
  about: tables/movies
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#movies, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/movies#table-description
  '@type': Claim
  statement: The movies table contains one row per movie, storing a unique identifier and several categorical attributes describing the movie's release period, language, country, and duration. The columns year and runningtime appear to be ordinal categories rather than actual years or minutes, based on their small integer values and value descriptions.
  about: tables/movies
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#movies, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/movies#gap-1
  '@type': KnowledgeGap
  label: Meaning of runningtime values
  description: What do the integer values of `movies.runningtime` represent?
  scope: scopes/snapshot-v1
  about: [tables/movies#col-runningtime]
- '@id': tables/movies#gap-2
  '@type': KnowledgeGap
  label: Meaning of isEnglish values
  description: What do the values 'T' and 'F' in `movies.isenglish` mean?
  scope: scopes/snapshot-v1
  about: [tables/movies#col-isenglish]
- '@id': tables/movies#gap-3
  '@type': KnowledgeGap
  label: Meaning of country values
  description: What do the values in `movies.country` mean, especially 'other'?
  scope: scopes/snapshot-v1
  about: [tables/movies#col-country]
---

# Table `movies`

- **row meaning** (candidate, hypothesized, model-proposal): Each row represents a movie identified by a unique movieid, with attributes for its release year category, English-language flag, country, and running time category.
- **table description** (candidate, hypothesized, model-proposal): The movies table contains one row per movie, storing a unique identifier and several categorical attributes describing the movie's release period, language, country, and duration. The columns year and runningtime appear to be ordinal categories rather than actual years or minutes, based on their small integer values and value descriptions.

Each row is one [movie](../concepts/movie.md) (candidate): A movie identified by a unique movie ID, with attributes for release year category, English-language flag, country, and running time category.

Rows: 3832.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `movieid` | bigint | PK | 0 | 3832 | 1672052 | 2593313 |  | unique identifier number of movies (accepted, documented, verbatim) |
| `year` | bigint |  | 0 | 4 | 1 | 4 | all 4 values: `4` (2723), `3` (749), `2` (310), `1` (50) | The year column appears to be an ordinal category indicating the relative recency of the movie's publication, with higher values meaning newer published dates. (candidate, documented, model-extraction, data check not-possible) Quote: “4: newest;  1: oldest  higher value means newer published date” <br> Scale: higher value means newer published date (candidate, documented, model-extraction, data check not-possible) Quote: “higher value means newer published date” <br> documented codes: `4` = newest; `1` = oldest ([codes with quotes](../values/movies-col-year.md)) |
| `isenglish` | text |  | 0 | 2 | F | T | all 2 values: `T` (3411), `F` (421) | The isEnglish column is a flag indicating whether the movie is in English, with 'T' for true and 'F' for false. (candidate, hypothesized, model-proposal) |
| `country` | text |  | 0 | 4 | France | USA | all 4 values: `USA` (2725), `other` (531), `UK` (384), `France` (192) | The country column indicates the country of origin of the movie, with values such as USA, UK, France, and other. (candidate, hypothesized, model-proposal) |
| `runningtime` | bigint |  | 0 | 4 | 0 | 3 | all 4 values: `3` (1297), `2` (1261), `1` (1221), `0` (53) | The runningtime column holds a categorical value representing the movie's running time. (candidate, hypothesized, model-proposal) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [movies2actors.movieid → movies.movieid](../mappings/movies2actors-movieid-to-movies.md) (accepted, declared): *movie* (inverse *actor assignments*), the `movies` row is the movie in which the actor is assigned ([movie](../concepts/movie.md))
- [movies2directors.movieid → movies.movieid](../mappings/movies2directors-movieid-to-movies.md) (accepted, declared): *movie* (inverse *director assignments*), the `movies` row is the movie to which the director is assigned ([movie](../concepts/movie.md))
- [u2base.movieid → movies.movieid](../mappings/u2base-movieid-to-movies.md) (accepted, declared): *movie* (inverse *ratings*), the `movies` row is the movie that the user rated ([movie](../concepts/movie.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`movies2actors`](../tables/movies2actors.md) to [`actors`](../tables/actors.md); `movies2actors` rows per `movies` row that has any (`movies2actors.movieid`: 36.4 on average).
- through [`movies2directors`](../tables/movies2directors.md) to [`directors`](../tables/directors.md); `movies2directors` rows per `movies` row that has any (`movies2directors.movieid`: 1.1 on average).
- through [`u2base`](../tables/u2base.md) to [`users`](../tables/users.md); `u2base` rows per `movies` row that has any (`u2base.movieid`: 272.1 on average).

## Open questions

Raised by the builder model; the documentation does not answer them.

- What do the integer values of `movies.runningtime` represent? Affects: movies.runningtime.
- What do the values 'T' and 'F' in `movies.isenglish` mean? Affects: movies.isenglish.
- What do the values in `movies.country` mean, especially 'other'? Affects: movies.country.

## Values and rules

- Values: [Codes of movies.year](../values/movies-col-year.md)
