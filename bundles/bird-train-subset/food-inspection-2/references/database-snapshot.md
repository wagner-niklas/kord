---
type: reference
title: Database snapshot
description: Read-only SQLite file food_inspection_2.sqlite as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset/food-inspection-2/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-train-subset-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: sqlite://food-inspection-2
sourceFileSha256: f07515ff7c40c1944b35858fee8a5b6c19a6df2a46699fff853b1ce29299df65
lifecycle: accepted
---

# Database snapshot

File `food_inspection_2.sqlite`, SHA-256 `f07515ff7c40c1944b35858fee8a5b6c19a6df2a46699fff853b1ce29299df65`, 216940544 bytes. Inspected with SQLite 3.54.1 in read-only mode.

| Table | Rows |
|---|---|
| `employee` | 75 |
| `establishment` | 31642 |
| `inspection` | 143870 |
| `inspection_point` | 46 |
| `violation` | 525709 |
