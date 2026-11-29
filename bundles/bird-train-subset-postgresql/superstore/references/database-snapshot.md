---
type: reference
title: Database snapshot
description: Read-only PostgreSQL database superstore as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/superstore/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: postgresql://superstore
sourceFileSha256: 654f9054fb0ae9ef393de2d6543baae6fe3e02026920546d0c711eecc3522042
lifecycle: accepted
---

# Database snapshot

PostgreSQL 14.25 (Debian 14.25-1.pgdg13+1), namespace `superstore`; content SHA-256 `654f9054fb0ae9ef393de2d6543baae6fe3e02026920546d0c711eecc3522042` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `central_superstore` | 4646 |
| `east_superstore` | 5696 |
| `people` | 2501 |
| `product` | 5298 |
| `south_superstore` | 3240 |
| `west_superstore` | 6406 |
