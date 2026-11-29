---
type: reference
title: Database snapshot
description: Read-only PostgreSQL database regional_sales as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/regional-sales/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: postgresql://regional-sales
sourceFileSha256: a4ee62f7902c23fe91a5aff8aa52d0ce4e4211806922ad0304b9d32c795e1609
lifecycle: accepted
---

# Database snapshot

PostgreSQL 14.25 (Debian 14.25-1.pgdg13+1), namespace `regional_sales`; content SHA-256 `a4ee62f7902c23fe91a5aff8aa52d0ce4e4211806922ad0304b9d32c795e1609` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `customers` | 50 |
| `products` | 47 |
| `regions` | 48 |
| `sales orders` | 7991 |
| `sales team` | 28 |
| `store locations` | 367 |
