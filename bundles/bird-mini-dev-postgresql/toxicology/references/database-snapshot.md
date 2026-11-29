---
type: reference
title: Database snapshot
description: Read-only PostgreSQL database public as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/toxicology/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: postgresql://toxicology
sourceFileSha256: 60d2f61388c80a523504752464bfac539c91389d8857b6f330ad14602226413a
lifecycle: accepted
---

# Database snapshot

PostgreSQL 14.25 (Debian 14.25-1.pgdg13+1), namespace `public`, the tables of `toxicology` (those with a description file); content SHA-256 `60d2f61388c80a523504752464bfac539c91389d8857b6f330ad14602226413a` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `atom` | 9111 |
| `bond` | 9156 |
| `connected` | 18312 |
| `molecule` | 343 |
