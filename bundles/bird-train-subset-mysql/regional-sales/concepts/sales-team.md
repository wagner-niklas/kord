---
type: concept
title: sales team
description: A sales team is identified by a unique sales team ID and has a name and a region.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/regional-sales/
'@id': concepts/sales-team
'@type': Concept
isPartOf: ./
page: concepts/sales-team.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
implementedBy: [tables/sales-team]
scope: scopes/snapshot-v1
lifecycle: candidate
mapping:
- '@type': Mapping
  mapsColumn: tables/sales-team#col-sales-team
  scopeTable: tables/sales-team
  role: label
  description: name of the sales team
  label: Sales Team.Sales Team
- '@type': Mapping
  mapsColumn: tables/sales-orders#col-salesteamid
  scopeTable: tables/sales-orders
  role: reference
  description: sales team associated with the order
  label: Sales Orders._SalesTeamID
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

Instances: rows of [`Sales Team`](../tables/sales-team.md), named by `Sales Team`; its other columns are on the table page.

## Columns

- [`Sales Team.Sales Team`](../tables/sales-team.md) (label): name of the sales team. Reached from `Sales Orders` via `_SalesTeamID` ([mappings/sales-orders-salesteamid-to-sales-team](../mappings/sales-orders-salesteamid-to-sales-team.md), accepted).
- [`Sales Orders._SalesTeamID`](../tables/sales-orders.md) (reference): sales team associated with the order. Refers to `Sales Team` through [mappings/sales-orders-salesteamid-to-sales-team](../mappings/sales-orders-salesteamid-to-sales-team.md) (accepted).

## Relationships of its table

- [Sales Orders._SalesTeamID → Sales Team.SalesTeamID](../mappings/sales-orders-salesteamid-to-sales-team.md) (accepted)
