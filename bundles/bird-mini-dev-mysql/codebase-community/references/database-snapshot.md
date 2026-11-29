---
type: reference
title: Database snapshot
description: Read-only MySQL database BIRD as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/codebase-community/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: mysql://codebase-community
sourceFileSha256: 466fdfdfa4748dbc16d6f8128ec0f3be29d25a0e6f01acaa422ccda7f8d90c3b
lifecycle: accepted
---

# Database snapshot

MySQL 8.4.13, namespace `BIRD`, the tables of `codebase_community` (those with a description file); content SHA-256 `466fdfdfa4748dbc16d6f8128ec0f3be29d25a0e6f01acaa422ccda7f8d90c3b` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `badges` | 79851 |
| `comments` | 174218 |
| `postHistory` | 303100 |
| `postLinks` | 11098 |
| `posts` | 91960 |
| `tags` | 1031 |
| `users` | 40325 |
| `votes` | 38930 |
