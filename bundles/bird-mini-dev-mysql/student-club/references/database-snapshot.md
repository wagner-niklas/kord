---
type: reference
title: Database snapshot
description: Read-only MySQL database BIRD as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/student-club/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: mysql://student-club
sourceFileSha256: 81eb25025f4d8113ec4fae9fa7948fed16c6ef379bf7bb49e82b3617054c6bc6
lifecycle: accepted
---

# Database snapshot

MySQL 8.4.13, namespace `BIRD`, the tables of `student_club` (those with a description file); content SHA-256 `81eb25025f4d8113ec4fae9fa7948fed16c6ef379bf7bb49e82b3617054c6bc6` over the row count and a checksum of every table. Inspected by a user that may only read.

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
