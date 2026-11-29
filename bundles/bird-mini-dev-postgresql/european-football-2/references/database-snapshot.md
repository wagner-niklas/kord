---
type: reference
title: Database snapshot
description: Read-only PostgreSQL database public as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/european-football-2/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: postgresql://european-football-2
sourceFileSha256: c9c17c04513bcc309687fdf6c0365dce25089ac98481ce6fdee306193fc3edc4
lifecycle: accepted
---

# Database snapshot

PostgreSQL 14.25 (Debian 14.25-1.pgdg13+1), namespace `public`, the tables of `european_football_2` (those with a description file); content SHA-256 `c9c17c04513bcc309687fdf6c0365dce25089ac98481ce6fdee306193fc3edc4` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `country` | 11 |
| `league` | 11 |
| `match` | 25979 |
| `player` | 11060 |
| `player_attributes` | 183978 |
| `team` | 299 |
| `team_attributes` | 1458 |
