---
type: relationship
title: Player_Attributes.player_fifa_api_id → Player.player_fifa_api_id
description: Rows of Player_Attributes refer to rows of Player, the player whose attributes are recorded (FIFA API identifier); declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/european-football-2/
'@id': mappings/player-attributes-player-fifa-api-id-to-player
'@type': Relationship
isPartOf: ./
page: mappings/player-attributes-player-fifa-api-id-to-player.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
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
  profileTemplate: kordp:join-coverage-sqlite
  sourceRowCount: 183978
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 11062
  matchedSourceRowCount: 183929
  matchedDistinctKeyCount: 11060
  orphanRowCount: 49
  targetRowCount: 11060
  targetDistinctKeyCount: 11060
  targetNullKeyRowCount: 0
  counterexample: ['Example of a value without a match: 197937.']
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
  label: player by FIFA API id
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/player-attributes-player-fifa-api-id-to-player#inverse
    '@type': ObjectProperty
    label: attribute records by FIFA API id
    namingBasis: concept-binding
  subjectConcept: concepts/player-attribute-snapshot
  objectConcept: concepts/player
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/player-attributes-player-fifa-api-id-to-player
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/player-attributes-player-fifa-api-id-to-player#profile}
  scope: scopes/snapshot-v1
  checkResult: incompatible
  rowCoverage: '0.999734'
  distinctKeyCoverage: '0.999819'
  observation: [unmatched-nonnull-source-keys]
  violation: [row-coverage-below-policy, distinct-key-coverage-below-policy]
- '@type': LookupAssessment
  binding: mappings/player-attributes-player-fifa-api-id-to-player
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/player-attributes-player-fifa-api-id-to-player#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '0.999734'
  distinctKeyCoverage: '0.999819'
  observation: [unmatched-nonnull-source-keys]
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

Predicate *player by FIFA API id* (`Player_Attributes` → `Player`), inverse *attribute records by FIFA API id* (`Player` → `Player_Attributes`); named in the concept [player](../concepts/player.md). Measured: each `Player_Attributes` row has at most one player by FIFA API id; 11060 of 11060 `Player` keys have attribute records by FIFA API id, 16.6 on average.

Meaning: for a `Player_Attributes` row, the referenced `Player` row is the player whose attributes are recorded (FIFA API identifier), as the concept [player](../concepts/player.md) (candidate) states for `Player_Attributes.player_fifa_api_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `Player_Attributes` row refers to 0 or 1 `Player` row; each `Player` row is referred to by any number of `Player_Attributes` rows.

## What the data shows

- `Player_Attributes` has 183978 rows; all have a value in `player_fifa_api_id`.
- 183929 of the 183978 rows with a value match a row in `Player`; 49 do not, so an inner join drops them.
- `player_fifa_api_id` is unique in `Player` (11060 rows, 11060 distinct values): the join returns at most one `Player` row for each `Player_Attributes` row.
- The rows of `Player_Attributes` use 11060 of these 11060 values; 2 further values of `player_fifa_api_id` have no match.

Example of a value without a match: `197937`.

Measured on the full tables with the query template `kordp:join-coverage-sqlite` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): too few referring rows find a match (`row-coverage-below-policy`); too few distinct keys find a match (`distinct-key-coverage-below-policy`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
