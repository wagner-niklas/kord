---
type: table
title: movies2directors
description: PostgreSQL table movies2directors with 3 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': tables/movies2directors
'@type': Table
isPartOf: ./
page: tables/movies2directors.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://movielens/movies2directors
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/movies2directors#col-movieid
    '@type': Column
    name: movieid
    belongsToTable: tables/movies2directors
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: movies2directors.movieid
    evidence: [references/database-schema#movies2directors]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 4141
      nullCount: 0
      distinctCount: 3814
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1672052
      maxValue: 2593313
    claim:
    - '@id': tables/movies2directors#col-movieid-description
      '@type': Claim
      statement: identifier number of movies
      about: tables/movies2directors#col-movieid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#movies2directors-movieid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/movies2directors#col-directorid
    '@type': Column
    name: directorid
    belongsToTable: tables/movies2directors
    sqlType: bigint
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: movies2directors.directorid
    evidence: [references/database-schema#movies2directors]
    primaryKeyPosition: 2
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 4141
      nullCount: 0
      distinctCount: 2201
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 67
      maxValue: 306351
    claim:
    - '@id': tables/movies2directors#col-directorid-description
      '@type': Claim
      statement: identifier number of directors
      about: tables/movies2directors#col-directorid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#movies2directors-directorid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/movies2directors#col-genre
    '@type': Column
    name: genre
    belongsToTable: tables/movies2directors
    sqlType: text
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: movies2directors.genre
    evidence: [references/database-schema#movies2directors]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 4141
      nullCount: 0
      distinctCount: 9
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: Action
      maxValue: Other
      frequentValue:
      - {'@type': ValueCount, storedValue: Comedy, valueRowCount: 1257}
      - {'@type': ValueCount, storedValue: Drama, valueRowCount: 955}
      - {'@type': ValueCount, storedValue: Action, valueRowCount: 593}
      - {'@type': ValueCount, storedValue: Adventure, valueRowCount: 342}
      - {'@type': ValueCount, storedValue: Crime, valueRowCount: 299}
      - {'@type': ValueCount, storedValue: Documentary, valueRowCount: 257}
      - {'@type': ValueCount, storedValue: Horror, valueRowCount: 231}
      - {'@type': ValueCount, storedValue: Animation, valueRowCount: 104}
      - {'@type': ValueCount, storedValue: Other, valueRowCount: 103}
      frequentValuesComplete: true
    claim:
    - '@id': tables/movies2directors#col-genre-description
      '@type': Claim
      statement: genre of movies
      about: tables/movies2directors#col-genre
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#movies2directors-genre]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [movieid, directorid]
foreignKey: [mappings/movies2directors-directorid-to-directors, mappings/movies2directors-movieid-to-movies]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 4141
claim:
- '@id': tables/movies2directors#row-meaning
  '@type': Claim
  statement: A row represents an assignment of a director to a movie, along with the genre of that movie.
  about: tables/movies2directors
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#movies2directors, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/movies2directors#table-description
  '@type': Claim
  statement: This table links movies to their directors, with each row indicating that a particular director worked on a particular movie and specifying the movie's genre. The primary key is the combination of movieid and directorid, so a movie can have multiple directors and a director can have multiple movies, but each pair is unique.
  about: tables/movies2directors
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#movies2directors, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/movies2directors#conceptual-role
  '@type': Claim
  statement: 'Links `directors` and `movies`: a row states that one director *directs* one movie (inverse: *is directed by*); it also records `genre`. A row represents an assignment of a director to a movie, which is a relationship between a director and a movie, with genre as a property of that relationship.'
  about: tables/movies2directors
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#movies2directors, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `movies2directors`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents an assignment of a director to a movie, along with the genre of that movie.
- **table description** (candidate, hypothesized, model-proposal): This table links movies to their directors, with each row indicating that a particular director worked on a particular movie and specifying the movie's genre. The primary key is the combination of movieid and directorid, so a movie can have multiple directors and a director can have multiple movies, but each pair is unique.
- **conceptual role** (candidate, hypothesized, model-proposal): Links `directors` and `movies`: a row states that one director *directs* one movie (inverse: *is directed by*); it also records `genre`. A row represents an assignment of a director to a movie, which is a relationship between a director and a movie, with genre as a property of that relationship.

Rows: 4141.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `movieid` | bigint | PK, FK | 0 | 3814 | 1672052 | 2593313 |  | identifier number of movies (accepted, documented, verbatim) <br> refers to concept [movie](../concepts/movie.md): movie to which the director is assigned (candidate) |
| `directorid` | bigint | PK, FK | 0 | 2201 | 67 | 306351 |  | identifier number of directors (accepted, documented, verbatim) <br> refers to concept [director](../concepts/director.md): director assigned to the movie (candidate) |
| `genre` | text |  | 0 | 9 | Action | Other | all 9 values: `Comedy` (1257), `Drama` (955), `Action` (593), `Adventure` (342), `Crime` (299), `Documentary` (257), `Horror` (231), `Animation` (104), `Other` (103) | genre of movies (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-proposal`: Model proposal without a source passage.

## Relationships

- [movies2directors.directorid → directors.directorid](../mappings/movies2directors-directorid-to-directors.md) (accepted, declared): *director* (inverse *movie assignments*), the `directors` row is the director assigned to the movie ([director](../concepts/director.md))
- [movies2directors.movieid → movies.movieid](../mappings/movies2directors-movieid-to-movies.md) (accepted, declared): *movie* (inverse *director assignments*), the `movies` row is the movie to which the director is assigned ([movie](../concepts/movie.md))
