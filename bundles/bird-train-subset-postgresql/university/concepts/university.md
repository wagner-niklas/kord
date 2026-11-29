---
type: concept
title: university
description: A university is identified by a unique id, has a name, and is located in a country; it has annual statistics and ranking scores.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/university/
'@id': concepts/university
'@type': Concept
isPartOf: ./
page: concepts/university.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/university]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/university#col-university-name
  scopeTable: tables/university
  role: label
  description: name of the university
  label: university.university_name
- '@type': Mapping
  mapsColumn: tables/university-ranking-year#col-university-id
  scopeTable: tables/university-ranking-year
  role: reference
  description: university that received a ranking score in a given year
  label: university_ranking_year.university_id
- '@type': Mapping
  mapsColumn: tables/university-year#col-university-id
  scopeTable: tables/university-year
  role: reference
  description: university to which the annual statistics apply
  label: university_year.university_id
claim:
- '@id': concepts/university#definition
  '@type': Claim
  statement: A university is identified by a unique id, has a name, and is located in a country; it has annual statistics and ranking scores.
  about: concepts/university
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#university-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique id number identifying university
  assessment: {'@type': Assessment, supportState: supported}
---

# university

A university is identified by a unique id, has a name, and is located in a country; it has annual statistics and ranking scores.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#university-id`](../references/database-description.md#university-id): “unique id number identifying university”

Instances: rows of [`university`](../tables/university.md), named by `university_name`; its other columns are on the table page.

## Columns

- [`university.university_name`](../tables/university.md) (label): name of the university. Reached from `university_ranking_year` via `university_id` ([mappings/university-ranking-year-university-id-to-university](../mappings/university-ranking-year-university-id-to-university.md), accepted); `university_year` via `university_id` ([mappings/university-year-university-id-to-university](../mappings/university-year-university-id-to-university.md), accepted).
- [`university_ranking_year.university_id`](../tables/university-ranking-year.md) (reference): university that received a ranking score in a given year. Refers to `university` through [mappings/university-ranking-year-university-id-to-university](../mappings/university-ranking-year-university-id-to-university.md) (accepted).
- [`university_year.university_id`](../tables/university-year.md) (reference): university to which the annual statistics apply. Refers to `university` through [mappings/university-year-university-id-to-university](../mappings/university-year-university-id-to-university.md) (accepted).

## Relationships of its table

- [university.country_id → country.id](../mappings/university-country-id-to-country.md) (accepted)
- [university_ranking_year.university_id → university.id](../mappings/university-ranking-year-university-id-to-university.md) (accepted)
- [university_year.university_id → university.id](../mappings/university-year-university-id-to-university.md) (accepted)
