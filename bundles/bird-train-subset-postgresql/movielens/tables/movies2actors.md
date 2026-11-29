---
type: table
title: movies2actors
description: PostgreSQL table movies2actors with 3 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': tables/movies2actors
'@type': Table
isPartOf: ./
page: tables/movies2actors.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: postgresql://movielens/movies2actors
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/movies2actors#col-movieid
    '@type': Column
    name: movieid
    belongsToTable: tables/movies2actors
    sqlType: bigint
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: movies2actors.movieid
    evidence: [references/database-schema#movies2actors]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 138349
      nullCount: 0
      distinctCount: 3798
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 1672052
      maxValue: 2593313
    claim:
    - '@id': tables/movies2actors#col-movieid-description
      '@type': Claim
      statement: identifier number of movies
      about: tables/movies2actors#col-movieid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#movies2actors-movieid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/movies2actors#col-actorid
    '@type': Column
    name: actorid
    belongsToTable: tables/movies2actors
    sqlType: bigint
    position: 2
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: movies2actors.actorid
    evidence: [references/database-schema#movies2actors]
    primaryKeyPosition: 2
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 138349
      nullCount: 0
      distinctCount: 84696
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 4
      maxValue: 2749386
    claim:
    - '@id': tables/movies2actors#col-actorid-description
      '@type': Claim
      statement: identifier number of actors
      about: tables/movies2actors#col-actorid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#movies2actors-actorid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/movies2actors#col-cast-num
    '@type': Column
    name: cast_num
    belongsToTable: tables/movies2actors
    sqlType: bigint
    position: 3
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: movies2actors.cast_num
    evidence: [references/database-schema#movies2actors]
    altLabel: cast number
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 138349
      nullCount: 0
      distinctCount: 4
      sampled: false
      profileTemplate: kordp:column-profile-postgresql
      minValue: 0
      maxValue: 3
      frequentValue:
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 65864}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 47830}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 18301}
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 6354}
      frequentValuesComplete: true
    claim:
    - '@id': tables/movies2actors#col-cast-num-description
      '@type': Claim
      statement: The cast number indicates the actor's position or rank within the movie's cast, with lower numbers likely representing more prominent roles.
      about: tables/movies2actors#col-cast-num
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#movies2actors-cast-num]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: cast number
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/movies2actors#col-cast-num-aggregation
      '@type': Claim
      statement: 'Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The cast number is a rank or position of an actor within a movie''s cast, so summing it across rows is not meaningful.'
      about: tables/movies2actors#col-cast-num
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#movies2actors, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: failed
      profile:
        '@type': Profile
        snapshot: references/database-snapshot
        sampled: false
        populationSize: 138349
        validValueCount: 144
        invalidValueCount: 138205
        sqlQuery: WITH r AS (SELECT "cast_num" AS v, COUNT(*) OVER (PARTITION BY "movieid", "cast_num") AS c FROM "movies2actors" WHERE "cast_num" IS NOT NULL) SELECT COUNT(*), COALESCE(SUM(CASE WHEN c = 1 AND v >= 1 AND v = CAST(v AS BIGINT) THEN 1 ELSE 0 END), 0) FROM r
        description: Rows whose `cast_num` is a whole number from 1 that no other row of the same `movieid` holds.
      aggregation: non-additive
      assessment: {'@type': Assessment, supportState: unknown, rationale: The data contradict the rank within `movieid` (144 of 138349 tested hold); it is left out.}
  primaryKey: [movieid, actorid]
foreignKey: [mappings/movies2actors-actorid-to-actors, mappings/movies2actors-movieid-to-movies]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 138349
claim:
- '@id': tables/movies2actors#row-meaning
  '@type': Claim
  statement: A row represents the assignment of an actor to a movie, with a cast number indicating the actor's position or rank in the cast.
  about: tables/movies2actors
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#movies2actors, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/movies2actors#table-description
  '@type': Claim
  statement: This table links movies to actors through their identifiers, forming a many-to-many relationship between the movies and actors tables. Each row pairs a movie with an actor and includes a cast number that appears to indicate the actor's billing or importance in that movie's cast.
  about: tables/movies2actors
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#movies2actors, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/movies2actors#conceptual-role
  '@type': Claim
  statement: 'Links `actors` and `movies`: a row states that one actor *acts in* one movie (inverse: *has cast*); it also records `cast_num`. A row represents the assignment of an actor to a movie, which is a relationship between an actor and a movie, with cast_num as a property of that relationship.'
  about: tables/movies2actors
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#movies2actors, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/movies2actors#gap-4
  '@type': KnowledgeGap
  label: Meaning of cast_num values
  description: What do the integer values of `movies2actors.cast_num` represent?
  scope: scopes/snapshot-v1
  about: [tables/movies2actors#col-cast-num]
---

# Table `movies2actors`

- **row meaning** (candidate, hypothesized, model-proposal): A row represents the assignment of an actor to a movie, with a cast number indicating the actor's position or rank in the cast.
- **table description** (candidate, hypothesized, model-proposal): This table links movies to actors through their identifiers, forming a many-to-many relationship between the movies and actors tables. Each row pairs a movie with an actor and includes a cast number that appears to indicate the actor's billing or importance in that movie's cast.
- **conceptual role** (candidate, hypothesized, model-proposal): Links `actors` and `movies`: a row states that one actor *acts in* one movie (inverse: *has cast*); it also records `cast_num`. A row represents the assignment of an actor to a movie, which is a relationship between an actor and a movie, with cast_num as a property of that relationship.

Rows: 138349.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `movieid` | bigint | PK, FK | 0 | 3798 | 1672052 | 2593313 |  | identifier number of movies (accepted, documented, verbatim) <br> refers to concept [movie](../concepts/movie.md): movie in which the actor is assigned (candidate) |
| `actorid` | bigint | PK, FK | 0 | 84696 | 4 | 2749386 |  | identifier number of actors (accepted, documented, verbatim) <br> refers to concept [actor](../concepts/actor.md): actor assigned to the movie (candidate) |
| `cast_num` | bigint |  | 0 | 4 | 0 | 3 | all 4 values: `3` (65864), `2` (47830), `1` (18301), `0` (6354) | The cast number indicates the actor's position or rank within the movie's cast, with lower numbers likely representing more prominent roles. (candidate, documented, model-extraction, data check not-possible) Quote: “cast number” <br> Aggregation: non-additive; a SUM over rows adds no meaningful quantity. The cast number is a rank or position of an actor within a movie's cast, so summing it across rows is not meaningful. (candidate, hypothesized, model-proposal, data check failed: 144 of 138349 hold (Rows whose `cast_num` is a whole number from 1 that no other row of the same `movieid` holds)) Note: The data contradict the rank within `movieid` (144 of 138349 tested hold); it is left out. |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Documented alternative names: `cast_num`: cast number

## Relationships

- [movies2actors.actorid → actors.actorid](../mappings/movies2actors-actorid-to-actors.md) (accepted, declared): *actor* (inverse *movie assignments*), the `actors` row is the actor assigned to the movie ([actor](../concepts/actor.md))
- [movies2actors.movieid → movies.movieid](../mappings/movies2actors-movieid-to-movies.md) (accepted, declared): *movie* (inverse *actor assignments*), the `movies` row is the movie in which the actor is assigned ([movie](../concepts/movie.md))

## Open questions

Raised by the builder model; the documentation does not answer them.

- What do the integer values of `movies2actors.cast_num` represent? Affects: movies2actors.cast_num.
