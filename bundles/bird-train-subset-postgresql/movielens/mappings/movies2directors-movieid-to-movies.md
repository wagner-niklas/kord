---
type: relationship
title: movies2directors.movieid → movies.movieid
description: Rows of movies2directors refer to rows of movies, the movie to which the director is assigned; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': mappings/movies2directors-movieid-to-movies
'@type': Relationship
isPartOf: ./
page: mappings/movies2directors-movieid-to-movies.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/movies2directors
referencedTable: tables/movies
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/movies2directors#col-movieid
  rightColumn: tables/movies#col-movieid
profile:
  '@id': mappings/movies2directors-movieid-to-movies#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 4141
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 3814
  matchedSourceRowCount: 4141
  matchedDistinctKeyCount: 3814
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
  '@id': mappings/movies2directors-movieid-to-movies#predicate
  '@type': ObjectProperty
  label: movie
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/movies2directors-movieid-to-movies#inverse
    '@type': ObjectProperty
    label: director assignments
    namingBasis: concept-binding
  objectConcept: concepts/movie
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/movies2directors-movieid-to-movies
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/movies2directors-movieid-to-movies#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/movies2directors-movieid-to-movies
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/movies2directors-movieid-to-movies#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/movies2directors-movieid-to-movies#membership
  '@type': Claim
  statement: movies2directors rows refer to movies rows through movies2directors.movieid = movies.movieid.
  about: mappings/movies2directors-movieid-to-movies
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#movies2directors]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship movies2directors.movieid → movies.movieid

movies2directors rows refer to movies rows through movies2directors.movieid = movies.movieid.

Predicate *movie* (`movies2directors` → `movies`), inverse *director assignments* (`movies` → `movies2directors`); named in the concept [movie](../concepts/movie.md). Measured: each `movies2directors` row has exactly one movie; 3814 of 3832 `movies` keys have director assignments, 1.1 on average.

Meaning: for a `movies2directors` row, the referenced `movies` row is the movie to which the director is assigned, as the concept [movie](../concepts/movie.md) (candidate) states for `movies2directors.movieid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `movies2directors` row refers to exactly 1 `movies` row; each `movies` row is referred to by any number of `movies2directors` rows.

## What the data shows

- `movies2directors` has 4141 rows; all have a value in `movieid`.
- 4141 of the 4141 rows with a value match a row in `movies`; none is unmatched.
- `movieid` is unique in `movies` (3832 rows, 3832 distinct values): the join returns at most one `movies` row for each `movies2directors` row.
- The rows of `movies2directors` use 3814 of these 3832 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
