---
type: relationship
title: Match.home_player_11 → Player.player_api_id
description: Rows of Match refer to rows of Player, the eleventh home player in the starting lineup; declared in the original SQLite schema of the database, not in this server's.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/european-football-2/
'@id': mappings/match-home-player-11-to-player
'@type': Relationship
isPartOf: ./
page: mappings/match-home-player-11-to-player.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/match
referencedTable: tables/player
candidateSource: original-schema
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/match#col-home-player-11
  rightColumn: tables/player#col-player-api-id
profile:
  '@id': mappings/match-home-player-11-to-player#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-mysql
  sourceRowCount: 25979
  nullKeyRowCount: 1555
  sourceDistinctKeyCount: 2890
  matchedSourceRowCount: 24424
  matchedDistinctKeyCount: 2890
  orphanRowCount: 0
  targetRowCount: 11060
  targetDistinctKeyCount: 11060
  targetNullKeyRowCount: 0
lifecycle: accepted
cardinality:
  '@type': Cardinality
  sourceToTargetMinimum: 0
  targetToSourceMinimum: 0
  targetToSourceMaximumState: unbounded
  sourceToTargetMaximum: 1
predicate:
  '@id': mappings/match-home-player-11-to-player#predicate
  '@type': ObjectProperty
  label: home player 11
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/match-home-player-11-to-player#inverse
    '@type': ObjectProperty
    label: home matches as player 11
    namingBasis: concept-binding
  subjectConcept: concepts/football-match
  objectConcept: concepts/player
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/match-home-player-11-to-player
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/match-home-player-11-to-player#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
  violation: [required-source-key-is-null]
- '@type': LookupAssessment
  binding: mappings/match-home-player-11-to-player
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/match-home-player-11-to-player#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
claim:
- '@id': mappings/match-home-player-11-to-player#membership
  '@type': Claim
  statement: Match rows refer to Player rows through Match.home_player_11 = Player.player_api_id.
  about: mappings/match-home-player-11-to-player
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/original-schema#match]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship Match.home_player_11 → Player.player_api_id

Match rows refer to Player rows through Match.home_player_11 = Player.player_api_id.

Predicate *home player 11* (`Match` → `Player`), inverse *home matches as player 11* (`Player` → `Match`); named in the concept [player](../concepts/player.md). Measured: each `Match` row has at most one home player 11; 2890 of 11060 `Player` keys have home matches as player 11, 8.5 on average.

Meaning: for a `Match` row, the referenced `Player` row is the eleventh home player in the starting lineup, as the concept [player](../concepts/player.md) (candidate) states for `Match.home_player_11`.

Status: accepted, documented, verbatim; declared in the original SQLite schema of the database, not in this server's (`original-schema`).

Declared cardinality: each `Match` row refers to 0 or 1 `Player` row; each `Player` row is referred to by any number of `Match` rows.

## What the data shows

- `Match` has 25979 rows; 1555 with NULL in `home_player_11` match nothing.
- 24424 of the 24424 rows with a value match a row in `Player`; none is unmatched.
- `player_api_id` is unique in `Player` (11060 rows, 11060 distinct values): the join returns at most one `Player` row for each `Match` row.
- The rows of `Match` use 2890 of these 11060 values.

Measured on the full tables with the query template `kordp:join-coverage-mysql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referring rows have no key (NULL) (`required-source-key-is-null`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
