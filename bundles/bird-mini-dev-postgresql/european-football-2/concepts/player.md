---
type: concept
title: player
description: A football player, identified by its API id and FIFA API id, with personal attributes such as name, birthday, height, and weight.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': concepts/player
'@type': Concept
isPartOf: ./
page: concepts/player.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/player]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/player#col-player-name
  scopeTable: tables/player
  role: label
  description: name of the player
  label: player.player_name
- '@type': Mapping
  mapsColumn: tables/match#col-home-player-1
  scopeTable: tables/match
  role: reference
  description: first home player in the starting lineup
  label: match.home_player_1
- '@type': Mapping
  mapsColumn: tables/match#col-home-player-2
  scopeTable: tables/match
  role: reference
  description: second home player in the starting lineup
  label: match.home_player_2
- '@type': Mapping
  mapsColumn: tables/match#col-home-player-3
  scopeTable: tables/match
  role: reference
  description: third home player in the starting lineup
  label: match.home_player_3
- '@type': Mapping
  mapsColumn: tables/match#col-home-player-4
  scopeTable: tables/match
  role: reference
  description: fourth home player in the starting lineup
  label: match.home_player_4
- '@type': Mapping
  mapsColumn: tables/match#col-home-player-5
  scopeTable: tables/match
  role: reference
  description: fifth home player in the starting lineup
  label: match.home_player_5
- '@type': Mapping
  mapsColumn: tables/match#col-home-player-6
  scopeTable: tables/match
  role: reference
  description: sixth home player in the starting lineup
  label: match.home_player_6
- '@type': Mapping
  mapsColumn: tables/match#col-home-player-7
  scopeTable: tables/match
  role: reference
  description: seventh home player in the starting lineup
  label: match.home_player_7
- '@type': Mapping
  mapsColumn: tables/match#col-home-player-8
  scopeTable: tables/match
  role: reference
  description: eighth home player in the starting lineup
  label: match.home_player_8
- '@type': Mapping
  mapsColumn: tables/match#col-home-player-9
  scopeTable: tables/match
  role: reference
  description: ninth home player in the starting lineup
  label: match.home_player_9
- '@type': Mapping
  mapsColumn: tables/match#col-home-player-10
  scopeTable: tables/match
  role: reference
  description: tenth home player in the starting lineup
  label: match.home_player_10
- '@type': Mapping
  mapsColumn: tables/match#col-home-player-11
  scopeTable: tables/match
  role: reference
  description: eleventh home player in the starting lineup
  label: match.home_player_11
- '@type': Mapping
  mapsColumn: tables/match#col-away-player-1
  scopeTable: tables/match
  role: reference
  description: first away player in the starting lineup
  label: match.away_player_1
- '@type': Mapping
  mapsColumn: tables/match#col-away-player-2
  scopeTable: tables/match
  role: reference
  description: second away player in the starting lineup
  label: match.away_player_2
- '@type': Mapping
  mapsColumn: tables/match#col-away-player-3
  scopeTable: tables/match
  role: reference
  description: third away player in the starting lineup
  label: match.away_player_3
- '@type': Mapping
  mapsColumn: tables/match#col-away-player-4
  scopeTable: tables/match
  role: reference
  description: fourth away player in the starting lineup
  label: match.away_player_4
- '@type': Mapping
  mapsColumn: tables/match#col-away-player-5
  scopeTable: tables/match
  role: reference
  description: fifth away player in the starting lineup
  label: match.away_player_5
- '@type': Mapping
  mapsColumn: tables/match#col-away-player-6
  scopeTable: tables/match
  role: reference
  description: sixth away player in the starting lineup
  label: match.away_player_6
- '@type': Mapping
  mapsColumn: tables/match#col-away-player-7
  scopeTable: tables/match
  role: reference
  description: seventh away player in the starting lineup
  label: match.away_player_7
- '@type': Mapping
  mapsColumn: tables/match#col-away-player-8
  scopeTable: tables/match
  role: reference
  description: eighth away player in the starting lineup
  label: match.away_player_8
- '@type': Mapping
  mapsColumn: tables/match#col-away-player-9
  scopeTable: tables/match
  role: reference
  description: ninth away player in the starting lineup
  label: match.away_player_9
