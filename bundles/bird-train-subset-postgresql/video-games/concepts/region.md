---
type: concept
title: region
description: A geographic region for video game sales, identified by a unique id and named by region_name.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': concepts/region
'@type': Concept
isPartOf: ./
page: concepts/region.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/region]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/region#col-region-name
  scopeTable: tables/region
  role: label
  description: name of the region
  label: region.region_name
- '@type': Mapping
  mapsColumn: tables/region-sales#col-region-id
  scopeTable: tables/region-sales
  role: reference
  description: region in which sales are recorded
  label: region_sales.region_id
claim:
- '@id': concepts/region#definition
  '@type': Claim
  statement: A geographic region for video game sales, identified by a unique id and named by region_name.
  about: concepts/region
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#region-id]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique identifier of the region
  assessment: {'@type': Assessment, supportState: supported}
---

# region

A geographic region for video game sales, identified by a unique id and named by region_name.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#region-id`](../references/database-description.md#region-id): “the unique identifier of the region”

Instances: rows of [`region`](../tables/region.md), named by `region_name`; its other columns are on the table page.

## Columns

- [`region.region_name`](../tables/region.md) (label): name of the region. Reached from `region_sales` via `region_id` ([mappings/region-sales-region-id-to-region](../mappings/region-sales-region-id-to-region.md), accepted).
- [`region_sales.region_id`](../tables/region-sales.md) (reference): region in which sales are recorded. Refers to `region` through [mappings/region-sales-region-id-to-region](../mappings/region-sales-region-id-to-region.md) (accepted).

## Relationships of its table

- [region_sales.region_id → region.id](../mappings/region-sales-region-id-to-region.md) (accepted)
