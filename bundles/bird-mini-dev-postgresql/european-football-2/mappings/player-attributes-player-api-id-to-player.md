---
type: relationship
title: player_attributes.player_api_id → player.player_api_id
description: Rows of player_attributes refer to rows of player, the player whose attributes are recorded (API id); declared in the schema.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': mappings/player-attributes-player-api-id-to-player
'@type': Relationship
isPartOf: ./
page: mappings/player-attributes-player-api-id-to-player.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceTable: tables/player-attributes
referencedTable: tables/player
candidateSource: declared
columnPairs:
- '@type': ColumnPair
  position: 1
  leftColumn: tables/player-attributes#col-player-api-id
  rightColumn: tables/player#col-player-api-id
profile:
  '@id': mappings/player-attributes-player-api-id-to-player#profile
  '@type': Profile
  snapshot: references/database-snapshot
  sampled: false
  profileTemplate: kordp:join-coverage-postgresql
  sourceRowCount: 183978
  nullKeyRowCount: 0
  sourceDistinctKeyCount: 11060
  matchedSourceRowCount: 183978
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
  '@id': mappings/player-attributes-player-api-id-to-player#predicate
  '@type': ObjectProperty
  label: player (API id)
  namingBasis: concept-binding
  inverseOf:
    '@id': mappings/player-attributes-player-api-id-to-player#inverse
    '@type': ObjectProperty
    label: attribute snapshots
    namingBasis: concept-binding
  subjectConcept: concepts/player-attribute-snapshot
  objectConcept: concepts/player
lookupAssessment:
- '@type': LookupAssessment
  binding: mappings/player-attributes-player-api-id-to-player
  lookupPolicy: policies/pipeline-required-lookup-v1
  profile: {'@id': mappings/player-attributes-player-api-id-to-player#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
- '@type': LookupAssessment
  binding: mappings/player-attributes-player-api-id-to-player
  lookupPolicy: policies/pipeline-optional-lookup-v1
  profile: {'@id': mappings/player-attributes-player-api-id-to-player#profile}
  scope: scopes/snapshot-v1
  checkResult: compatible
  rowCoverage: '1.0'
  distinctKeyCoverage: '1.0'
claim:
- '@id': mappings/player-attributes-player-api-id-to-player#membership
  '@type': Claim
  statement: player_attributes rows refer to player rows through player_attributes.player_api_id = player.player_api_id.
  about: mappings/player-attributes-player-api-id-to-player
  scope: scopes/snapshot-v1
  evidenceBasis: declared
  evidence: [references/database-schema#player-attributes]
  lifecycle: accepted
  extractionMethod: verbatim
  assessment: {'@type': Assessment, supportState: supported}
---

# Relationship player_attributes.player_api_id → player.player_api_id

player_attributes rows refer to player rows through player_attributes.player_api_id = player.player_api_id.

Predicate *player (API id)* (`player_attributes` → `player`), inverse *attribute snapshots* (`player` → `player_attributes`); named in the concept [player](../concepts/player.md). Measured: each `player_attributes` row has exactly one player (API id); 11060 of 11060 `player` keys have attribute snapshots, 16.6 on average.

Meaning: for a `player_attributes` row, the referenced `player` row is the player whose attributes are recorded (API id), as the concept [player](../concepts/player.md) (candidate) states for `player_attributes.player_api_id`.

Status: accepted, declared, verbatim; declared in the schema (`declared`).

Declared cardinality: each `player_attributes` row refers to 0 or 1 `player` row; each `player` row is referred to by any number of `player_attributes` rows.

## What the data shows

- `player_attributes` has 183978 rows; all have a value in `player_api_id`.
- 183978 of the 183978 rows with a value match a row in `player`; none is unmatched.
- `player_api_id` is unique in `player` (11060 rows, 11060 distinct values): the join returns at most one `player` row for each `player_attributes` row.
- The rows of `player_attributes` use 11060 of these 11060 values.

Measured on the full tables with the query template `kordp:join-coverage-postgresql` of the profile vocabulary; the counts are in the page header under `profile`.

## Lookup policies

Whether the measured counts pass the [lookup policies](../index.md#policies); passing means the counts fit, not that the relationship is meant.

- Passes the [Pipeline required lookup policy](../policies/pipeline-required-lookup-v1.md) (compatible): every referring row has a key, and every key finds exactly one referenced row, so an inner join keeps every row.
- Passes the [Pipeline optional lookup policy](../policies/pipeline-optional-lookup-v1.md) (compatible): a referring row may have no key (NULL), and at least 95% of the keys find exactly one referenced row; the others match nothing.
