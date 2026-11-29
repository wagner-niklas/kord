---
type: reference
title: Database snapshot
description: Read-only MySQL database BIRD as inspected by this build.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-mysql/debit-card-specializing/
'@id': references/database-snapshot
'@type': Reference
isPartOf: ./
page: references/database-snapshot.md
generated: {'@id': activities/build-bird-mini-dev-mysql-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
sourceKind: database-snapshot
resource: mysql://debit-card-specializing
sourceFileSha256: 78eb80c16737a067ea75c8246cc23a33c6c9f7f604e99b5c12cd9beb419c9d8f
lifecycle: accepted
---

# Database snapshot

MySQL 8.4.13, namespace `BIRD`, the tables of `debit_card_specializing` (those with a description file); content SHA-256 `78eb80c16737a067ea75c8246cc23a33c6c9f7f604e99b5c12cd9beb419c9d8f` over the row count and a checksum of every table. Inspected by a user that may only read.

| Table | Rows |
|---|---|
| `customers` | 32461 |
| `gasstations` | 5716 |
| `products` | 591 |
| `transactions_1k` | 1000 |
| `yearmonth` | 383282 |
