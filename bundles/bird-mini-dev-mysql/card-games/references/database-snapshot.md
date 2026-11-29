---
type: reference
title: Database snapshot
description: Read-only MySQL database BIRD as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/card-games/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: mysql://card-games
sourceFileSha256: 08f7eb4f9d0b44b764539f07ac22029143326fa42960fb66208eb9e0bccad080
lifecycle: accepted
---

# Database snapshot

MySQL 8.4.13, namespace `BIRD`, the tables of `card_games` (those with a description file); content SHA-256 `08f7eb4f9d0b44b764539f07ac22029143326fa42960fb66208eb9e0bccad080` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `cards` | 56822 |
| `foreign_data` | 229186 |
| `legalities` | 427907 |
| `rulings` | 87769 |
| `set_translations` | 1210 |
| `sets` | 551 |
