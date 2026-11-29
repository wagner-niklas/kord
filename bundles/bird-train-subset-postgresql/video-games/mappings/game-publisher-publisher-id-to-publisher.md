---
type: relationship
title: game_publisher.publisher_id → publisher.id
description: Rows of game_publisher refer to rows of publisher, the publisher assigned to a game; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': mappings/game-publisher-publisher-id-to-publisher
'@type': Relationship
isPartOf: ./
page: mappings/game-publisher-publisher-id-to-publisher.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/game-publisher
referencedTable: tables/publisher
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/game-publisher#col-publisher-id
  rightColumn: tables/publisher#col-id
profile:
  '@id': mappings/game-publisher-publisher-id-to-publisher#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 11732
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 577
  matchedSourceRowCount: 11732
  matchedDistinctKeyCount: 577
  orphanRowCount: 0
  targetRowCount: 577
  targetDistinctKeyCount: 577
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/game-publisher-publisher-id-to-publisher#predicate
  '@type': ObjectProperty
  label: publisher
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/game-publisher-publisher-id-to-publisher#inverse
    '@type': ObjectProperty
    label: game_publishers
    namingBasis: concept-binding
  subjectConcept: concepts/game-publisher-assignment
  objectConcept: concepts/publisher
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/game-publisher-publisher-id-to-publisher
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/game-publisher-publisher-id-to-publisher#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/game-publisher-publisher-id-to-publisher
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/game-publisher-publisher-id-to-publisher#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/game-publisher-publisher-id-to-publisher#membership
  '@type': Claim
  statement: game_publisher rows refer to publisher rows through game_publisher.publisher_id = publisher.id.
  about: mappings/game-publisher-publisher-id-to-publisher
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#game-publisher]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship game_publisher.publisher_id → publisher.id

game_publisher rows refer to publisher rows through game_publisher.publisher_id = publisher.id.

Predicate *publisher* (`game_publisher` → `publisher`), inverse *game_publishers* (`publisher` → `game_publisher`); named in the concept [publisher](../concepts/publisher.md). Measured: each `game_publisher` row has exactly one publisher; 577 of 577 `publisher` keys have game_publishers, 20.3 on average.

Meaning: for a `game_publisher` row, the referenced `publisher` row is the publisher assigned to a game, as the concept [publisher](../concepts/publisher.md) (candidate) states for `game_publisher.publisher_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `game_publisher` row refers to 0 or 1 `publisher` row; each `publisher` row is referred to by any number of `game_publisher` rows.

## What the data shows

- `game_publisher` has 11732 rows; all have a value in `publisher_id`.
- 11732 of the 11732 rows with a value match a row in `publisher`; none is unmatched.
- `id` is unique in `publisher` (577 rows, 577 distinct values): the join returns at most one `publisher` row for each `game_publisher` row.
- The rows of `game_publisher` use 577 of these 577 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
