---
type: concept
title: player
description: A football player, identified by API identifiers, with name, birthday, height, and weight.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/european-football-2/
'@id': concepts/player
'@type': Concept
isPartOf: ./
page: concepts/player.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/player]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/player#col-player-name
  scopeTable: tables/player
  role: label
  description: name of the player
  label: Player.player_name
- '@type': Mapping
  mapsColumn: tables/match#col-home-player-1
  scopeTable: tables/match
  role: reference
  description: first home starting player
  label: Match.home_player_1
- '@type': Mapping
  mapsColumn: tables/match#col-home-player-2
  scopeTable: tables/match
  role: reference
  description: second home starting player
  label: Match.home_player_2
- '@type': Mapping
  mapsColumn: tables/match#col-home-player-3
  scopeTable: tables/match
  role: reference
  description: third home starting player
  label: Match.home_player_3
- '@type': Mapping
  mapsColumn: tables/match#col-home-player-4
  scopeTable: tables/match
  role: reference
  description: fourth home starting player
  label: Match.home_player_4
- '@type': Mapping
  mapsColumn: tables/match#col-home-player-5
  scopeTable: tables/match
  role: reference
  description: fifth home starting player
  label: Match.home_player_5
- '@type': Mapping
  mapsColumn: tables/match#col-home-player-6
  scopeTable: tables/match
  role: reference
  description: sixth home starting player
  label: Match.home_player_6
- '@type': Mapping
  mapsColumn: tables/match#col-home-player-7
  scopeTable: tables/match
  role: reference
  description: seventh home starting player
  label: Match.home_player_7
- '@type': Mapping
  mapsColumn: tables/match#col-home-player-8
  scopeTable: tables/match
  role: reference
  description: eighth home starting player
  label: Match.home_player_8
- '@type': Mapping
  mapsColumn: tables/match#col-home-player-9
  scopeTable: tables/match
  role: reference
  description: ninth home starting player
  label: Match.home_player_9
- '@type': Mapping
  mapsColumn: tables/match#col-home-player-10
  scopeTable: tables/match
  role: reference
  description: tenth home starting player
  label: Match.home_player_10
- '@type': Mapping
  mapsColumn: tables/match#col-home-player-11
  scopeTable: tables/match
  role: reference
  description: eleventh home starting player
  label: Match.home_player_11
- '@type': Mapping
  mapsColumn: tables/match#col-away-player-1
  scopeTable: tables/match
  role: reference
  description: first away starting player
  label: Match.away_player_1
- '@type': Mapping
  mapsColumn: tables/match#col-away-player-2
  scopeTable: tables/match
  role: reference
  description: second away starting player
  label: Match.away_player_2
- '@type': Mapping
  mapsColumn: tables/match#col-away-player-3
  scopeTable: tables/match
  role: reference
  description: third away starting player
  label: Match.away_player_3
- '@type': Mapping
  mapsColumn: tables/match#col-away-player-4
  scopeTable: tables/match
  role: reference
  description: fourth away starting player
  label: Match.away_player_4
- '@type': Mapping
  mapsColumn: tables/match#col-away-player-5
  scopeTable: tables/match
  role: reference
  description: fifth away starting player
  label: Match.away_player_5
- '@type': Mapping
  mapsColumn: tables/match#col-away-player-6
  scopeTable: tables/match
  role: reference
  description: sixth away starting player
  label: Match.away_player_6
- '@type': Mapping
  mapsColumn: tables/match#col-away-player-7
  scopeTable: tables/match
  role: reference
  description: seventh away starting player
  label: Match.away_player_7
- '@type': Mapping
  mapsColumn: tables/match#col-away-player-8
  scopeTable: tables/match
  role: reference
  description: eighth away starting player
  label: Match.away_player_8
- '@type': Mapping
  mapsColumn: tables/match#col-away-player-9
  scopeTable: tables/match
  role: reference
  description: ninth away starting player
  label: Match.away_player_9
- '@type': Mapping
  mapsColumn: tables/match#col-away-player-10
  scopeTable: tables/match
  role: reference
  description: tenth away starting player
  label: Match.away_player_10
- '@type': Mapping
  mapsColumn: tables/match#col-away-player-11
  scopeTable: tables/match
  role: reference
  description: eleventh away starting player
  label: Match.away_player_11
