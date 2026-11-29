---
type: concept
title: league
description: A football league, identified by a unique id and associated with a country.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': concepts/league
'@type': Concept
isPartOf: ./
page: concepts/league.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/league]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/league#col-name
  scopeTable: tables/league
  role: label
  description: name of the league
  label: league.name
- '@type': Mapping
  mapsColumn: tables/match#col-league-id
  scopeTable: tables/match
  role: reference
  description: league in which the match was played
  label: match.league_id
claim:
- '@id': concepts/league#definition
  '@type': Claim
  statement: A football league, identified by a unique id and associated with a country.
  about: concepts/league
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#league-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique id for leagues
  assessment: {'@type': Assessment, supportState: supported}
---

# league

A football league, identified by a unique id and associated with a country.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#league-id`](../references/database-description.md#league-id): “the unique id for leagues”

Instances: rows of [`league`](../tables/league.md), named by `name`; its other columns are on the table page.

## Columns

- [`league.name`](../tables/league.md) (label): name of the league. Reached from `match` via `league_id` ([mappings/match-league-id-to-league](../mappings/match-league-id-to-league.md), accepted).
- [`match.league_id`](../tables/match.md) (reference): league in which the match was played. Refers to `league` through [mappings/match-league-id-to-league](../mappings/match-league-id-to-league.md) (accepted).

## Relationships of its table

- [league.country_id → country.id](../mappings/league-country-id-to-country.md) (accepted)
- [match.league_id → league.id](../mappings/match-league-id-to-league.md) (accepted)
