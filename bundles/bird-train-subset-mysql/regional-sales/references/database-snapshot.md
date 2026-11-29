---
type: reference
title: Database snapshot
description: Read-only MySQL database regional_sales as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/regional-sales/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: mysql://regional-sales
sourceFileSha256: c76e6a4342d27bf2d9b98d65e5b7ad985590c22b4df6817ac6a834a58b2e1713
lifecycle: accepted
---

# Database snapshot

MySQL 8.4.13, namespace `regional_sales`; content SHA-256 `c76e6a4342d27bf2d9b98d65e5b7ad985590c22b4df6817ac6a834a58b2e1713` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `Customers` | 50 |
| `Products` | 47 |
| `Regions` | 48 |
| `Sales Orders` | 7991 |
| `Sales Team` | 28 |
| `Store Locations` | 367 |