- '@type': Mapping
  mapsColumn: tables/player-attributes#col-player-api-id
  scopeTable: tables/player-attributes
  role: reference
  description: player whose attributes are recorded (API identifier)
  label: Player_Attributes.player_api_id
- '@type': Mapping
  mapsColumn: tables/player-attributes#col-player-fifa-api-id
  scopeTable: tables/player-attributes
  role: reference
  description: player whose attributes are recorded (FIFA API identifier)
  label: Player_Attributes.player_fifa_api_id
claim:
- '@id': concepts/player#definition
  '@type': Claim
  statement: A football player, identified by API identifiers, with name, birthday, height, and weight.
  about: concepts/player
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#player-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique id for players
  assessment: {'@type': Assessment, supportState: supported}
---

# player

A football player, identified by API identifiers, with name, birthday, height, and weight.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#player-id`](../references/database-description.md#player-id): “the unique id for players”

Instances: rows of [`Player`](../tables/player.md), named by `player_name`; its other columns are on the table page.

## Columns

- [`Player.player_name`](../tables/player.md) (label): name of the player. Reached from `Match` via `away_player_1` ([mappings/match-away-player-1-to-player](../mappings/match-away-player-1-to-player.md), accepted); `Match` via `away_player_10` ([mappings/match-away-player-10-to-player](../mappings/match-away-player-10-to-player.md), accepted); `Match` via `away_player_11` ([mappings/match-away-player-11-to-player](../mappings/match-away-player-11-to-player.md), accepted); `Match` via `away_player_2` ([mappings/match-away-player-2-to-player](../mappings/match-away-player-2-to-player.md), accepted); `Match` via `away_player_3` ([mappings/match-away-player-3-to-player](../mappings/match-away-player-3-to-player.md), accepted); `Match` via `away_player_4` ([mappings/match-away-player-4-to-player](../mappings/match-away-player-4-to-player.md), accepted); `Match` via `away_player_5` ([mappings/match-away-player-5-to-player](../mappings/match-away-player-5-to-player.md), accepted); `Match` via `away_player_6` ([mappings/match-away-player-6-to-player](../mappings/match-away-player-6-to-player.md), accepted); `Match` via `away_player_7` ([mappings/match-away-player-7-to-player](../mappings/match-away-player-7-to-player.md), accepted); `Match` via `away_player_8` ([mappings/match-away-player-8-to-player](../mappings/match-away-player-8-to-player.md), accepted); `Match` via `away_player_9` ([mappings/match-away-player-9-to-player](../mappings/match-away-player-9-to-player.md), accepted); `Match` via `home_player_1` ([mappings/match-home-player-1-to-player](../mappings/match-home-player-1-to-player.md), accepted); `Match` via `home_player_10` ([mappings/match-home-player-10-to-player](../mappings/match-home-player-10-to-player.md), accepted); `Match` via `home_player_11` ([mappings/match-home-player-11-to-player](../mappings/match-home-player-11-to-player.md), accepted); `Match` via `home_player_2` ([mappings/match-home-player-2-to-player](../mappings/match-home-player-2-to-player.md), accepted); `Match` via `home_player_3` ([mappings/match-home-player-3-to-player](../mappings/match-home-player-3-to-player.md), accepted); `Match` via `home_player_4` ([mappings/match-home-player-4-to-player](../mappings/match-home-player-4-to-player.md), accepted); `Match` via `home_player_5` ([mappings/match-home-player-5-to-player](../mappings/match-home-player-5-to-player.md), accepted); `Match` via `home_player_6` ([mappings/match-home-player-6-to-player](../mappings/match-home-player-6-to-player.md), accepted); `Match` via `home_player_7` ([mappings/match-home-player-7-to-player](../mappings/match-home-player-7-to-player.md), accepted); `Match` via `home_player_8` ([mappings/match-home-player-8-to-player](../mappings/match-home-player-8-to-player.md), accepted); `Match` via `home_player_9` ([mappings/match-home-player-9-to-player](../mappings/match-home-player-9-to-player.md), accepted); `Player_Attributes` via `player_api_id` ([mappings/player-attributes-player-api-id-to-player](../mappings/player-attributes-player-api-id-to-player.md), accepted); `Player_Attributes` via `player_fifa_api_id` ([mappings/player-attributes-player-fifa-api-id-to-player](../mappings/player-attributes-player-fifa-api-id-to-player.md), accepted).
- [`Match.home_player_1`](../tables/match.md) (reference): first home starting player. Refers to `Player` through [mappings/match-home-player-1-to-player](../mappings/match-home-player-1-to-player.md) (accepted).
- [`Match.home_player_2`](../tables/match.md) (reference): second home starting player. Refers to `Player` through [mappings/match-home-player-2-to-player](../mappings/match-home-player-2-to-player.md) (accepted).
- [`Match.home_player_3`](../tables/match.md) (reference): third home starting player. Refers to `Player` through [mappings/match-home-player-3-to-player](../mappings/match-home-player-3-to-player.md) (accepted).
- [`Match.home_player_4`](../tables/match.md) (reference): fourth home starting player. Refers to `Player` through [mappings/match-home-player-4-to-player](../mappings/match-home-player-4-to-player.md) (accepted).
- [`Match.home_player_5`](../tables/match.md) (reference): fifth home starting player. Refers to `Player` through [mappings/match-home-player-5-to-player](../mappings/match-home-player-5-to-player.md) (accepted).
- [`Match.home_player_6`](../tables/match.md) (reference): sixth home starting player. Refers to `Player` through [mappings/match-home-player-6-to-player](../mappings/match-home-player-6-to-player.md) (accepted).
- [`Match.home_player_7`](../tables/match.md) (reference): seventh home starting player. Refers to `Player` through [mappings/match-home-player-7-to-player](../mappings/match-home-player-7-to-player.md) (accepted).
- [`Match.home_player_8`](../tables/match.md) (reference): eighth home starting player. Refers to `Player` through [mappings/match-home-player-8-to-player](../mappings/match-home-player-8-to-player.md) (accepted).
- [`Match.home_player_9`](../tables/match.md) (reference): ninth home starting player. Refers to `Player` through [mappings/match-home-player-9-to-player](../mappings/match-home-player-9-to-player.md) (accepted).
- [`Match.home_player_10`](../tables/match.md) (reference): tenth home starting player. Refers to `Player` through [mappings/match-home-player-10-to-player](../mappings/match-home-player-10-to-player.md) (accepted).
- [`Match.home_player_11`](../tables/match.md) (reference): eleventh home starting player. Refers to `Player` through [mappings/match-home-player-11-to-player](../mappings/match-home-player-11-to-player.md) (accepted).
- [`Match.away_player_1`](../tables/match.md) (reference): first away starting player. Refers to `Player` through [mappings/match-away-player-1-to-player](../mappings/match-away-player-1-to-player.md) (accepted).
- [`Match.away_player_2`](../tables/match.md) (reference): second away starting player. Refers to `Player` through [mappings/match-away-player-2-to-player](../mappings/match-away-player-2-to-player.md) (accepted).
- [`Match.away_player_3`](../tables/match.md) (reference): third away starting player. Refers to `Player` through [mappings/match-away-player-3-to-player](../mappings/match-away-player-3-to-player.md) (accepted).
- [`Match.away_player_4`](../tables/match.md) (reference): fourth away starting player. Refers to `Player` through [mappings/match-away-player-4-to-player](../mappings/match-away-player-4-to-player.md) (accepted).
- [`Match.away_player_5`](../tables/match.md) (reference): fifth away starting player. Refers to `Player` through [mappings/match-away-player-5-to-player](../mappings/match-away-player-5-to-player.md) (accepted).
- [`Match.away_player_6`](../tables/match.md) (reference): sixth away starting player. Refers to `Player` through [mappings/match-away-player-6-to-player](../mappings/match-away-player-6-to-player.md) (accepted).
- [`Match.away_player_7`](../tables/match.md) (reference): seventh away starting player. Refers to `Player` through [mappings/match-away-player-7-to-player](../mappings/match-away-player-7-to-player.md) (accepted).
- [`Match.away_player_8`](../tables/match.md) (reference): eighth away starting player. Refers to `Player` through [mappings/match-away-player-8-to-player](../mappings/match-away-player-8-to-player.md) (accepted).
- [`Match.away_player_9`](../tables/match.md) (reference): ninth away starting player. Refers to `Player` through [mappings/match-away-player-9-to-player](../mappings/match-away-player-9-to-player.md) (accepted).
- [`Match.away_player_10`](../tables/match.md) (reference): tenth away starting player. Refers to `Player` through [mappings/match-away-player-10-to-player](../mappings/match-away-player-10-to-player.md) (accepted).
- [`Match.away_player_11`](../tables/match.md) (reference): eleventh away starting player. Refers to `Player` through [mappings/match-away-player-11-to-player](../mappings/match-away-player-11-to-player.md) (accepted).
- [`Player_Attributes.player_api_id`](../tables/player-attributes.md) (reference): player whose attributes are recorded (API identifier). Refers to `Player` through [mappings/player-attributes-player-api-id-to-player](../mappings/player-attributes-player-api-id-to-player.md) (accepted).
- [`Player_Attributes.player_fifa_api_id`](../tables/player-attributes.md) (reference): player whose attributes are recorded (FIFA API identifier). Refers to `Player` through [mappings/player-attributes-player-fifa-api-id-to-player](../mappings/player-attributes-player-fifa-api-id-to-player.md) (accepted).

