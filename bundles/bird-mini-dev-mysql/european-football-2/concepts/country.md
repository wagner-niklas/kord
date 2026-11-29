---
type: concept
title: country
description: A country participating in the European football database, identified by its unique id and name.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/european-football-2/
'@id': concepts/country
'@type': Concept
isPartOf: ./
page: concepts/country.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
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
  description: country of the league
  label: League.country_id
- '@type': Mapping
  mapsColumn: tables/match#col-country-id
  scopeTable: tables/match
  role: reference
  description: country where the match took place
  label: Match.country_id
claim:
- '@id': concepts/country#definition
  '@type': Claim
  statement: A country participating in the European football database, identified by its unique id and name.
  about: concepts/country
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#country-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique id for countries
  assessment: {'@type': Assessment, supportState: supported}
---

# country

A country participating in the European football database, identified by its unique id and name.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#country-id`](../references/database-description.md#country-id): “the unique id for countries”

Instances: rows of [`Country`](../tables/country.md), named by `name`; its other columns are on the table page.

## Columns

- [`Country.name`](../tables/country.md) (label): name of the country. Reached from `League` via `country_id` ([mappings/league-country-id-to-country](../mappings/league-country-id-to-country.md), accepted); `Match` via `country_id` ([mappings/match-country-id-to-country](../mappings/match-country-id-to-country.md), accepted).
- [`League.country_id`](../tables/league.md) (reference): country of the league. Refers to `Country` through [mappings/league-country-id-to-country](../mappings/league-country-id-to-country.md) (accepted).
- [`Match.country_id`](../tables/match.md) (reference): country where the match took place. Refers to `Country` through [mappings/match-country-id-to-country](../mappings/match-country-id-to-country.md) (accepted).

## Relationships of its table

- [League.country_id → Country.id](../mappings/league-country-id-to-country.md) (accepted)
- [Match.country_id → Country.id](../mappings/match-country-id-to-country.md) (accepted)