- '@type': Mapping
  mapsColumn: tables/match#col-away-player-10
  scopeTable: tables/match
  role: reference
  description: tenth away player in the starting lineup
  label: match.away_player_10
- '@type': Mapping
  mapsColumn: tables/match#col-away-player-11
  scopeTable: tables/match
  role: reference
  description: eleventh away player in the starting lineup
  label: match.away_player_11
- '@type': Mapping
  mapsColumn: tables/player-attributes#col-player-api-id
  scopeTable: tables/player-attributes
  role: reference
  description: player whose attributes are recorded (API id)
  label: player_attributes.player_api_id
- '@type': Mapping
  mapsColumn: tables/player-attributes#col-player-fifa-api-id
  scopeTable: tables/player-attributes
  role: reference
  description: player whose attributes are recorded (FIFA API id)
  label: player_attributes.player_fifa_api_id
claim:
- '@id': concepts/player#definition
  '@type': Claim
  statement: A football player, identified by its API id and FIFA API id, with personal attributes such as name, birthday, height, and weight.
  about: concepts/player
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#player-player-api-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the id of the player api
  assessment: {'@type': Assessment, supportState: supported}
---

# player

A football player, identified by its API id and FIFA API id, with personal attributes such as name, birthday, height, and weight.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#player-player-api-id`](../references/database-description.md#player-player-api-id): “the id of the player api”

Instances: rows of [`player`](../tables/player.md), named by `player_name`; its other columns are on the table page.

## Columns

