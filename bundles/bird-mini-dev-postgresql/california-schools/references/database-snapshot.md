---
type: reference
title: Database snapshot
description: Read-only PostgreSQL database public as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/california-schools/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: postgresql://california-schools
sourceFileSha256: fc9d56800b8b42b40358594f424bd913f2917f9d59449ab712d82504e3b037b4
lifecycle: accepted
---

# Database snapshot

PostgreSQL 14.25 (Debian 14.25-1.pgdg13+1), namespace `public`, the tables of `california_schools` (those with a description file); content SHA-256 `fc9d56800b8b42b40358594f424bd913f2917f9d59449ab712d82504e3b037b4` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `frpm` | 9986 |
| `satscores` | 2269 |
| `schools` | 17686 |
