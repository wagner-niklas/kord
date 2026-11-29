---
type: relationship
title: movies2actors.actorid → actors.actorid
description: Rows of movies2actors refer to rows of actors, the actor assigned to the movie; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': mappings/movies2actors-actorid-to-actors
'@type': Relationship
isPartOf: ./
page: mappings/movies2actors-actorid-to-actors.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/movies2actors
referencedTable: tables/actors
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/movies2actors#col-actorid
  rightColumn: tables/actors#col-actorid
profile:
  '@id': mappings/movies2actors-actorid-to-actors#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 138349
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 84696
  matchedSourceRowCount: 138349
  matchedDistinctKeyCount: 84696
  orphanRowCount: 0
  targetRowCount: 98690
  targetDistinctKeyCount: 98690
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/movies2actors-actorid-to-actors#predicate
  '@type': ObjectProperty
  label: actor
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/movies2actors-actorid-to-actors#inverse
    '@type': ObjectProperty
    label: movie assignments
    namingBasis: concept-binding
  objectConcept: concepts/actor
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/movies2actors-actorid-to-actors
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/movies2actors-actorid-to-actors#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/movies2actors-actorid-to-actors
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/movies2actors-actorid-to-actors#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/movies2actors-actorid-to-actors#membership
  '@type': Claim
  statement: movies2actors rows refer to actors rows through movies2actors.actorid = actors.actorid.
  about: mappings/movies2actors-actorid-to-actors
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#movies2actors]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship movies2actors.actorid → actors.actorid

movies2actors rows refer to actors rows through movies2actors.actorid = actors.actorid.

Predicate *actor* (`movies2actors` → `actors`), inverse *movie assignments* (`actors` → `movies2actors`); named in the concept [actor](../concepts/actor.md). Measured: each `movies2actors` row has exactly one actor; 84696 of 98690 `actors` keys have movie assignments, 1.6 on average.

Meaning: for a `movies2actors` row, the referenced `actors` row is the actor assigned to the movie, as the concept [actor](../concepts/actor.md) (candidate) states for `movies2actors.actorid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `movies2actors` row refers to exactly 1 `actors` row; each `actors` row is referred to by any number of `movies2actors` rows.

## What the data shows

- `movies2actors` has 138349 rows; all have a value in `actorid`.
- 138349 of the 138349 rows with a value match a row in `actors`; none is unmatched.
- `actorid` is unique in `actors` (98690 rows, 98690 distinct values): the join returns at most one `actors` row for each `movies2actors` row.
- The rows of `movies2actors` use 84696 of these 98690 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
