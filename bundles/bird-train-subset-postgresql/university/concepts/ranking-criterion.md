---
type: concept
title: ranking criterion
description: A ranking criterion is identified by a unique id, belongs to a ranking system, and has a criteria name; it is used to evaluate universities in a given year.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/university/
'@id': concepts/ranking-criterion
'@type': Concept
isPartOf: ./
page: concepts/ranking-criterion.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/ranking-criteria]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/ranking-criteria#col-criteria-name
  scopeTable: tables/ranking-criteria
  role: label
  description: name of the ranking criterion
  label: ranking_criteria.criteria_name
- '@type': Mapping
  mapsColumn: tables/university-ranking-year#col-ranking-criteria-id
  scopeTable: tables/university-ranking-year
  role: reference
  description: ranking criterion for which the university received a score in a given year
  label: university_ranking_year.ranking_criteria_id
claim:
- '@id': concepts/ranking-criterion#definition
  '@type': Claim
  statement: A ranking criterion is identified by a unique id, belongs to a ranking system, and has a criteria name; it is used to evaluate universities in a given year.
  about: concepts/ranking-criterion
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#ranking-criteria-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique id number identifying ranking criteria
  assessment: {'@type': Assessment, supportState: supported}
---

# ranking criterion

A ranking criterion is identified by a unique id, belongs to a ranking system, and has a criteria name; it is used to evaluate universities in a given year.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#ranking-criteria-id`](../references/database-description.md#ranking-criteria-id): “unique id number identifying ranking criteria”

Instances: rows of [`ranking_criteria`](../tables/ranking-criteria.md), named by `criteria_name`; its other columns are on the table page.

## Columns

- [`ranking_criteria.criteria_name`](../tables/ranking-criteria.md) (label): name of the ranking criterion. Reached from `university_ranking_year` via `ranking_criteria_id` ([mappings/university-ranking-year-ranking-criteria-id-to-ranking-criteria](../mappings/university-ranking-year-ranking-criteria-id-to-ranking-criteria.md), accepted).
- [`university_ranking_year.ranking_criteria_id`](../tables/university-ranking-year.md) (reference): ranking criterion for which the university received a score in a given year. Refers to `ranking_criteria` through [mappings/university-ranking-year-ranking-criteria-id-to-ranking-criteria](../mappings/university-ranking-year-ranking-criteria-id-to-ranking-criteria.md) (accepted).

## Relationships of its table

- [ranking_criteria.ranking_system_id → ranking_system.id](../mappings/ranking-criteria-ranking-system-id-to-ranking-system.md) (accepted)
- [university_ranking_year.ranking_criteria_id → ranking_criteria.id](../mappings/university-ranking-year-ranking-criteria-id-to-ranking-criteria.md) (accepted)
