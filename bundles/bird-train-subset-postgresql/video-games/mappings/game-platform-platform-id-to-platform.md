---
type: relationship
title: game_platform.platform_id → platform.id
description: Rows of game_platform refer to rows of platform, the platform on which the game is released; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': mappings/game-platform-platform-id-to-platform
'@type': Relationship
isPartOf: ./
page: mappings/game-platform-platform-id-to-platform.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/game-platform
referencedTable: tables/platform
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/game-platform#col-platform-id
  rightColumn: tables/platform#col-id
profile:
  '@id': mappings/game-platform-platform-id-to-platform#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 16326
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 31
  matchedSourceRowCount: 16326
  matchedDistinctKeyCount: 31
  orphanRowCount: 0
  targetRowCount: 31
  targetDistinctKeyCount: 31
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/game-platform-platform-id-to-platform#predicate
  '@type': ObjectProperty
  label: platform
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/game-platform-platform-id-to-platform#inverse
    '@type': ObjectProperty
    label: game platform releases
    namingBasis: concept-binding
  subjectConcept: concepts/game-platform-release
  objectConcept: concepts/platform
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/game-platform-platform-id-to-platform
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/game-platform-platform-id-to-platform#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/game-platform-platform-id-to-platform
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/game-platform-platform-id-to-platform#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/game-platform-platform-id-to-platform#membership
  '@type': Claim
  statement: game_platform rows refer to platform rows through game_platform.platform_id = platform.id.
  about: mappings/game-platform-platform-id-to-platform
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#game-platform]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship game_platform.platform_id → platform.id

game_platform rows refer to platform rows through game_platform.platform_id = platform.id.

Predicate *platform* (`game_platform` → `platform`), inverse *game platform releases* (`platform` → `game_platform`); named in the concept [platform](../concepts/platform.md). Measured: each `game_platform` row has exactly one platform; 31 of 31 `platform` keys have game platform releases, 526.6 on average.

Meaning: for a `game_platform` row, the referenced `platform` row is the platform on which the game is released, as the concept [platform](../concepts/platform.md) (candidate) states for `game_platform.platform_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `game_platform` row refers to 0 or 1 `platform` row; each `platform` row is referred to by any number of `game_platform` rows.

## What the data shows

- `game_platform` has 16326 rows; all have a value in `platform_id`.
- 16326 of the 16326 rows with a value match a row in `platform`; none is unmatched.
- `id` is unique in `platform` (31 rows, 31 distinct values): the join returns at most one `platform` row for each `game_platform` row.
- The rows of `game_platform` use 31 of these 31 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
