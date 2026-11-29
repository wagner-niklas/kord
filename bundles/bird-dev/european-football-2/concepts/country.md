---
type: concept
title: country
description: A country that hosts football leagues and matches.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-dev/european-football-2/
'@id': concepts/country
'@type': Concept
isPartOf: ./
page: concepts/country.md
generated: {'@id': activities/build-bird-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/country]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/country#col-name
  scopeTable: tables/country
  role: label
  description: name of the country
  label: Country.name
- '@type': Mapping
  mapsColumn: tables/league#col-country-id
  scopeTable: tables/league
  role: reference
  description: country in which the league is held
  label: League.country_id
- '@type': Mapping
  mapsColumn: tables/match#col-country-id
  scopeTable: tables/match
  role: reference
  description: country in which the match took place
  label: Match.country_id
claim:
- '@id': concepts/country#definition
  '@type': Claim
  statement: A country that hosts football leagues and matches.
  about: concepts/country
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#country-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique id for countries
  assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The concept definition states that a country ''hosts football leagues and matches'', but the cited passage only describes the ''id'' column as ''the unique id for countries''. The declared schema shows that Country has a ''name'' column and that League and Match reference Country, but the passage does not support the hosting relationship or the definition; the definition goes beyond the evidence.'}
---

# country

A country that hosts football leagues and matches.

Note: Critic: The concept definition states that a country 'hosts football leagues and matches', but the cited passage only describes the 'id' column as 'the unique id for countries'. The declared schema shows that Country has a 'name' column and that League and Match reference Country, but the passage does not support the hosting relationship or the definition; the definition goes beyond the evidence.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#country-id`](../references/database-description.md#country-id): “the unique id for countries”

Instances: rows of [`Country`](../tables/country.md), named by `name`; its other columns are on the table page.

## Columns

- [`Country.name`](../tables/country.md) (label): name of the country. Reached from `League` via `country_id` ([mappings/league-country-id-to-country](../mappings/league-country-id-to-country.md), accepted); `Match` via `country_id` ([mappings/match-country-id-to-country](../mappings/match-country-id-to-country.md), accepted).
- [`League.country_id`](../tables/league.md) (reference): country in which the league is held. Refers to `Country` through [mappings/league-country-id-to-country](../mappings/league-country-id-to-country.md) (accepted).
- [`Match.country_id`](../tables/match.md) (reference): country in which the match took place. Refers to `Country` through [mappings/match-country-id-to-country](../mappings/match-country-id-to-country.md) (accepted).

## Relationships of its table

- [League.country_id → Country.id](../mappings/league-country-id-to-country.md) (accepted)
- [Match.country_id → Country.id](../mappings/match-country-id-to-country.md) (accepted)
