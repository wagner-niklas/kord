---
type: reference
title: Database snapshot
description: Read-only PostgreSQL database movielens as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/movielens/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: postgresql://movielens
sourceFileSha256: 164bf4c85b7a360b6f68a523e80b3306946c0fa80719675e6db8a73013401362
lifecycle: accepted
---

# Database snapshot

PostgreSQL 14.25 (Debian 14.25-1.pgdg13+1), namespace `movielens`; content SHA-256 `164bf4c85b7a360b6f68a523e80b3306946c0fa80719675e6db8a73013401362` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `actors` | 98690 |
| `directors` | 2201 |
| `movies` | 3832 |
| `movies2actors` | 138349 |
| `movies2directors` | 4141 |
| `u2base` | 996159 |
| `users` | 6039 |
