---
type: relationship
title: region_sales.game_platform_id → game_platform.id
description: Rows of region_sales refer to rows of game_platform, the game platform release for which sales are recorded; declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': mappings/region-sales-game-platform-id-to-game-platform
'@type': Relationship
isPartOf: ./
page: mappings/region-sales-game-platform-id-to-game-platform.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/region-sales
referencedTable: tables/game-platform
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/region-sales#col-game-platform-id
  rightColumn: tables/game-platform#col-id
profile:
  '@id': mappings/region-sales-game-platform-id-to-game-platform#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 65320
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 16326
  matchedSourceRowCount: 65320
  matchedDistinctKeyCount: 16326
  orphanRowCount: 0
  targetRowCount: 16326
  targetDistinctKeyCount: 16326
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/region-sales-game-platform-id-to-game-platform#predicate
  '@type': ObjectProperty
  label: game platform release
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/region-sales-game-platform-id-to-game-platform#inverse
    '@type': ObjectProperty
    label: region sales
    namingBasis: concept-binding
  subjectConcept: concepts/regional-game-platform-sales
  objectConcept: concepts/game-platform-release
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/region-sales-game-platform-id-to-game-platform
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/region-sales-game-platform-id-to-game-platform#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/region-sales-game-platform-id-to-game-platform
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/region-sales-game-platform-id-to-game-platform#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/region-sales-game-platform-id-to-game-platform#membership
  '@type': Claim
  statement: region_sales rows refer to game_platform rows through region_sales.game_platform_id = game_platform.id.
  about: mappings/region-sales-game-platform-id-to-game-platform
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#region-sales]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship region_sales.game_platform_id → game_platform.id

region_sales rows refer to game_platform rows through region_sales.game_platform_id = game_platform.id.

Predicate *game platform release* (`region_sales` → `game_platform`), inverse *region sales* (`game_platform` → `region_sales`); named in the concept [game platform release](../concepts/game-platform-release.md). Measured: each `region_sales` row has exactly one game platform release; 16326 of 16326 `game_platform` keys have region sales, 4.0 on average.

Meaning: for a `region_sales` row, the referenced `game_platform` row is the game platform release for which sales are recorded, as the concept [game platform release](../concepts/game-platform-release.md) (candidate) states for `region_sales.game_platform_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `region_sales` row refers to 0 or 1 `game_platform` row; each `game_platform` row is referred to by any number of `region_sales` rows.

## What the data shows

- `region_sales` has 65320 rows; all have a value in `game_platform_id`.
- 65320 of the 65320 rows with a value match a row in `game_platform`; none is unmatched.
- `id` is unique in `game_platform` (16326 rows, 16326 distinct values): the join returns at most one `game_platform` row for each `region_sales` row.
- The rows of `region_sales` use 16326 of these 16326 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