- [`player.player_name`](../tables/player.md) (label): name of the player. Reached from `match` via `away_player_1` ([mappings/match-away-player-1-to-player](../mappings/match-away-player-1-to-player.md), accepted); `match` via `away_player_10` ([mappings/match-away-player-10-to-player](../mappings/match-away-player-10-to-player.md), accepted); `match` via `away_player_11` ([mappings/match-away-player-11-to-player](../mappings/match-away-player-11-to-player.md), accepted); `match` via `away_player_2` ([mappings/match-away-player-2-to-player](../mappings/match-away-player-2-to-player.md), accepted); `match` via `away_player_3` ([mappings/match-away-player-3-to-player](../mappings/match-away-player-3-to-player.md), accepted); `match` via `away_player_4` ([mappings/match-away-player-4-to-player](../mappings/match-away-player-4-to-player.md), accepted); `match` via `away_player_5` ([mappings/match-away-player-5-to-player](../mappings/match-away-player-5-to-player.md), accepted); `match` via `away_player_6` ([mappings/match-away-player-6-to-player](../mappings/match-away-player-6-to-player.md), accepted); `match` via `away_player_7` ([mappings/match-away-player-7-to-player](../mappings/match-away-player-7-to-player.md), accepted); `match` via `away_player_8` ([mappings/match-away-player-8-to-player](../mappings/match-away-player-8-to-player.md), accepted); `match` via `away_player_9` ([mappings/match-away-player-9-to-player](../mappings/match-away-player-9-to-player.md), accepted); `match` via `home_player_1` ([mappings/match-home-player-1-to-player](../mappings/match-home-player-1-to-player.md), accepted); `match` via `home_player_10` ([mappings/match-home-player-10-to-player](../mappings/match-home-player-10-to-player.md), accepted); `match` via `home_player_11` ([mappings/match-home-player-11-to-player](../mappings/match-home-player-11-to-player.md), accepted); `match` via `home_player_2` ([mappings/match-home-player-2-to-player](../mappings/match-home-player-2-to-player.md), accepted); `match` via `home_player_3` ([mappings/match-home-player-3-to-player](../mappings/match-home-player-3-to-player.md), accepted); `match` via `home_player_4` ([mappings/match-home-player-4-to-player](../mappings/match-home-player-4-to-player.md), accepted); `match` via `home_player_5` ([mappings/match-home-player-5-to-player](../mappings/match-home-player-5-to-player.md), accepted); `match` via `home_player_6` ([mappings/match-home-player-6-to-player](../mappings/match-home-player-6-to-player.md), accepted); `match` via `home_player_7` ([mappings/match-home-player-7-to-player](../mappings/match-home-player-7-to-player.md), accepted); `match` via `home_player_8` ([mappings/match-home-player-8-to-player](../mappings/match-home-player-8-to-player.md), accepted); `match` via `home_player_9` ([mappings/match-home-player-9-to-player](../mappings/match-home-player-9-to-player.md), accepted); `player_attributes` via `player_api_id` ([mappings/player-attributes-player-api-id-to-player](../mappings/player-attributes-player-api-id-to-player.md), accepted); `player_attributes` via `player_fifa_api_id` ([mappings/player-attributes-player-fifa-api-id-to-player](../mappings/player-attributes-player-fifa-api-id-to-player.md), accepted).
- [`match.home_player_1`](../tables/match.md) (reference): first home player in the starting lineup. Refers to `player` through [mappings/match-home-player-1-to-player](../mappings/match-home-player-1-to-player.md) (accepted).
- [`match.home_player_2`](../tables/match.md) (reference): second home player in the starting lineup. Refers to `player` through [mappings/match-home-player-2-to-player](../mappings/match-home-player-2-to-player.md) (accepted).
- [`match.home_player_3`](../tables/match.md) (reference): third home player in the starting lineup. Refers to `player` through [mappings/match-home-player-3-to-player](../mappings/match-home-player-3-to-player.md) (accepted).
- [`match.home_player_4`](../tables/match.md) (reference): fourth home player in the starting lineup. Refers to `player` through [mappings/match-home-player-4-to-player](../mappings/match-home-player-4-to-player.md) (accepted).
- [`match.home_player_5`](../tables/match.md) (reference): fifth home player in the starting lineup. Refers to `player` through [mappings/match-home-player-5-to-player](../mappings/match-home-player-5-to-player.md) (accepted).
- [`match.home_player_6`](../tables/match.md) (reference): sixth home player in the starting lineup. Refers to `player` through [mappings/match-home-player-6-to-player](../mappings/match-home-player-6-to-player.md) (accepted).
- [`match.home_player_7`](../tables/match.md) (reference): seventh home player in the starting lineup. Refers to `player` through [mappings/match-home-player-7-to-player](../mappings/match-home-player-7-to-player.md) (accepted).
- [`match.home_player_8`](../tables/match.md) (reference): eighth home player in the starting lineup. Refers to `player` through [mappings/match-home-player-8-to-player](../mappings/match-home-player-8-to-player.md) (accepted).
- [`match.home_player_9`](../tables/match.md) (reference): ninth home player in the starting lineup. Refers to `player` through [mappings/match-home-player-9-to-player](../mappings/match-home-player-9-to-player.md) (accepted).
- [`match.home_player_10`](../tables/match.md) (reference): tenth home player in the starting lineup. Refers to `player` through [mappings/match-home-player-10-to-player](../mappings/match-home-player-10-to-player.md) (accepted).
- [`match.home_player_11`](../tables/match.md) (reference): eleventh home player in the starting lineup. Refers to `player` through [mappings/match-home-player-11-to-player](../mappings/match-home-player-11-to-player.md) (accepted).
- [`match.away_player_1`](../tables/match.md) (reference): first away player in the starting lineup. Refers to `player` through [mappings/match-away-player-1-to-player](../mappings/match-away-player-1-to-player.md) (accepted).
- [`match.away_player_2`](../tables/match.md) (reference): second away player in the starting lineup. Refers to `player` through [mappings/match-away-player-2-to-player](../mappings/match-away-player-2-to-player.md) (accepted).
- [`match.away_player_3`](../tables/match.md) (reference): third away player in the starting lineup. Refers to `player` through [mappings/match-away-player-3-to-player](../mappings/match-away-player-3-to-player.md) (accepted).
- [`match.away_player_4`](../tables/match.md) (reference): fourth away player in the starting lineup. Refers to `player` through [mappings/match-away-player-4-to-player](../mappings/match-away-player-4-to-player.md) (accepted).
- [`match.away_player_5`](../tables/match.md) (reference): fifth away player in the starting lineup. Refers to `player` through [mappings/match-away-player-5-to-player](../mappings/match-away-player-5-to-player.md) (accepted).
- [`match.away_player_6`](../tables/match.md) (reference): sixth away player in the starting lineup. Refers to `player` through [mappings/match-away-player-6-to-player](../mappings/match-away-player-6-to-player.md) (accepted).
- [`match.away_player_7`](../tables/match.md) (reference): seventh away player in the starting lineup. Refers to `player` through [mappings/match-away-player-7-to-player](../mappings/match-away-player-7-to-player.md) (accepted).
- [`match.away_player_8`](../tables/match.md) (reference): eighth away player in the starting lineup. Refers to `player` through [mappings/match-away-player-8-to-player](../mappings/match-away-player-8-to-player.md) (accepted).
- [`match.away_player_9`](../tables/match.md) (reference): ninth away player in the starting lineup. Refers to `player` through [mappings/match-away-player-9-to-player](../mappings/match-away-player-9-to-player.md) (accepted).
- [`match.away_player_10`](../tables/match.md) (reference): tenth away player in the starting lineup. Refers to `player` through [mappings/match-away-player-10-to-player](../mappings/match-away-player-10-to-player.md) (accepted).
- [`match.away_player_11`](../tables/match.md) (reference): eleventh away player in the starting lineup. Refers to `player` through [mappings/match-away-player-11-to-player](../mappings/match-away-player-11-to-player.md) (accepted).
- [`player_attributes.player_api_id`](../tables/player-attributes.md) (reference): player whose attributes are recorded (API id). Refers to `player` through [mappings/player-attributes-player-api-id-to-player](../mappings/player-attributes-player-api-id-to-player.md) (accepted).
- [`player_attributes.player_fifa_api_id`](../tables/player-attributes.md) (reference): player whose attributes are recorded (FIFA API id). Refers to `player` through [mappings/player-attributes-player-fifa-api-id-to-player](../mappings/player-attributes-player-fifa-api-id-to-player.md) (accepted).

