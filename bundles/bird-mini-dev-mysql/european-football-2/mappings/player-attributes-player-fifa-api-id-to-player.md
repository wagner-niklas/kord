---
type: relationship
title: Player_Attributes.player_fifa_api_id → Player.player_fifa_api_id
description: Rows of Player_Attributes refer to rows of Player, the player whose attributes are recorded (FIFA API id); declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/european-football-2/
'@id': mappings/player-attributes-player-fifa-api-id-to-player
'@type': Relationship
isPartOf: ./
page: mappings/player-attributes-player-fifa-api-id-to-player.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/player-attributes
referencedTable: tables/player
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/player-attributes#col-player-fifa-api-id
  rightColumn: tables/player#col-player-fifa-api-id
profile:
  '@id': mappings/player-attributes-player-fifa-api-id-to-player#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-mysql
  sourceRowCount: 183929
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 11060
  matchedSourceRowCount: 183929
  matchedDistinctKeyCount: 11060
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
  '@id': mappings/player-attributes-player-fifa-api-id-to-player#predicate
  '@type': ObjectProperty
  label: player (FIFA API id)
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/player-attributes-player-fifa-api-id-to-player#inverse
    '@type': ObjectProperty
    label: attribute snapshots
    namingBasis: concept-binding
  subjectConcept: concepts/player-attribute-snapshot
  objectConcept: concepts/player
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/player-attributes-player-fifa-api-id-to-player
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/player-attributes-player-fifa-api-id-to-player#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/player-attributes-player-fifa-api-id-to-player
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/player-attributes-player-fifa-api-id-to-player#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/player-attributes-player-fifa-api-id-to-player#membership
  '@type': Claim
  statement: Player_Attributes rows refer to Player rows through Player_Attributes.player_fifa_api_id = Player.player_fifa_api_id.
  about: mappings/player-attributes-player-fifa-api-id-to-player
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#player-attributes]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship Player_Attributes.player_fifa_api_id → Player.player_fifa_api_id

Player_Attributes rows refer to Player rows through Player_Attributes.player_fifa_api_id = Player.player_fifa_api_id.

Predicate *player (FIFA API id)* (`Player_Attributes` → `Player`), inverse *attribute snapshots* (`Player` → `Player_Attributes`); named in the concept [player](../concepts/player.md). Measured: each `Player_Attributes` row has exactly one player (FIFA API id); 11060 of 11060 `Player` keys have attribute snapshots, 16.6 on average.

Meaning: for a `Player_Attributes` row, the referenced `Player` row is the player whose attributes are recorded (FIFA API id), as the concept [player](../concepts/player.md) (candidate) states for `Player_Attributes.player_fifa_api_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `Player_Attributes` row refers to 0 or 1 `Player` row; each `Player` row is referred to by any number of `Player_Attributes` rows.

## What the data shows

- `Player_Attributes` has 183929 rows; all have a value in `player_fifa_api_id`.
- 183929 of the 183929 rows with a value match a row in `Player`; none is unmatched.
- `player_fifa_api_id` is unique in `Player` (11060 rows, 11060 distinct values): the join returns at most one `Player` row for each `Player_Attributes` row.
- The rows of `Player_Attributes` use 11060 of these 11060 values.

Measured on the full tables with the query template `kordp:join-coverage-mysql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
