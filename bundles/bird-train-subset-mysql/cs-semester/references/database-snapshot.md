---
type: reference
title: Database snapshot
description: Read-only MySQL database cs_semester as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/cs-semester/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: mysql://cs-semester
sourceFileSha256: 6cbe1cc035cc3ee406a3e0dfd15283d33de4a8983cd5eb313284d2b0b0a235b9
lifecycle: accepted
---

# Database snapshot

MySQL 8.4.13, namespace `cs_semester`; content SHA-256 `6cbe1cc035cc3ee406a3e0dfd15283d33de4a8983cd5eb313284d2b0b0a235b9` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `RA` | 35 |
| `course` | 13 |
| `prof` | 10 |
| `registration` | 101 |
| `student` | 38 |
