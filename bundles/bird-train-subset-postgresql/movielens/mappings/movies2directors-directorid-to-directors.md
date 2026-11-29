---
type: relationship
title: movies2directors.directorid → directors.directorid
description: Rows of movies2directors refer to rows of directors, the director assigned to the movie; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': mappings/movies2directors-directorid-to-directors
'@type': Relationship
isPartOf: ./
page: mappings/movies2directors-directorid-to-directors.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/movies2directors
referencedTable: tables/directors
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/movies2directors#col-directorid
  rightColumn: tables/directors#col-directorid
profile:
  '@id': mappings/movies2directors-directorid-to-directors#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 4141
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 2201
  matchedSourceRowCount: 4141
  matchedDistinctKeyCount: 2201
  orphanRowCount: 0
  targetRowCount: 2201
  targetDistinctKeyCount: 2201
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 1
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/movies2directors-directorid-to-directors#predicate
  '@type': ObjectProperty
  label: director
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/movies2directors-directorid-to-directors#inverse
    '@type': ObjectProperty
    label: movie assignments
    namingBasis: concept-binding
  objectConcept: concepts/director
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/movies2directors-directorid-to-directors
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/movies2directors-directorid-to-directors#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/movies2directors-directorid-to-directors
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/movies2directors-directorid-to-directors#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/movies2directors-directorid-to-directors#membership
  '@type': Claim
  statement: movies2directors rows refer to directors rows through movies2directors.directorid = directors.directorid.
  about: mappings/movies2directors-directorid-to-directors
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#movies2directors]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship movies2directors.directorid → directors.directorid

movies2directors rows refer to directors rows through movies2directors.directorid = directors.directorid.

Predicate *director* (`movies2directors` → `directors`), inverse *movie assignments* (`directors` → `movies2directors`); named in the concept [director](../concepts/director.md). Measured: each `movies2directors` row has exactly one director; 2201 of 2201 `directors` keys have movie assignments, 1.9 on average.

Meaning: for a `movies2directors` row, the referenced `directors` row is the director assigned to the movie, as the concept [director](../concepts/director.md) (candidate) states for `movies2directors.directorid`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `movies2directors` row refers to exactly 1 `directors` row; each `directors` row is referred to by any number of `movies2directors` rows.

## What the data shows

- `movies2directors` has 4141 rows; all have a value in `directorid`.
- 4141 of the 4141 rows with a value match a row in `directors`; none is unmatched.
- `directorid` is unique in `directors` (2201 rows, 2201 distinct values): the join returns at most one `directors` row for each `movies2directors` row.
- The rows of `movies2directors` use 2201 of these 2201 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
