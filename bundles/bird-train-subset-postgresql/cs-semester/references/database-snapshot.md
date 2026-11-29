---
type: reference
title: Database snapshot
description: Read-only PostgreSQL database cs_semester as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/cs-semester/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: postgresql://cs-semester
sourceFileSha256: 637df853d93b2212f908b1c2c3110667bc7726c3f9889586e29e3163cea5cdfe
lifecycle: accepted
---

# Database snapshot

PostgreSQL 14.25 (Debian 14.25-1.pgdg13+1), namespace `cs_semester`; content SHA-256 `637df853d93b2212f908b1c2c3110667bc7726c3f9889586e29e3163cea5cdfe` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `course` | 13 |
| `prof` | 10 |
| `ra` | 35 |
| `registration` | 101 |
| `student` | 38 |
