---
type: relationship
title: u2base.movieid → movies.movieid
description: Rows of u2base refer to rows of movies, the movie that the user rated; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': mappings/u2base-movieid-to-movies
'@type': Relationship
isPartOf: ./
page: mappings/u2base-movieid-to-movies.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/u2base
referencedTable: tables/movies
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/u2base#col-movieid
  rightColumn: tables/movies#col-movieid
profile:
  '@id': mappings/u2base-movieid-to-movies#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 996159
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 3661
  matchedSourceRowCount: 996159
  matchedDistinctKeyCount: 3661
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
  '@id': mappings/u2base-movieid-to-movies#predicate
  '@type': ObjectProperty
  label: movie
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/u2base-movieid-to-movies#inverse
    '@type': ObjectProperty
    label: ratings
    namingBasis: concept-binding
  objectConcept: concepts/movie
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/u2base-movieid-to-movies
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/u2base-movieid-to-movies#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/u2base-movieid-to-movies
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/u2base-movieid-to-movies#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/u2base-movieid-to-movies#membership
  '@type': Claim
  statement: u2base rows refer to movies rows through u2base.movieid = movies.movieid.
  about: mappings/u2base-movieid-to-movies
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#u2base]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship u2base.movieid → movies.movieid

u2base rows refer to movies rows through u2base.movieid = movies.movieid.

Predicate *movie* (`u2base` → `movies`), inverse *ratings* (`movies` → `u2base`); named in the concept [movie](../concepts/movie.md). Measured: each `u2base` row has exactly one movie; 3661 of 3832 `movies` keys have ratings, 272.1 on average.

Meaning: for a `u2base` row, the referenced `movies` row is the movie that the user rated, as the concept [movie](../concepts/movie.md) (candidate) states for `u2base.movieid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `u2base` row refers to exactly 1 `movies` row; each `movies` row is referred to by any number of `u2base` rows.

## What the data shows

- `u2base` has 996159 rows; all have a value in `movieid`.
- 996159 of the 996159 rows with a value match a row in `movies`; none is unmatched.
- `movieid` is unique in `movies` (3832 rows, 3832 distinct values): the join returns at most one `movies` row for each `u2base` row.
- The rows of `u2base` use 3661 of these 3832 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
