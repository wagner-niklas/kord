---
type: relationship
title: Match.away_player_11 → Player.player_api_id
description: Rows of Match refer to rows of Player, the eleventh away player in the starting lineup; declared in the original SQLite schema of the database, not in this server's.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/european-football-2/
'@id': mappings/match-away-player-11-to-player
'@type': Relationship
isPartOf: ./
page: mappings/match-away-player-11-to-player.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/match
referencedTable: tables/player
candidateSource: original-schema
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/match#col-away-player-11
  rightColumn: tables/player#col-player-api-id
profile:
  '@id': mappings/match-away-player-11-to-player#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-mysql
  sourceRowCount: 25979
  nullKeyRowCount: 1554
  sourceDistinctKeyCount: 3040
  matchedSourceRowCount: 24425
  matchedDistinctKeyCount: 3040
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
  '@id': mappings/match-away-player-11-to-player#predicate
  '@type': ObjectProperty
  label: away player 11
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/match-away-player-11-to-player#inverse
    '@type': ObjectProperty
    label: away matches as player 11
    namingBasis: concept-binding
  subjectConcept: concepts/football-match
  objectConcept: concepts/player
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/match-away-player-11-to-player
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/match-away-player-11-to-player#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
  violation: [required-source-key-is-null]
- '@type': LookupAssessment
  binding: mappings/match-away-player-11-to-player
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/match-away-player-11-to-player#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
  observation: [source-null-keys]
claim:
- '@id': mappings/match-away-player-11-to-player#membership
  '@type': Claim
  statement: Match rows refer to Player rows through Match.away_player_11 = Player.player_api_id.
  about: mappings/match-away-player-11-to-player
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/original-schema#match]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship Match.away_player_11 → Player.player_api_id

Match rows refer to Player rows through Match.away_player_11 = Player.player_api_id.

Predicate *away player 11* (`Match` → `Player`), inverse *away matches as player 11* (`Player` → `Match`); named in the concept [player](../concepts/player.md). Measured: each `Match` row has at most one away player 11; 3040 of 11060 `Player` keys have away matches as player 11, 8.0 on average.

Meaning: for a `Match` row, the referenced `Player` row is the eleventh away player in the starting lineup, as the concept [player](../concepts/player.md) (candidate) states for `Match.away_player_11`.

Status: accepted, documented, verbatim; declared in the original SQLite schema of the database, not in this server's (`original-schema`).

Declared cardinality: each `Match` row refers to 0 or 1 `Player` row; each `Player` row is referred to by any number of `Match` rows.

## What the data shows

- `Match` has 25979 rows; 1554 with NULL in `away_player_11` match nothing.
- 24425 of the 24425 rows with a value match a row in `Player`; none is unmatched.
- `player_api_id` is unique in `Player` (11060 rows, 11060 distinct values): the join returns at most one `Player` row for each `Match` row.
- The rows of `Match` use 3040 of these 11060 values.

Measured on the full tables with the query template `kordp:join-coverage-mysql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): some referring rows have no key (NULL) (`required-source-key-is-null`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
