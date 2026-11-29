---
type: concept
title: football match
description: A football match is a game between a home team and an away team on a date, with goals, player lineups, match events, and betting odds.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/european-football-2/
'@id': concepts/football-match
'@type': Concept
isPartOf: ./
page: concepts/football-match.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/match]
scope: scopes/snapshot-v1
lifecycle: candidate
claim:
- '@id': concepts/football-match#definition
  '@type': Claim
  statement: A football match is a game between a home team and an away team on a date, with goals, player lineups, match events, and betting odds.
  about: concepts/football-match
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
---

# football match

A football match is a game between a home team and an away team on a date, with goals, player lineups, match events, and betting odds.

Status: candidate, hypothesized, model-proposal.

Instances: rows of [`Match`](../tables/match.md); its other columns are on the table page.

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
- [Match.away_team_api_id → Team.team_api_id](../mappings/match-away-team-api-id-to-team.md) (accepted)
- [Match.country_id → Country.id](../mappings/match-country-id-to-country.md) (accepted)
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
- [Match.home_team_api_id → Team.team_api_id](../mappings/match-home-team-api-id-to-team.md) (accepted)
- [Match.league_id → League.id](../mappings/match-league-id-to-league.md) (accepted)

## Open questions about its table

- What do the betting odds columns of `Match` represent (e.g., decimal odds, fractional odds, or something else)? ([table page](../tables/match.md))
- What do the `home_player_X*` and `away_player_X*` columns of `Match` represent (e.g., x-coordinates on a pitch) and what is their scale or unit? ([table page](../tables/match.md))
- What do the `home_player_Y*` and `away_player_Y*` columns of `Match` represent (e.g., y-coordinates on a pitch) and what is their scale or unit? ([table page](../tables/match.md))
