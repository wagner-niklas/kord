---
type: table
title: u2base
description: PostgreSQL table u2base with 3 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': tables/u2base
'@type': Table
isPartOf: ./
page: tables/u2base.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://movielens/u2base
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/u2base#col-userid
    '@type': Column
    name: userid
    belongsToTable: tables/u2base
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: u2base.userid
    evidence: [references/database-schema#u2base]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 996159
      nullCount: 0
      distinctCount: 6039
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1
      maxValue: 6040
    claim:
    - '@id': tables/u2base#col-userid-description
      '@type': Claim
      statement: identifier number of users
      about: tables/u2base#col-userid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#u2base-userid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/u2base#col-movieid
    '@type': Column
    name: movieid
    belongsToTable: tables/u2base
    sqlType: bigint
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: u2base.movieid
    evidence: [references/database-schema#u2base]
    primaryKeyPosition: 2
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 996159
      nullCount: 0
      distinctCount: 3661
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1672052
      maxValue: 2593313
    claim:
    - '@id': tables/u2base#col-movieid-description
      '@type': Claim
      statement: identifier number of movie
      about: tables/u2base#col-movieid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#u2base-movieid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/u2base#col-rating
    '@type': Column
    name: rating
    belongsToTable: tables/u2base
    sqlType: text
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:string
    label: u2base.rating
    evidence: [references/database-schema#u2base]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 996159
      nullCount: 0
      distinctCount: 5
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: '1'
      maxValue: '5'
      description: 'Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).'
      frequentValue:
      - {'@type': ValueCount, storedValue: '4', valueRowCount: 348150}
      - {'@type': ValueCount, storedValue: '3', valueRowCount: 260180}
      - {'@type': ValueCount, storedValue: '5', valueRowCount: 225108}
      - {'@type': ValueCount, storedValue: '2', valueRowCount: 107114}
      - {'@type': ValueCount, storedValue: '1', valueRowCount: 55607}
      frequentValuesComplete: true
    claim:
    - '@id': tables/u2base#col-rating-description
      '@type': Claim
      statement: ratings of movies
      about: tables/u2base#col-rating
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#u2base-rating]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/u2base#col-rating-scale
      '@type': Claim
      statement: 'Scale: higher value refers to higher satisfactory'
      about: tables/u2base#col-rating
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#u2base-rating]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: higher value refers to higher satisfactory
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [userid, movieid]
foreignKey: [mappings/u2base-movieid-to-movies, mappings/u2base-userid-to-users]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 996159
claim:
- '@id': tables/u2base#row-meaning
  '@type': Claim
  statement: A row represents a rating given by a user to a movie.
  about: tables/u2base
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#u2base, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/u2base#table-description
  '@type': Claim
  statement: This table stores user ratings for movies, linking users and movies through foreign keys. Each row records a single rating value for a specific user-movie pair, with the pair being unique.
  about: tables/u2base
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#u2base, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/u2base#conceptual-role
  '@type': Claim
  statement: 'Links `users` and `movies`: a row states that one user *rates* one movie (inverse: *is rated by*); it also records `rating`. A row represents a rating given by a user to a movie, which is a relationship between a user and a movie, with rating as a property of that relationship.'
  about: tables/u2base
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#u2base, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# Table `u2base`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents a rating given by a user to a movie.
- **table description** (candidate, hypothesized, model-proposal): This table stores user ratings for movies, linking users and movies through foreign keys. Each row records a single rating value for a specific user-movie pair, with the pair being unique.
- **conceptual role** (candidate, hypothesized, model-proposal): Links `users` and `movies`: a row states that one user *rates* one movie (inverse: *is rated by*); it also records `rating`. A row represents a rating given by a user to a movie, which is a relationship between a user and a movie, with rating as a property of that relationship.

Rows: 996159.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `userid` | bigint | PK, FK | 0 | 6039 | 1 | 6040 |  | identifier number of users (accepted, documented, verbatim) <br> refers to concept [user](../concepts/user.md): user who gave the rating (candidate) |
| `movieid` | bigint | PK, FK | 0 | 3661 | 1672052 | 2593313 |  | identifier number of movie (accepted, documented, verbatim) <br> refers to concept [movie](../concepts/movie.md): movie that the user rated (candidate) |
| `rating` | text |  | 0 | 5 | 1 (as text) | 5 (as text) | all 5 values: `4` (348150), `3` (260180), `5` (225108), `2` (107114), `1` (55607) | ratings of movies (accepted, documented, verbatim) <br> Scale: higher value refers to higher satisfactory (candidate, documented, model-extraction, data check not-possible) Quote: “higher value refers to higher satisfactory” |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `rating`: Stored as text: number stored as text; in the first 1000 non-NULL values. Min and Max compare these values as text, not by size (`9.5` comes after `10.2`).

## Relationships

- [u2base.movieid → movies.movieid](../mappings/u2base-movieid-to-movies.md) (accepted, declared): *movie* (inverse *ratings*), the `movies` row is the movie that the user rated ([movie](../concepts/movie.md))
- [u2base.userid → users.userid](../mappings/u2base-userid-to-users.md) (accepted, declared): *user* (inverse *ratings*), the `users` row is the user who gave the rating ([user](../concepts/user.md))
