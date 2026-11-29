---
type: reference
title: Database snapshot
description: Read-only MySQL database BIRD as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/financial/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: mysql://financial
sourceFileSha256: b22dbc19d0fc1b75207cb8c7d51d749ed03a92290c53ea93d2047b22fcf95b5c
lifecycle: accepted
---

# Database snapshot

MySQL 8.4.13, namespace `BIRD`, the tables of `financial` (those with a description file); content SHA-256 `b22dbc19d0fc1b75207cb8c7d51d749ed03a92290c53ea93d2047b22fcf95b5c` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `account` | 4500 |
| `card` | 892 |
| `client` | 5369 |
| `disp` | 5369 |
| `district` | 77 |
| `loan` | 682 |
| `order` | 6471 |
| `trans` | 1056320 |
