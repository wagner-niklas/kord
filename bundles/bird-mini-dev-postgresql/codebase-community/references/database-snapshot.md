---
type: reference
title: Database snapshot
description: Read-only PostgreSQL database public as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/codebase-community/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: postgresql://codebase-community
sourceFileSha256: d16b447507efd3c42a65c17bcaaa37a123215d9e21438cf764c06ea37c3e8528
lifecycle: accepted
---

# Database snapshot

PostgreSQL 14.25 (Debian 14.25-1.pgdg13+1), namespace `public`, the tables of `codebase_community` (those with a description file); content SHA-256 `d16b447507efd3c42a65c17bcaaa37a123215d9e21438cf764c06ea37c3e8528` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `badges` | 79851 |
| `comments` | 174285 |
| `posthistory` | 303155 |
| `postlinks` | 11102 |
| `posts` | 91966 |
| `tags` | 1032 |
| `users` | 40325 |
| `votes` | 38930 |
