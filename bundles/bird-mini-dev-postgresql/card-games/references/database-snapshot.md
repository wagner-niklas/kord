---
type: reference
title: Database snapshot
description: Read-only PostgreSQL database public as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/card-games/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: postgresql://card-games
sourceFileSha256: 42bde1b34df6f80cd3c88ca424f014636637fe1837b54adfbe9a7c3018392955
lifecycle: accepted
---

# Database snapshot

PostgreSQL 14.25 (Debian 14.25-1.pgdg13+1), namespace `public`, the tables of `card_games` (those with a description file); content SHA-256 `42bde1b34df6f80cd3c88ca424f014636637fe1837b54adfbe9a7c3018392955` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `cards` | 56822 |
| `foreign_data` | 229186 |
| `legalities` | 427907 |
| `rulings` | 87769 |
| `set_translations` | 1210 |
| `sets` | 551 |
