---
type: relationship
title: game_platform.game_publisher_id → game_publisher.id
description: Rows of game_platform refer to rows of game_publisher, the game publisher assignment for a specific release; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': mappings/game-platform-game-publisher-id-to-game-publisher
'@type': Relationship
isPartOf: ./
page: mappings/game-platform-game-publisher-id-to-game-publisher.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/game-platform
referencedTable: tables/game-publisher
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/game-platform#col-game-publisher-id
  rightColumn: tables/game-publisher#col-id
profile:
  '@id': mappings/game-platform-game-publisher-id-to-game-publisher#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 16326
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 11732
  matchedSourceRowCount: 16326
  matchedDistinctKeyCount: 11732
  orphanRowCount: 0
  targetRowCount: 11732
  targetDistinctKeyCount: 11732
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/game-platform-game-publisher-id-to-game-publisher#predicate
  '@type': ObjectProperty
  label: game publisher assignment
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/game-platform-game-publisher-id-to-game-publisher#inverse
    '@type': ObjectProperty
    label: game platform releases
    namingBasis: concept-binding
  subjectConcept: concepts/game-platform-release
  objectConcept: concepts/game-publisher-assignment
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/game-platform-game-publisher-id-to-game-publisher
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/game-platform-game-publisher-id-to-game-publisher#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/game-platform-game-publisher-id-to-game-publisher
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/game-platform-game-publisher-id-to-game-publisher#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/game-platform-game-publisher-id-to-game-publisher#membership
  '@type': Claim
  statement: game_platform rows refer to game_publisher rows through game_platform.game_publisher_id = game_publisher.id.
  about: mappings/game-platform-game-publisher-id-to-game-publisher
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#game-platform]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship game_platform.game_publisher_id → game_publisher.id

game_platform rows refer to game_publisher rows through game_platform.game_publisher_id = game_publisher.id.

Predicate *game publisher assignment* (`game_platform` → `game_publisher`), inverse *game platform releases* (`game_publisher` → `game_platform`); named in the concept [game publisher assignment](../concepts/game-publisher-assignment.md). Measured: each `game_platform` row has exactly one game publisher assignment; 11732 of 11732 `game_publisher` keys have game platform releases, 1.4 on average.

Meaning: for a `game_platform` row, the referenced `game_publisher` row is the game publisher assignment for a specific release, as the concept [game publisher assignment](../concepts/game-publisher-assignment.md) (candidate) states for `game_platform.game_publisher_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `game_platform` row refers to 0 or 1 `game_publisher` row; each `game_publisher` row is referred to by any number of `game_platform` rows.

## What the data shows

- `game_platform` has 16326 rows; all have a value in `game_publisher_id`.
- 16326 of the 16326 rows with a value match a row in `game_publisher`; none is unmatched.
- `id` is unique in `game_publisher` (11732 rows, 11732 distinct values): the join returns at most one `game_publisher` row for each `game_platform` row.
- The rows of `game_platform` use 11732 of these 11732 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
