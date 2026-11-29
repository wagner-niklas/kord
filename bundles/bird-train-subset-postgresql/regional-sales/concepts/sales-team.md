---
type: concept
title: sales team
description: A sales team is identified by a unique sales team ID and has a name and a region.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/regional-sales/
'@id': concepts/sales-team
'@type': Concept
isPartOf: ./
page: concepts/sales-team.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/sales-team]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/sales-team#col-sales-team
  scopeTable: tables/sales-team
  role: label
  description: name of the sales team
  label: sales team.Sales Team
- '@type': Mapping
  mapsColumn: tables/sales-orders#col-salesteamid
  scopeTable: tables/sales-orders
  role: reference
  description: sales team associated with the order
  label: sales orders._salesteamid
claim:
- '@id': concepts/sales-team#definition
  '@type': Claim
  statement: A sales team is identified by a unique sales team ID and has a name and a region.
  about: concepts/sales-team
  scope: scopes/snapshot-v1
  evidenceBasis: documented
  evidence: [references/database-description#sales-team-salesteamid]
  lifecycle: candidate
  extractionMethod: model-extraction
  quoteIntegrity: passed
  dataCrossCheck: not-possible
  quote: unique sales team id
  assessment: {'@type': Assessment, supportState: supported}
---

# sales team

A sales team is identified by a unique sales team ID and has a name and a region.

Status: candidate, documented, model-extraction, data check not-possible.

Documented in [`references/database-description#sales-team-salesteamid`](../references/database-description.md#sales-team-salesteamid): “unique sales team id”

Instances: rows of [`sales team`](../tables/sales-team.md), named by `Sales Team`; its other columns are on the table page.

## Columns

- [`sales team.Sales Team`](../tables/sales-team.md) (label): name of the sales team. Reached from `sales orders` via `_salesteamid` ([mappings/sales-orders-salesteamid-to-sales-team](../mappings/sales-orders-salesteamid-to-sales-team.md), accepted).
- [`sales orders._salesteamid`](../tables/sales-orders.md) (reference): sales team associated with the order. Refers to `sales team` through [mappings/sales-orders-salesteamid-to-sales-team](../mappings/sales-orders-salesteamid-to-sales-team.md) (accepted).

## Relationships of its table

- [sales orders._salesteamid → sales team.salesteamid](../mappings/sales-orders-salesteamid-to-sales-team.md) (accepted)
