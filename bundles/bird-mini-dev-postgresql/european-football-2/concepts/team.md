---
type: concept
title: team
description: A football team, identified by its API id and FIFA API id, with its long and short names.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': concepts/team
'@type': Concept
isPartOf: ./
page: concepts/team.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/team]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/team#col-team-long-name
  scopeTable: tables/team
  role: label
  description: long name of the team
  label: team.team_long_name
- '@type': Mapping
  mapsColumn: tables/team#col-team-short-name
  scopeTable: tables/team
  role: label
  description: short name of the team
  label: team.team_short_name
- '@type': Mapping
  mapsColumn: tables/match#col-home-team-api-id
  scopeTable: tables/match
  role: reference
  description: home team of the match
  label: match.home_team_api_id
- '@type': Mapping
  mapsColumn: tables/match#col-away-team-api-id
  scopeTable: tables/match
  role: reference
  description: away team of the match
  label: match.away_team_api_id
- '@type': Mapping
  mapsColumn: tables/team-attributes#col-team-api-id
  scopeTable: tables/team-attributes
  role: reference
  description: team whose attributes are recorded (API id)
  label: team_attributes.team_api_id
- '@type': Mapping
  mapsColumn: tables/team-attributes#col-team-fifa-api-id
  scopeTable: tables/team-attributes
  role: reference
  description: team whose attributes are recorded (FIFA API id)
  label: team_attributes.team_fifa_api_id
claim:
- '@id': concepts/team#definition
  '@type': Claim
  statement: A football team, identified by its API id and FIFA API id, with its long and short names.
  about: concepts/team
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#team-team-api-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the id of the team api
  assessment: {'@type': Assessment, supportState: supported}
---

# team

A football team, identified by its API id and FIFA API id, with its long and short names.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#team-team-api-id`](../references/database-description.md#team-team-api-id): “the id of the team api”

Instances: rows of [`team`](../tables/team.md), named by `team_long_name`, `team_short_name`; its other columns are on the table page.

## Columns

- [`team.team_long_name`](../tables/team.md) (label): long name of the team. Reached from `match` via `away_team_api_id` ([mappings/match-away-team-api-id-to-team](../mappings/match-away-team-api-id-to-team.md), accepted); `match` via `home_team_api_id` ([mappings/match-home-team-api-id-to-team](../mappings/match-home-team-api-id-to-team.md), accepted); `team_attributes` via `team_api_id` ([mappings/team-attributes-team-api-id-to-team](../mappings/team-attributes-team-api-id-to-team.md), accepted); `team_attributes` via `team_fifa_api_id` ([mappings/team-attributes-team-fifa-api-id-to-team](../mappings/team-attributes-team-fifa-api-id-to-team.md), accepted).
- [`team.team_short_name`](../tables/team.md) (label): short name of the team. Reached from `match` via `away_team_api_id` ([mappings/match-away-team-api-id-to-team](../mappings/match-away-team-api-id-to-team.md), accepted); `match` via `home_team_api_id` ([mappings/match-home-team-api-id-to-team](../mappings/match-home-team-api-id-to-team.md), accepted); `team_attributes` via `team_api_id` ([mappings/team-attributes-team-api-id-to-team](../mappings/team-attributes-team-api-id-to-team.md), accepted); `team_attributes` via `team_fifa_api_id` ([mappings/team-attributes-team-fifa-api-id-to-team](../mappings/team-attributes-team-fifa-api-id-to-team.md), accepted).
- [`match.home_team_api_id`](../tables/match.md) (reference): home team of the match. Refers to `team` through [mappings/match-home-team-api-id-to-team](../mappings/match-home-team-api-id-to-team.md) (accepted).
- [`match.away_team_api_id`](../tables/match.md) (reference): away team of the match. Refers to `team` through [mappings/match-away-team-api-id-to-team](../mappings/match-away-team-api-id-to-team.md) (accepted).
- [`team_attributes.team_api_id`](../tables/team-attributes.md) (reference): team whose attributes are recorded (API id). Refers to `team` through [mappings/team-attributes-team-api-id-to-team](../mappings/team-attributes-team-api-id-to-team.md) (accepted).
- [`team_attributes.team_fifa_api_id`](../tables/team-attributes.md) (reference): team whose attributes are recorded (FIFA API id). Refers to `team` through [mappings/team-attributes-team-fifa-api-id-to-team](../mappings/team-attributes-team-fifa-api-id-to-team.md) (accepted).

## Relationships of its table

- [match.away_team_api_id → team.team_api_id](../mappings/match-away-team-api-id-to-team.md) (accepted)
- [match.home_team_api_id → team.team_api_id](../mappings/match-home-team-api-id-to-team.md) (accepted)
- [team_attributes.team_api_id → team.team_api_id](../mappings/team-attributes-team-api-id-to-team.md) (accepted)
- [team_attributes.team_fifa_api_id → team.team_fifa_api_id](../mappings/team-attributes-team-fifa-api-id-to-team.md) (accepted)
