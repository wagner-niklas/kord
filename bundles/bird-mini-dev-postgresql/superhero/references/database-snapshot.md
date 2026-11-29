---
type: reference
title: Database snapshot
description: Read-only PostgreSQL database public as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/superhero/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: postgresql://superhero
sourceFileSha256: da5bdff9ebfe28d699b1e0be02437daf3434579f6c4a71f42faeb589634b0968
lifecycle: accepted
---

# Database snapshot

PostgreSQL 14.25 (Debian 14.25-1.pgdg13+1), namespace `public`, the tables of `superhero` (those with a description file); content SHA-256 `da5bdff9ebfe28d699b1e0be02437daf3434579f6c4a71f42faeb589634b0968` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `alignment` | 4 |
| `attribute` | 6 |
| `colour` | 35 |
| `gender` | 3 |
| `hero_attribute` | 3738 |
| `hero_power` | 5825 |
| `publisher` | 25 |
| `race` | 61 |
| `superhero` | 750 |
| `superpower` | 167 |
