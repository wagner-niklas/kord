---
type: reference
title: Database snapshot
description: Read-only PostgreSQL database video_games as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/video-games/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: postgresql://video-games
sourceFileSha256: 6c9d09af3e017d7c502707305263d4b67ea225c94333bdf90a0879c9f9cdb642
lifecycle: accepted
---

# Database snapshot

PostgreSQL 14.25 (Debian 14.25-1.pgdg13+1), namespace `video_games`; content SHA-256 `6c9d09af3e017d7c502707305263d4b67ea225c94333bdf90a0879c9f9cdb642` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `game` | 11317 |
| `game_platform` | 16326 |
| `game_publisher` | 11732 |
| `genre` | 12 |
| `platform` | 31 |
| `publisher` | 577 |
| `region` | 4 |
| `region_sales` | 65320 |
