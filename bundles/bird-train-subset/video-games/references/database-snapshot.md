---
type: reference
title: Database snapshot
description: Read-only SQLite file video_games.sqlite as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset/video-games/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-train-subset-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: sqlite://video-games
sourceFileSha256: d45a2b2e9014c1bac97ab0a94ca71a3d17632f046e48e3766134d01f5e155641
lifecycle: accepted
---

# Database snapshot

File `video_games.sqlite`, SHA-256 `d45a2b2e9014c1bac97ab0a94ca71a3d17632f046e48e3766134d01f5e155641`, 2547712 bytes. Inspected with SQLite 3.54.1 in read-only mode.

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