## Relationships of its table

- [Match.away_player_1 → Player.player_api_id](../mappings/match-away-player-1-to-player.md) (accepted)
- [Match.away_player_10 → Player.player_api_id](../mappings/match-away-player-10-to-player.md) (accepted)
- [Match.away_player_11 → Player.player_api_id](../mappings/match-away-player-11-to-player.md) (accepted)
- [Match.away_player_2 → Player.player_api_id](../mappings/match-away-player-2-to-player.md) (accepted)
- [Match.away_player_3 → Player.player_api_id](../mappings/match-away-player-3-to-player.md) (accepted)
- [Match.away_player_4 → Player.player_api_id](../mappings/match-away-player-4-to-player.md) (accepted)
- [Match.away_player_5 → Player.player_api_id](../mappings/match-away-player-5-to-player.md) (accepted)
- [Match.away_player_6 → Player.player_api_id](../mappings/match-away-player-6-to-player.md) (accepted)
- [Match.away_player_7 → Player.player_api_id](../mappings/match-away-player-7-to-player.md) (accepted)
- [Match.away_player_8 → Player.player_api_id](../mappings/match-away-player-8-to-player.md) (accepted)
- [Match.away_player_9 → Player.player_api_id](../mappings/match-away-player-9-to-player.md) (accepted)
- [Match.home_player_1 → Player.player_api_id](../mappings/match-home-player-1-to-player.md) (accepted)
- [Match.home_player_10 → Player.player_api_id](../mappings/match-home-player-10-to-player.md) (accepted)
- [Match.home_player_11 → Player.player_api_id](../mappings/match-home-player-11-to-player.md) (accepted)
- [Match.home_player_2 → Player.player_api_id](../mappings/match-home-player-2-to-player.md) (accepted)
- [Match.home_player_3 → Player.player_api_id](../mappings/match-home-player-3-to-player.md) (accepted)
- [Match.home_player_4 → Player.player_api_id](../mappings/match-home-player-4-to-player.md) (accepted)
- [Match.home_player_5 → Player.player_api_id](../mappings/match-home-player-5-to-player.md) (accepted)
- [Match.home_player_6 → Player.player_api_id](../mappings/match-home-player-6-to-player.md) (accepted)
- [Match.home_player_7 → Player.player_api_id](../mappings/match-home-player-7-to-player.md) (accepted)
- [Match.home_player_8 → Player.player_api_id](../mappings/match-home-player-8-to-player.md) (accepted)
- [Match.home_player_9 → Player.player_api_id](../mappings/match-home-player-9-to-player.md) (accepted)
- [Player_Attributes.player_api_id → Player.player_api_id](../mappings/player-attributes-player-api-id-to-player.md) (accepted)
- [Player_Attributes.player_fifa_api_id → Player.player_fifa_api_id](../mappings/player-attributes-player-fifa-api-id-to-player.md) (accepted)

## Open questions about its table

- Which unit does `Player.height` use? ([table page](../tables/player.md))
