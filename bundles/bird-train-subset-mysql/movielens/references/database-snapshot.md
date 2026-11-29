---
type: reference
title: Database snapshot
description: Read-only MySQL database movielens as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/movielens/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: mysql://movielens
sourceFileSha256: 908dd4a75030a3c83e17e466653a247637dece636dc6e1df745e45b1f505ee09
lifecycle: accepted
---

# Database snapshot

MySQL 8.4.13, namespace `movielens`; content SHA-256 `908dd4a75030a3c83e17e466653a247637dece636dc6e1df745e45b1f505ee09` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `actors` | 98690 |
| `directors` | 2201 |
| `movies` | 3832 |
| `movies2actors` | 138349 |
| `movies2directors` | 4141 |
| `u2base` | 996159 |
| `users` | 6039 |
