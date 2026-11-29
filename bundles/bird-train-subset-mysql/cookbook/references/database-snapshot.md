---
type: reference
title: Database snapshot
description: Read-only MySQL database cookbook as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/cookbook/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: mysql://cookbook
sourceFileSha256: 212659da01288ba4532b619af5f501baebc37799970a0fd2b1f1c92f508865c8
lifecycle: accepted
---

# Database snapshot

MySQL 8.4.13, namespace `cookbook`; content SHA-256 `212659da01288ba4532b619af5f501baebc37799970a0fd2b1f1c92f508865c8` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `Ingredient` | 3346 |
| `Nutrition` | 878 |
| `Quantity` | 5116 |
| `Recipe` | 1031 |
