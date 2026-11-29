---
type: reference
title: Database snapshot
description: Read-only MySQL database university as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-train-subset-mysql/university/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-train-subset-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: mysql://university
sourceFileSha256: 233497cab6ce0d049d983b5ad54a395c41c50e89ccd985cc55c4a11ccb945055
lifecycle: accepted
---

# Database snapshot

MySQL 8.4.13, namespace `university`; content SHA-256 `233497cab6ce0d049d983b5ad54a395c41c50e89ccd985cc55c4a11ccb945055` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `country` | 74 |
| `ranking_criteria` | 21 |
| `ranking_system` | 3 |
| `university` | 1247 |
| `university_ranking_year` | 29612 |
| `university_year` | 1085 |
