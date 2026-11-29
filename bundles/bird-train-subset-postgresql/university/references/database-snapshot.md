---
type: reference
title: Database snapshot
description: Read-only PostgreSQL database university as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-postgresql/university/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-train-subset-postgresql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: postgresql://university
sourceFileSha256: 1ed43342e78a3ede75bdcea3210dad809487fe8dbdc1f12c4e39ea4f7681a913
lifecycle: accepted
---

# Database snapshot

PostgreSQL 14.25 (Debian 14.25-1.pgdg13+1), namespace `university`; content SHA-256 `1ed43342e78a3ede75bdcea3210dad809487fe8dbdc1f12c4e39ea4f7681a913` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `country` | 74 |
| `ranking_criteria` | 21 |
| `ranking_system` | 3 |
| `university` | 1247 |
| `university_ranking_year` | 29612 |
| `university_year` | 1085 |
