---
type: concept
title: state
description: A state is identified by a two-letter state code and has a full name and a region.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/regional-sales/
'@id': concepts/state
'@type': Concept
isPartOf: ./
page: concepts/state.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/regions]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/regions#col-state
  scopeTable: tables/regions
  role: label
  description: full name of the state
  label: regions.state
- '@type': Mapping
  mapsColumn: tables/store-locations#col-statecode
  scopeTable: tables/store-locations
  role: reference
  description: state where the store is located
  label: store locations.statecode
- '@type': Mapping
  mapsColumn: tables/store-locations#col-state
  scopeTable: tables/store-locations
  role: label
  description: full name of the state where the store is located
  label: store locations.state
claim:
- '@id': concepts/state#definition
  '@type': Claim
  statement: A state is identified by a two-letter state code and has a full name and a region.
  about: concepts/state
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#regions-statecode]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: the unique code identifying the state
  assessment: {'@type': Assessment, supportState: supported}
---

# state

A state is identified by a two-letter state code and has a full name and a region.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#regions-statecode`](../references/database-description.md#regions-statecode): “the unique code identifying the state”

Instances: rows of [`regions`](../tables/regions.md), named by `state`; its other columns are on the table page.

## Columns

- [`regions.state`](../tables/regions.md) (label): full name of the state. Reached from `store locations` via `statecode` ([mappings/store-locations-statecode-to-regions](../mappings/store-locations-statecode-to-regions.md), accepted).
- [`store locations.statecode`](../tables/store-locations.md) (reference): state where the store is located. Refers to `regions` through [mappings/store-locations-statecode-to-regions](../mappings/store-locations-statecode-to-regions.md) (accepted).
- [`store locations.state`](../tables/store-locations.md) (label): full name of the state where the store is located. Reached from `sales orders` via `_storeid` ([mappings/sales-orders-storeid-to-store-locations](../mappings/sales-orders-storeid-to-store-locations.md), accepted).

The label, measurement and time columns of different tables are not interchangeable: each gives the value of its own table, reached through its own relationship path. The shared concept is no join condition.

## Relationships of its table

- [store locations.statecode → regions.statecode](../mappings/store-locations-statecode-to-regions.md) (accepted)
