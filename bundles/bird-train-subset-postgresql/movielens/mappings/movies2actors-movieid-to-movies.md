---
type: relationship
title: movies2actors.movieid → movies.movieid
description: Rows of movies2actors refer to rows of movies, the movie in which the actor is assigned; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': mappings/movies2actors-movieid-to-movies
'@type': Relationship
isPartOf: ./
page: mappings/movies2actors-movieid-to-movies.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/movies2actors
referencedTable: tables/movies
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/movies2actors#col-movieid
  rightColumn: tables/movies#col-movieid
profile:
  '@id': mappings/movies2actors-movieid-to-movies#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 138349
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 3798
  matchedSourceRowCount: 138349
  matchedDistinctKeyCount: 3798
  orphanRowCount: 0
  targetRowCount: 3832
  targetDistinctKeyCount: 3832
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/movies2actors-movieid-to-movies#predicate
  '@type': ObjectProperty
  label: movie
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/movies2actors-movieid-to-movies#inverse
    '@type': ObjectProperty
    label: actor assignments
    namingBasis: concept-binding
  objectConcept: concepts/movie
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/movies2actors-movieid-to-movies
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/movies2actors-movieid-to-movies#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/movies2actors-movieid-to-movies
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/movies2actors-movieid-to-movies#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/movies2actors-movieid-to-movies#membership
  '@type': Claim
  statement: movies2actors rows refer to movies rows through movies2actors.movieid = movies.movieid.
  about: mappings/movies2actors-movieid-to-movies
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#movies2actors]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship movies2actors.movieid → movies.movieid

movies2actors rows refer to movies rows through movies2actors.movieid = movies.movieid.

Predicate *movie* (`movies2actors` → `movies`), inverse *actor assignments* (`movies` → `movies2actors`); named in the concept [movie](../concepts/movie.md). Measured: each `movies2actors` row has exactly one movie; 3798 of 3832 `movies` keys have actor assignments, 36.4 on average.

Meaning: for a `movies2actors` row, the referenced `movies` row is the movie in which the actor is assigned, as the concept [movie](../concepts/movie.md) (candidate) states for `movies2actors.movieid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `movies2actors` row refers to exactly 1 `movies` row; each `movies` row is referred to by any number of `movies2actors` rows.

## What the data shows

- `movies2actors` has 138349 rows; all have a value in `movieid`.
- 138349 of the 138349 rows with a value match a row in `movies`; none is unmatched.
- `movieid` is unique in `movies` (3832 rows, 3832 distinct values): the join returns at most one `movies` row for each `movies2actors` row.
- The rows of `movies2actors` use 3798 of these 3832 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
