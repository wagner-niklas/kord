---
type: reference
title: Database snapshot
description: Read-only PostgreSQL database public as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/student-club/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: postgresql://student-club
sourceFileSha256: ce118f4f7b9b0ad4833cb50c5f9091d1cb84e8d8dd4e7490ddea18691bc4a9f0
lifecycle: accepted
---

# Database snapshot

PostgreSQL 14.25 (Debian 14.25-1.pgdg13+1), namespace `public`, the tables of `student_club` (those with a description file); content SHA-256 `ce118f4f7b9b0ad4833cb50c5f9091d1cb84e8d8dd4e7490ddea18691bc4a9f0` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `attendance` | 326 |
| `budget` | 52 |
| `event` | 42 |
| `expense` | 32 |
| `income` | 36 |
| `major` | 113 |
| `member` | 33 |
| `zip_code` | 41877 |
