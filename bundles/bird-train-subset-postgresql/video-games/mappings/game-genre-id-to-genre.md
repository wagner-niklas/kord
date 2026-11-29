---
type: relationship
title: game.genre_id → genre.id
description: Rows of game refer to rows of genre, the genre of the game; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': mappings/game-genre-id-to-genre
'@type': Relationship
isPartOf: ./
page: mappings/game-genre-id-to-genre.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/game
referencedTable: tables/genre
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/game#col-genre-id
  rightColumn: tables/genre#col-id
profile:
  '@id': mappings/game-genre-id-to-genre#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 11317
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 12
  matchedSourceRowCount: 11317
  matchedDistinctKeyCount: 12
  orphanRowCount: 0
  targetRowCount: 12
  targetDistinctKeyCount: 12
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/game-genre-id-to-genre#predicate
  '@type': ObjectProperty
  label: genre
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/game-genre-id-to-genre#inverse
    '@type': ObjectProperty
    label: games
    namingBasis: concept-binding
  subjectConcept: concepts/game
  objectConcept: concepts/genre
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/game-genre-id-to-genre
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/game-genre-id-to-genre#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/game-genre-id-to-genre
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/game-genre-id-to-genre#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/game-genre-id-to-genre#membership
  '@type': Claim
  statement: game rows refer to genre rows through game.genre_id = genre.id.
  about: mappings/game-genre-id-to-genre
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#game]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship game.genre_id → genre.id

game rows refer to genre rows through game.genre_id = genre.id.

Predicate *genre* (`game` → `genre`), inverse *games* (`genre` → `game`); named in the concept [genre](../concepts/genre.md). Measured: each `game` row has exactly one genre; 12 of 12 `genre` keys have games, 943.1 on average.

Meaning: for a `game` row, the referenced `genre` row is the genre of the game, as the concept [genre](../concepts/genre.md) (candidate) states for `game.genre_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `game` row refers to 0 or 1 `genre` row; each `genre` row is referred to by any number of `game` rows.

## What the data shows

- `game` has 11317 rows; all have a value in `genre_id`.
- 11317 of the 11317 rows with a value match a row in `genre`; none is unmatched.
- `id` is unique in `genre` (12 rows, 12 distinct values): the join returns at most one `genre` row for each `game` row.
- The rows of `game` use 12 of these 12 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
