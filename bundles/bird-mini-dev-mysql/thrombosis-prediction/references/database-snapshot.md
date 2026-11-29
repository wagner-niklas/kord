---
type: reference
title: Database snapshot
description: Read-only MySQL database BIRD as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/thrombosis-prediction/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: mysql://thrombosis-prediction
sourceFileSha256: 73ff5e3c6d88b903fe7c8f9713290f2967b61fa961984466541c0d3deda2291e
lifecycle: accepted
---

# Database snapshot

MySQL 8.4.13, namespace `BIRD`, the tables of `thrombosis_prediction` (those with a description file); content SHA-256 `73ff5e3c6d88b903fe7c8f9713290f2967b61fa961984466541c0d3deda2291e` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `Examination` | 106 |
| `Laboratory` | 13908 |
| `Patient` | 1238 |
