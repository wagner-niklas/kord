---
type: reference
title: Database snapshot
description: Read-only PostgreSQL database public as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-postgresql/thrombosis-prediction/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-mini-dev-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: postgresql://thrombosis-prediction
sourceFileSha256: 40958890cbe11f628b11417f8848194fed161728c9fbf9e4b033de9916e069e5
lifecycle: accepted
---

# Database snapshot

PostgreSQL 14.25 (Debian 14.25-1.pgdg13+1), namespace `public`, the tables of `thrombosis_prediction` (those with a description file); content SHA-256 `40958890cbe11f628b11417f8848194fed161728c9fbf9e4b033de9916e069e5` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `examination` | 106 |
| `laboratory` | 13908 |
| `patient` | 1238 |
