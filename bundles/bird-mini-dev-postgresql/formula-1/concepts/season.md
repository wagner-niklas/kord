---
type: concept
title: season
description: A Formula One season identified by its year and a link to its Wikipedia introduction page.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/formula-1/
'@id': concepts/season
'@type': Concept
isPartOf: ./
page: concepts/season.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/seasons]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/races#col-year
  scopeTable: tables/races
  role: reference
  description: season in which the race took place
  label: races.year
claim:
- '@id': concepts/season#definition
  '@type': Claim
  statement: A Formula One season identified by its year and a link to its Wikipedia introduction page.
  about: concepts/season
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#seasons-year]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique identification number identifying the race
  assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The record''s quote and passage describe the raceId column, not the seasons.year column, and the expanded name ''race ID'' contradicts the column being year.'}
---

# season

A Formula One season identified by its year and a link to its Wikipedia introduction page.

Note: Critic: The record's quote and passage describe the raceId column, not the seasons.year column, and the expanded name 'race ID' contradicts the column being year.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#seasons-year`](../references/database-description.md#seasons-year): “the unique identification number identifying the race”

Instances: rows of [`seasons`](../tables/seasons.md); its other columns are on the table page.

## Columns

- [`races.year`](../tables/races.md) (reference): season in which the race took place. Refers to `seasons` through [mappings/races-year-to-seasons](../mappings/races-year-to-seasons.md) (accepted).

## Relationships of its table

- [races.year → seasons.year](../mappings/races-year-to-seasons.md) (accepted)
