---
type: concept
title: country
description: A country is identified by a unique id and has a name; universities are located in a country.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/university/
'@id': concepts/country
'@type': Concept
isPartOf: ./
page: concepts/country.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/country]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/country#col-country-name
  scopeTable: tables/country
  role: label
  description: name of the country
  label: country.country_name
- '@type': Mapping
  mapsColumn: tables/university#col-country-id
  scopeTable: tables/university
  role: reference
  description: country where the university is located
  label: university.country_id
claim:
- '@id': concepts/country#definition
  '@type': Claim
  statement: A country is identified by a unique id and has a name; universities are located in a country.
  about: concepts/country
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#country-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique id number identifying country
  assessment: {'@type': Assessment, supportState: supported}
---

# country

A country is identified by a unique id and has a name; universities are located in a country.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#country-id`](../references/database-description.md#country-id): “unique id number identifying country”

Instances: rows of [`country`](../tables/country.md), named by `country_name`; its other columns are on the table page.

## Columns

- [`country.country_name`](../tables/country.md) (label): name of the country. Reached from `university` via `country_id` ([mappings/university-country-id-to-country](../mappings/university-country-id-to-country.md), accepted).
- [`university.country_id`](../tables/university.md) (reference): country where the university is located. Refers to `country` through [mappings/university-country-id-to-country](../mappings/university-country-id-to-country.md) (accepted).

## Relationships of its table

- [university.country_id → country.id](../mappings/university-country-id-to-country.md) (accepted)
