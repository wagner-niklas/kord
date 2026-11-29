---
type: concept
title: football match
description: A football match is a game between a home team and an away team on a date, with goals, player lineups, match events, and betting odds.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': concepts/football-match
'@type': Concept
isPartOf: ./
page: concepts/football-match.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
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

Instances: rows of [`match`](../tables/match.md); its other columns are on the table page.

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
- [match.away_team_api_id → team.team_api_id](../mappings/match-away-team-api-id-to-team.md) (accepted)
- [match.country_id → country.id](../mappings/match-country-id-to-country.md) (accepted)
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
- [match.home_team_api_id → team.team_api_id](../mappings/match-home-team-api-id-to-team.md) (accepted)
- [match.league_id → league.id](../mappings/match-league-id-to-league.md) (accepted)

## Open questions about its table

- What do the values in the home_player_X* and away_player_X* columns represent? ([table page](../tables/match.md))
- What do the values in the home_player_Y* and away_player_Y* columns represent? ([table page](../tables/match.md))
- Which unit or scale do the betting odds columns use? ([table page](../tables/match.md))
- What do the values in `match.season` represent? ([table page](../tables/match.md))
