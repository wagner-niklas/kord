---
type: reference
title: Database snapshot
description: Read-only MySQL database car_retails as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/car-retails/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: mysql://car-retails
sourceFileSha256: 41a59dd9d4e1a0af6f44727a9466af72fda242acb618f82b5a239a6b8402ee84
lifecycle: accepted
---

# Database snapshot

MySQL 8.4.13, namespace `car_retails`; content SHA-256 `41a59dd9d4e1a0af6f44727a9466af72fda242acb618f82b5a239a6b8402ee84` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `customers` | 122 |
| `employees` | 23 |
| `offices` | 7 |
| `orderdetails` | 2996 |
| `orders` | 326 |
| `payments` | 273 |
| `productlines` | 7 |
| `products` | 110 |
