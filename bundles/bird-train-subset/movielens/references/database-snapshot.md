---
type: reference
title: Database snapshot
description: Read-only SQLite file movielens.sqlite as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset/movielens/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-train-subset-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: sqlite://movielens
sourceFileSha256: 7c0f4f556f28e787eef6ed52ad2745f05124302c9405a977643ceb5f190ee431
lifecycle: accepted
---

# Database snapshot

File `movielens.sqlite`, SHA-256 `7c0f4f556f28e787eef6ed52ad2745f05124302c9405a977643ceb5f190ee431`, 85786624 bytes. Inspected with SQLite 3.54.1 in read-only mode.

| Table | Rows |
|---|---|
| `actors` | 98690 |
| `directors` | 2201 |
| `movies` | 3832 |
| `movies2actors` | 138349 |
| `movies2directors` | 4141 |
| `u2base` | 996159 |
| `users` | 6039 |
