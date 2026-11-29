---
type: relationship
title: game_publisher.game_id → game.id
description: Rows of game_publisher refer to rows of game, the game that is assigned to a publisher; declared in the original SQLite schema of the database, not in this server's.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': mappings/game-publisher-game-id-to-game
'@type': Relationship
isPartOf: ./
page: mappings/game-publisher-game-id-to-game.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/game-publisher
referencedTable: tables/game
candidateSource: original-schema
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/game-publisher#col-game-id
  rightColumn: tables/game#col-id
profile:
  '@id': mappings/game-publisher-game-id-to-game#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 11732
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 11360
  matchedSourceRowCount: 11689
  matchedDistinctKeyCount: 11317
  orphanRowCount: 43
  targetRowCount: 11317
  targetDistinctKeyCount: 11317
  targetNullKeyRowCount: 0
  counterexample: ['Example of a value without a match: 1.']
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/game-publisher-game-id-to-game#predicate
  '@type': ObjectProperty
  label: game
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/game-publisher-game-id-to-game#inverse
    '@type': ObjectProperty
    label: game_publishers
    namingBasis: concept-binding
  subjectConcept: concepts/game-publisher-assignment
  objectConcept: concepts/game
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/game-publisher-game-id-to-game
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/game-publisher-game-id-to-game#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '0.996335'
  distinctKeyCoverage: '0.996215'
  observation: [unmatched-nonnull-source-keys]
  violation: [row-coverage-below-policy, distinct-key-coverage-below-policy]
- '@type': LookupAssessment
  binding: mappings/game-publisher-game-id-to-game
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/game-publisher-game-id-to-game#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '0.996335'
  distinctKeyCoverage: '0.996215'
  observation: [unmatched-nonnull-source-keys]
claim:
- '@id': mappings/game-publisher-game-id-to-game#membership
  '@type': Claim
  statement: game_publisher rows refer to game rows through game_publisher.game_id = game.id.
  about: mappings/game-publisher-game-id-to-game
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/original-schema#game-publisher]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship game_publisher.game_id → game.id

game_publisher rows refer to game rows through game_publisher.game_id = game.id.

Predicate *game* (`game_publisher` → `game`), inverse *game_publishers* (`game` → `game_publisher`); named in the concept [game](../concepts/game.md). Measured: each `game_publisher` row has at most one game; 11317 of 11317 `game` keys have game_publishers, 1.0 on average.

Meaning: for a `game_publisher` row, the referenced `game` row is the game that is assigned to a publisher, as the concept [game](../concepts/game.md) (candidate) states for `game_publisher.game_id`.

Status: accepted, documented, verbatim; declared in the original SQLite schema of the database, not in this server's (`original-schema`).

Declared cardinality: each `game_publisher` row refers to 0 or 1 `game` row; each `game` row is referred to by any number of `game_publisher` rows.

## What the data shows

- `game_publisher` has 11732 rows; all have a value in `game_id`.
- 11689 of the 11732 rows with a value match a row in `game`; 43 do not, so an inner join drops them.
- `id` is unique in `game` (11317 rows, 11317 distinct values): the join returns at most one `game` row for each `game_publisher` row.
- The rows of `game_publisher` use 11317 of these 11317 values; 43 further values of `game_id` have no match.

Example of a value without a match: `1`.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): too few referring rows find a match (`row-coverage-below-policy`); too few distinct keys find a match (`distinct-key-coverage-below-policy`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
