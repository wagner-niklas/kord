---
type: reference
title: Database snapshot
description: Read-only MySQL database food_inspection_2 as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/food-inspection-2/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: mysql://food-inspection-2
sourceFileSha256: 2c8500704cad7d135b80f3bfd8a7345a3ebe3564362ef1d987500ad00b302679
lifecycle: accepted
---

# Database snapshot

MySQL 8.4.13, namespace `food_inspection_2`; content SHA-256 `2c8500704cad7d135b80f3bfd8a7345a3ebe3564362ef1d987500ad00b302679` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `employee` | 75 |
| `establishment` | 31642 |
| `inspection` | 143870 |
| `inspection_point` | 46 |
| `violation` | 525709 |
