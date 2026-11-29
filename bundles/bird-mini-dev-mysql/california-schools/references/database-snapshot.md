---
type: reference
title: Database snapshot
description: Read-only MySQL database BIRD as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/california-schools/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: mysql://california-schools
sourceFileSha256: 191ad50ef0c7892d614a1f960b7c46410b6721c4657de4b4e4c86d42bd63a1c1
lifecycle: accepted
---

# Database snapshot

MySQL 8.4.13, namespace `BIRD`, the tables of `california_schools` (those with a description file); content SHA-256 `191ad50ef0c7892d614a1f960b7c46410b6721c4657de4b4e4c86d42bd63a1c1` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `frpm` | 9986 |
| `satscores` | 2269 |
| `schools` | 17686 |
