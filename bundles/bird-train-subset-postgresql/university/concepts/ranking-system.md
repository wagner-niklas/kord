---
type: concept
title: ranking system
description: A ranking system is identified by a unique id and has a system name; it is used to define ranking criteria.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/university/
'@id': concepts/ranking-system
'@type': Concept
isPartOf: ./
page: concepts/ranking-system.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/ranking-system]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/ranking-system#col-system-name
  scopeTable: tables/ranking-system
  role: label
  description: name of the ranking system
  label: ranking_system.system_name
- '@type': Mapping
  mapsColumn: tables/ranking-criteria#col-ranking-system-id
  scopeTable: tables/ranking-criteria
  role: reference
  description: ranking system that the criterion belongs to
  label: ranking_criteria.ranking_system_id
claim:
- '@id': concepts/ranking-system#definition
  '@type': Claim
  statement: A ranking system is identified by a unique id and has a system name; it is used to define ranking criteria.
  about: concepts/ranking-system
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#ranking-system-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique id number identifying ranking system
  assessment: {'@type': Assessment, supportState: supported}
---

# ranking system

A ranking system is identified by a unique id and has a system name; it is used to define ranking criteria.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#ranking-system-id`](../references/database-description.md#ranking-system-id): “unique id number identifying ranking system”

Instances: rows of [`ranking_system`](../tables/ranking-system.md), named by `system_name`; its other columns are on the table page.

## Columns

- [`ranking_system.system_name`](../tables/ranking-system.md) (label): name of the ranking system. Reached from `ranking_criteria` via `ranking_system_id` ([mappings/ranking-criteria-ranking-system-id-to-ranking-system](../mappings/ranking-criteria-ranking-system-id-to-ranking-system.md), accepted).
- [`ranking_criteria.ranking_system_id`](../tables/ranking-criteria.md) (reference): ranking system that the criterion belongs to. Refers to `ranking_system` through [mappings/ranking-criteria-ranking-system-id-to-ranking-system](../mappings/ranking-criteria-ranking-system-id-to-ranking-system.md) (accepted).

## Relationships of its table

- [ranking_criteria.ranking_system_id → ranking_system.id](../mappings/ranking-criteria-ranking-system-id-to-ranking-system.md) (accepted)
