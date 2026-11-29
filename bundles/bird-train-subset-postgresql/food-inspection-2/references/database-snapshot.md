---
type: reference
title: Database snapshot
description: Read-only PostgreSQL database food_inspection_2 as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/food-inspection-2/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: postgresql://food-inspection-2
sourceFileSha256: e4f0068f7bb1f4164cda568f99f012aa03bef93afad39e653e896b56205ab11b
lifecycle: accepted
---

# Database snapshot

PostgreSQL 14.25 (Debian 14.25-1.pgdg13+1), namespace `food_inspection_2`; content SHA-256 `e4f0068f7bb1f4164cda568f99f012aa03bef93afad39e653e896b56205ab11b` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `employee` | 75 |
| `establishment` | 31642 |
| `inspection` | 143870 |
| `inspection_point` | 46 |
| `violation` | 525709 |
