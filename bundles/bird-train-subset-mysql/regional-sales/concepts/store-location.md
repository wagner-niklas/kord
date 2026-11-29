---
type: concept
title: store location
description: A store location is identified by a unique store ID and has geographic, demographic, and administrative attributes.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/regional-sales/
'@id': concepts/store-location
'@type': Concept
isPartOf: ./
page: concepts/store-location.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/store-locations]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/sales-orders#col-storeid
  scopeTable: tables/sales-orders
  role: reference
  description: store associated with the order
  label: Sales Orders._StoreID
claim:
- '@id': concepts/store-location#definition
  '@type': Claim
  statement: A store location is identified by a unique store ID and has geographic, demographic, and administrative attributes.
  about: concepts/store-location
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#store-locations-storeid]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique store id
  assessment: {'@type': Assessment, supportState: supported}
---

# store location

A store location is identified by a unique store ID and has geographic, demographic, and administrative attributes.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#store-locations-storeid`](../references/database-description.md#store-locations-storeid): “unique store id”

Instances: rows of [`Store Locations`](../tables/store-locations.md); its other columns are on the table page.

## Columns

- [`Sales Orders._StoreID`](../tables/sales-orders.md) (reference): store associated with the order. Refers to `Store Locations` through [mappings/sales-orders-storeid-to-store-locations](../mappings/sales-orders-storeid-to-store-locations.md) (accepted).

## Relationships of its table

- [Sales Orders._StoreID → Store Locations.StoreID](../mappings/sales-orders-storeid-to-store-locations.md) (accepted)
- [Store Locations.StateCode → Regions.StateCode](../mappings/store-locations-statecode-to-regions.md) (accepted)

## Code lists of its columns

- [`Store Locations.Type`](../values/store-locations-col-type.md)

## Open questions about its table

- What does `Store Locations.AreaCode` represent? ([table page](../tables/store-locations.md))
- Which units do `Store Locations.Latitude` and `Store Locations.Longitude` use? ([table page](../tables/store-locations.md))
