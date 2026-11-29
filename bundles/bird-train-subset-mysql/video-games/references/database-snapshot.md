---
type: reference
title: Database snapshot
description: Read-only MySQL database video_games as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/video-games/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: mysql://video-games
sourceFileSha256: 8a315d0e7024e036e4428917a8c45227fa692a628c05e9cd219da146055b9c43
lifecycle: accepted
---

# Database snapshot

MySQL 8.4.13, namespace `video_games`; content SHA-256 `8a315d0e7024e036e4428917a8c45227fa692a628c05e9cd219da146055b9c43` over the row count and a checksum of every table. Inspected by a user that may only read.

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
