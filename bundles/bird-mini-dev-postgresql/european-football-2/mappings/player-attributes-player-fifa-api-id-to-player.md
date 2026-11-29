---
type: relationship
title: player_attributes.player_fifa_api_id → player.player_fifa_api_id
description: Rows of player_attributes refer to rows of player, the player whose attributes are recorded (FIFA API id); declared in the original SQLite schema of the database, not in this server's.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': mappings/player-attributes-player-fifa-api-id-to-player
'@type': Relationship
isPartOf: ./
page: mappings/player-attributes-player-fifa-api-id-to-player.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/player-attributes
referencedTable: tables/player
candidateSource: original-schema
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
  profileTemplate: kordp:join-coverage-postgresql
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
  statement: player_attributes rows refer to player rows through player_attributes.player_fifa_api_id = player.player_fifa_api_id.
  about: mappings/player-attributes-player-fifa-api-id-to-player
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/original-schema#player-attributes]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship player_attributes.player_fifa_api_id → player.player_fifa_api_id

player_attributes rows refer to player rows through player_attributes.player_fifa_api_id = player.player_fifa_api_id.

Predicate *player (FIFA API id)* (`player_attributes` → `player`), inverse *attribute snapshots* (`player` → `player_attributes`); named in the concept [player](../concepts/player.md). Measured: each `player_attributes` row has at most one player (FIFA API id); 11060 of 11060 `player` keys have attribute snapshots, 16.6 on average.

Meaning: for a `player_attributes` row, the referenced `player` row is the player whose attributes are recorded (FIFA API id), as the concept [player](../concepts/player.md) (candidate) states for `player_attributes.player_fifa_api_id`.

Status: accepted, documented, verbatim; declared in the original SQLite schema of the database, not in this server's (`original-schema`).

Declared cardinality: each `player_attributes` row refers to 0 or 1 `player` row; each `player` row is referred to by any number of `player_attributes` rows.

## What the data shows

- `player_attributes` has 183978 rows; all have a value in `player_fifa_api_id`.
- 183929 of the 183978 rows with a value match a row in `player`; 49 do not, so an inner join drops them.
- `player_fifa_api_id` is unique in `player` (11060 rows, 11060 distinct values): the join returns at most one `player` row for each `player_attributes` row.
- The rows of `player_attributes` use 11060 of these 11060 values; 2 further values of `player_fifa_api_id` have no match.

Example of a value without a match: `197937`.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Fails the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (incompatible): too few referring rows find a match (`row-coverage-below-policy`); too few distinct keys find a match (`distinct-key-coverage-below-policy`).
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
