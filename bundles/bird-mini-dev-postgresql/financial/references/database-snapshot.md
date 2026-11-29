---
type: reference
title: Database snapshot
description: Read-only PostgreSQL database public as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/financial/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: postgresql://financial
sourceFileSha256: c09b4f3bfafc55043670a149261b0871b032fd3c21012db060ee86ece8b30b5c
lifecycle: accepted
---

# Database snapshot

PostgreSQL 14.25 (Debian 14.25-1.pgdg13+1), namespace `public`, the tables of `financial` (those with a description file); content SHA-256 `c09b4f3bfafc55043670a149261b0871b032fd3c21012db060ee86ece8b30b5c` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `account` | 4500 |
| `card` | 892 |
| `client` | 5369 |
| `disp` | 5369 |
| `district` | 77 |
| `loan` | 682 |
| `order` | 6471 |
| `trans` | 1056320 |