## Relationships of its table

- [match.away_player_1 → player.player_api_id](../mappings/match-away-player-1-to-player.md) (accepted)
- [match.away_player_10 → player.player_api_id](../mappings/match-away-player-10-to-player.md) (accepted)
- [match.away_player_11 → player.player_api_id](../mappings/match-away-player-11-to-player.md) (accepted)
- [match.away_player_2 → player.player_api_id](../mappings/match-away-player-2-to-player.md) (accepted)
- [match.away_player_3 → player.player_api_id](../mappings/match-away-player-3-to-player.md) (accepted)
- [match.away_player_4 → player.player_api_id](../mappings/match-away-player-4-to-player.md) (accepted)
- [match.away_player_5 → player.player_api_id](../mappings/match-away-player-5-to-player.md) (accepted)
- [match.away_player_6 → player.player_api_id](../mappings/match-away-player-6-to-player.md) (accepted)
- [match.away_player_7 → player.player_api_id](../mappings/match-away-player-7-to-player.md) (accepted)
- [match.away_player_8 → player.player_api_id](../mappings/match-away-player-8-to-player.md) (accepted)
- [match.away_player_9 → player.player_api_id](../mappings/match-away-player-9-to-player.md) (accepted)
- [match.home_player_1 → player.player_api_id](../mappings/match-home-player-1-to-player.md) (accepted)
- [match.home_player_10 → player.player_api_id](../mappings/match-home-player-10-to-player.md) (accepted)
- [match.home_player_11 → player.player_api_id](../mappings/match-home-player-11-to-player.md) (accepted)
- [match.home_player_2 → player.player_api_id](../mappings/match-home-player-2-to-player.md) (accepted)
- [match.home_player_3 → player.player_api_id](../mappings/match-home-player-3-to-player.md) (accepted)
- [match.home_player_4 → player.player_api_id](../mappings/match-home-player-4-to-player.md) (accepted)
- [match.home_player_5 → player.player_api_id](../mappings/match-home-player-5-to-player.md) (accepted)
- [match.home_player_6 → player.player_api_id](../mappings/match-home-player-6-to-player.md) (accepted)
- [match.home_player_7 → player.player_api_id](../mappings/match-home-player-7-to-player.md) (accepted)
- [match.home_player_8 → player.player_api_id](../mappings/match-home-player-8-to-player.md) (accepted)
- [match.home_player_9 → player.player_api_id](../mappings/match-home-player-9-to-player.md) (accepted)
- [player_attributes.player_api_id → player.player_api_id](../mappings/player-attributes-player-api-id-to-player.md) (accepted)
- [player_attributes.player_fifa_api_id → player.player_fifa_api_id](../mappings/player-attributes-player-fifa-api-id-to-player.md) (accepted)

## Open questions about its table

- Which unit does `player.height` use? ([table page](../tables/player.md))
