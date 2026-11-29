---
type: reference
title: Database snapshot
description: Read-only SQLite file regional_sales.sqlite as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset/regional-sales/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-train-subset-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: sqlite://regional-sales
sourceFileSha256: 9820888505c30dfd913738265ddb9150bf1c33a93e1b236313964ada98423a0c
lifecycle: accepted
---

# Database snapshot

File `regional_sales.sqlite`, SHA-256 `9820888505c30dfd913738265ddb9150bf1c33a93e1b236313964ada98423a0c`, 2277376 bytes. Inspected with SQLite 3.54.1 in read-only mode.

| Table | Rows |
|---|---|
| `Customers` | 50 |
| `Products` | 47 |
| `Regions` | 48 |
| `Sales Orders` | 7991 |
| `Sales Team` | 28 |
| `Store Locations` | 367 |
