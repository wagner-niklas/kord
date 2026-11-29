---
type: reference
title: Database snapshot
description: Read-only MySQL database BIRD as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/european-football-2/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: mysql://european-football-2
sourceFileSha256: f0e09f8165e092860d9266a15f0b1d9caa87fbca8853e7f58fe7daa2b40d263d
lifecycle: accepted
---

# Database snapshot

MySQL 8.4.13, namespace `BIRD`, the tables of `european_football_2` (those with a description file); content SHA-256 `f0e09f8165e092860d9266a15f0b1d9caa87fbca8853e7f58fe7daa2b40d263d` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `Country` | 11 |
| `League` | 11 |
| `Match` | 25979 |
| `Player` | 11060 |
| `Player_Attributes` | 183929 |
| `Team` | 296 |
| `Team_Attributes` | 1451 |
